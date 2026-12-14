"""test_sync_tar_copy.py — the 2026-12-14 tar-stream copy and alert path in sync_agent_exports.py.

WHY: her wiki stopped exporting on 2026-09-26 because one page was named "...-d*.md". Windows
refuses "*", `docker cp SRC DEST` aborted the subtree, and the skip sat silently in a log for 401
hourly runs. The fix streams `docker cp SRC -` into Python's tarfile, maps names Windows refuses,
and raises an inbox letter when a copy fails. This file proves each piece without Docker:

  1. win_safe_rel maps exactly what NTFS refuses and leaves ordinary names alone.
  2. extract_tar_stream reads a NON-SEEKABLE stream (a pipe, as production has), writes mapped
     names, keeps mtimes, and costs one file per refusal: collision, "..", absolute link, outside.
  3. copy_subtree, with Popen stubbed: success, and docker cp failing with stderr.
  4. sync_agent end to end, with Popen and _run stubbed: the swap with a mapped name; a failed copy
     keeps the old tree; both record issues.
  5. raise_alerts: one letter per distinct issue set, quiet when unchanged, cleared when empty,
     never overwrites, and the letter parses with inbox-server.js's frontmatter regex.

Every outbound edge is stubbed or pointed into a temp dir: EXPORT_ROOT, ALERT_INBOX, Popen, _run.

    <memory venv>/python.exe scripts/test_sync_tar_copy.py
"""
import importlib.util
import io
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
RESULTS = []


def check(cond, label):
    RESULTS.append(bool(cond))
    print("  %s  %s" % ("PASS" if cond else "FAIL", label))


def load():
    spec = importlib.util.spec_from_file_location("sync_mod", os.path.join(HERE, "sync_agent_exports.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class NoSeek:
    """A pipe-like reader: read() only, no seek/tell, like Popen.stdout from docker cp."""
    def __init__(self, data):
        self._b = io.BytesIO(data)

    def read(self, n=-1):
        return self._b.read(n)

    def close(self):
        pass


MTIME = 1765000000   # 2025-12-06, an mtime the extract must keep


def make_tar(top="wiki", extra=True):
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w") as tf:
        def d(name):
            ti = tarfile.TarInfo(name); ti.type = tarfile.DIRTYPE; ti.mode = 0o755; tf.addfile(ti)

        def f(name, text=b"x"):
            ti = tarfile.TarInfo(name); ti.size = len(text); ti.mtime = MTIME; ti.mode = 0o644
            tf.addfile(ti, io.BytesIO(text))
        d(top)
        f(top + "/a.md", b"page a")
        d(top + "/synthesis")
        f(top + "/synthesis/2026-09-26_metric-d*.md", b"starred")
        f(top + "/con.md", b"device name")
        if extra:
            f(top + "/A.md", b"case twin of a.md")                    # collides on NTFS
            f(top + "/../evil.md", b"escape")                         # data filter: outside
            ln = tarfile.TarInfo(top + "/link"); ln.type = tarfile.SYMTYPE; ln.linkname = "/etc/passwd"
            tf.addfile(ln)                                            # data filter: absolute link
            f("other/x.md", b"not under top")                         # outside top
    return buf.getvalue()


def main():
    m = load()

    print("1. win_safe_rel")
    for rel, want, changed in [
        ("synthesis/2026-09-26_metric-d*.md", "synthesis/2026-09-26_metric-d%2A.md", True),
        ("research/plain-name.md", "research/plain-name.md", False),
        ("con.md", "%63on.md", True),
        ("CON", "%43ON", True),
        ("conference.md", "conference.md", False),
        ("trail.", "trail%2E", True),
        ("space ", "space%20", True),
        ('q"?.md', "q%22%3F.md", True),
        ("x:y|z<w>.md", "x%3Ay%7Cz%3Cw%3E.md", True),
        ("dir/sub/ok.md", "dir/sub/ok.md", False),
    ]:
        got = m.win_safe_rel(rel)
        check(got == (want, changed), "%r -> %r" % (rel, got[0]))

    print("2. extract_tar_stream on a non-seekable stream")
    tmp = tempfile.mkdtemp(prefix="sync_tar_")
    staging = os.path.join(tmp, "wiki.staging")
    files, mapped, failed = m.extract_tar_stream(NoSeek(make_tar()), staging, "wiki")
    on_disk = sorted(os.path.relpath(os.path.join(r, f), staging).replace("\\", "/")
                     for r, _, fs in os.walk(staging) for f in fs)
    check(on_disk == ["%63on.md", "a.md", "synthesis/2026-09-26_metric-d%2A.md"], "files on disk: %s" % on_disk)
    check(files == 3, "files counted: %d" % files)
    check(("synthesis/2026-09-26_metric-d*.md", "synthesis/2026-09-26_metric-d%2A.md") in mapped
          and ("con.md", "%63on.md") in mapped and len(mapped) == 2, "mapped: %s" % mapped)
    fails = dict(failed)
    check("A.md" in fails and "collides" in fails["A.md"], "case twin refused as a collision")
    check("../evil.md" in fails, "'..' refused: %s" % fails.get("../evil.md"))
    check("link" in fails, "absolute symlink refused: %s" % fails.get("link"))
    check("other/x.md" in fails and "outside" in fails["other/x.md"], "member outside top refused")
    check(not os.path.exists(os.path.join(tmp, "evil.md")), "nothing written outside staging")
    check(abs(os.path.getmtime(os.path.join(staging, "a.md")) - MTIME) < 2, "mtime kept")
    check(open(os.path.join(staging, "synthesis", "2026-09-26_metric-d%2A.md"), "rb").read() == b"starred",
          "the starred page's content arrives intact")
    shutil.rmtree(tmp, ignore_errors=True)

    print("3. copy_subtree with Popen stubbed")

    class FakePopen:
        def __init__(self, out, err, rc):
            self.stdout, self.stderr, self._rc = NoSeek(out), NoSeek(err), rc

        def wait(self):
            return self._rc

    def popen_with(out, err=b"", rc=0, seen=None):
        def fake(args, **kw):
            if seen is not None:
                seen.append(args)
            return FakePopen(out, err, rc)
        return fake

    real_popen = m.subprocess.Popen
    tmp = tempfile.mkdtemp(prefix="sync_tar_")
    seen = []
    m.subprocess.Popen = popen_with(make_tar(extra=False), seen=seen)
    ok, mapped, failed, reason = m.copy_subtree("agent-zero-v2", "wiki", os.path.join(tmp, "s1"))
    check(ok and not failed and reason == "", "clean stream -> ok, nothing failed")
    check(seen and seen[0] == ["docker", "cp", "agent-zero-v2:%s/wiki" % m.CONTAINER_WORKSPACE, "-"],
          "the command is docker cp SRC - (works on a stopped container)")
    m.subprocess.Popen = popen_with(b"", b"Error: No such container: agent-zero-v2", 1)
    ok, mapped, failed, reason = m.copy_subtree("agent-zero-v2", "wiki", os.path.join(tmp, "s2"))
    check(not ok and "No such container" in reason, "docker cp failure -> not ok, stderr is the reason: %r" % reason)
    m.subprocess.Popen = popen_with(make_tar(extra=False)[:700], b"", 0)
    ok, mapped, failed, reason = m.copy_subtree("agent-zero-v2", "wiki", os.path.join(tmp, "s3"))
    check(not ok and reason, "truncated stream with exit 0 -> not ok (%r)" % reason)
    data = make_tar(extra=False)
    cut = 1536                                   # dir header + a.md header + its data block: 512-aligned
    m.subprocess.Popen = popen_with(data[:cut], b"", 0)
    ok, mapped, failed, reason = m.copy_subtree("agent-zero-v2", "wiki", os.path.join(tmp, "s4"))
    check(cut % 512 == 0 and not ok and "end-of-archive" in reason,
          "a cut ON a block boundary is caught by the zero-tail leg (%r)" % reason)
    shutil.rmtree(tmp, ignore_errors=True)

    print("4. sync_agent end to end, Popen and _run stubbed")
    tmp = tempfile.mkdtemp(prefix="sync_tar_")
    m.EXPORT_ROOT = tmp
    m.SUBDIRS = ["wiki"]
    real_run = m._run
    m._run = lambda args, timeout=None: subprocess.CompletedProcess(args, 0, "true\n", "")
    old = os.path.join(tmp, "v2", "wiki")
    os.makedirs(old)
    open(os.path.join(old, "stale.md"), "w").write("from 09-26")
    m._ISSUES.clear()
    m.subprocess.Popen = popen_with(make_tar())
    n = m.sync_agent("v2", "agent-zero-v2")
    names = sorted(os.listdir(old))
    check(n == 3 and "stale.md" not in names and "%63on.md" in names, "swap: %d files, tree now %s" % (n, names))
    check(any("NOT COPIED A.md" in i for i in m._ISSUES), "a refused member is an issue")
    check(not any("SKIPPED" in i for i in m._ISSUES), "one refusal did not skip the subtree")
    check(not os.path.exists(old + ".staging") and not os.path.exists(old + ".previous"), "no staging left behind")
    m._ISSUES.clear()
    m.subprocess.Popen = popen_with(b"", b"Error response from daemon: boom", 1)
    n = m.sync_agent("v2", "agent-zero-v2")
    check(sorted(os.listdir(old)) == names, "a failed copy keeps the existing tree")
    check(n == 3, "and reports its files: %d" % n)
    check(any("SKIPPED" in i and "boom" in i for i in m._ISSUES), "a skip is an issue: %s" % m._ISSUES)
    m.subprocess.Popen = real_popen
    m._run = real_run
    shutil.rmtree(tmp, ignore_errors=True)

    print("5. raise_alerts")
    tmp = tempfile.mkdtemp(prefix="sync_alert_")
    m.EXPORT_ROOT = tmp
    m.ALERT_INBOX = os.path.join(tmp, "inbox")
    letters = lambda: sorted(os.listdir(m.ALERT_INBOX)) if os.path.isdir(m.ALERT_INBOX) else []
    check(m.raise_alerts([]) is None and letters() == [] and not os.path.exists(m._alert_file()),
          "no issues, no history -> nothing written")
    p1 = m.raise_alerts(["[v2] wiki: SKIPPED (boom)"])
    check(p1 and len(letters()) == 1, "first issue set -> one letter")
    text = open(p1, encoding="utf-8").read()
    fm = re.match(r"^---\n([\s\S]*?)\n---\n([\s\S]*)$", text)    # inbox-server.js readMessage
    meta = dict(ln.split(": ", 1) for ln in fm.group(1).split("\n")) if fm else {}
    check(fm and meta.get("status") == "unread" and meta.get("to") == "kestrel"
          and meta.get("from") == "agent-sync", "letter parses as the inbox server reads it: %s" % meta)
    check("SKIPPED (boom)" in text and "\r" not in text, "letter names the issue, LF only")
    check(m.raise_alerts(["[v2] wiki: SKIPPED (boom)"]) is None and len(letters()) == 1, "unchanged -> quiet")
    check(m.raise_alerts([]) is None and len(letters()) == 1, "cleared -> no letter")
    p2 = m.raise_alerts(["[v2] wiki: SKIPPED (boom)"])
    check(p2 and p2 != p1 and len(letters()) == 2, "the same issue again after clearing -> a new letter, not an overwrite")
    p3 = m.raise_alerts(["[v2] wiki: SKIPPED (boom)", "[v2] wiki: NOT COPIED A.md (collides)"])
    check(p3 and len(letters()) == 3, "a changed set -> another letter")
    shutil.rmtree(tmp, ignore_errors=True)

    print("\nRESULT: %d passed, %d failed" % (RESULTS.count(True), RESULTS.count(False)))
    sys.exit(0 if all(RESULTS) else 1)


if __name__ == "__main__":
    main()
