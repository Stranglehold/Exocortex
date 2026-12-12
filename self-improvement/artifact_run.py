#!/usr/bin/env python3
"""
artifact_run.py: run an ACTION instrument and record that it ran (2026-12-10)
==============================================================================
Spec: Opus/design-notes/2026-12-10-cycle-pipeline-evolution.md §Phase 2, Opus's ruling G1 of 2026-12-10; the terminal
behaviour below after Fable's read of 2026-12-10 05:4xZ.

Usage (from an ACTION cycle):
  python3 /a0/usr/workdir/workspace/self-improvement/artifact_run.py \
      --dir /a0/usr/workdir/workspace/artifacts/<synthesis file stem> -- python3 measure.py --arg x

Runs the command inside the artifact directory and writes ONE run record, <dir>/runs/<UTC time>.json:
  - BEFORE the run: state "started" (command, start time, the synthesis page), so a run that never finishes still
    leaves a trace;
  - AFTER the run, the same file replaced: state "finished", exit status (or "timeout"), end time, elapsed, the last
    4,000 characters of stdout and 2,000 of stderr, the md5 of every file in the directory;
  - if this runner is stopped by SIGTERM or SIGHUP (a terminal reset), state "interrupted" with what it had.
cycle_close.py's ACTION gate counts a finished or interrupted record written this cycle; a bare "started" one is not a
run. Run it as often as you like; each run is its own record. It exits with the command's own exit status.

THE TERMINAL TOOL (Fable, 2026-12-10). code_execution_tool hands control back after 30 s with no output, after 15 s
without new output, and at 240 s in all (/a0/plugins/_code_execution/default_config.yaml), saying the process "might be
still running". So this runner (1) streams the command's output line by line as it comes, and (2) prints a heartbeat
line every HEARTBEAT seconds while the command is silent, so the tool keeps reading; and (3) stops the command at
DEFAULT_TIMEOUT (180 s, Opus 12-10) unless --timeout says otherwise, so a run finishes and is recorded inside the tool's 240 s. A
longer --timeout (up to 1,800 s) is for a run you will wait for with the terminal's "output" runtime.

The chain is walkable both ways: synthesis page -> artifacts/<its stem>/ -> runs/*.json -> VERDICT -> the verdict
line written back on the synthesis page's "What would test it" section.

The directory must be inside /a0/usr/workdir/workspace/artifacts/ (a symlink pointing elsewhere is refused). It is
created if missing. No LLM calls.
"""
import argparse
import hashlib
import json
import os
import shlex
import signal
import subprocess
import sys
import threading
import time
from datetime import datetime, timezone

WORKSPACE = "/a0/usr/workdir/workspace"
ARTIFACTS = WORKSPACE + "/artifacts"
SYNTH_DIR = WORKSPACE + "/wiki/synthesis"
DEFAULT_TIMEOUT, MAX_TIMEOUT = 180, 1800
HEARTBEAT = 10.0
OUT_TAIL, ERR_TAIL = 4000, 2000
VERSION = "artifact_run 2 (2026-12-10)"


def inside(path: str, root: str) -> bool:
    real, base = os.path.realpath(path), os.path.realpath(root)
    return real != base and real.startswith(base + os.sep)


def file_md5s(d: str) -> dict:
    out = {}
    for base, dirs, files in os.walk(d):
        dirs[:] = sorted(x for x in dirs if x != "runs")
        for n in sorted(files):
            p = os.path.join(base, n)
            try:
                out[os.path.relpath(p, d)] = hashlib.md5(open(p, "rb").read()).hexdigest()
            except OSError:
                out[os.path.relpath(p, d)] = None
    return out


def _write(path: str, rec: dict) -> None:
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(rec, fh, indent=1)
    os.replace(tmp, path)


class _Pump(threading.Thread):
    """Reads one pipe line by line, echoes it to our own stream at once, keeps a bounded tail."""

    def __init__(self, pipe, sink, keep):
        super().__init__(daemon=True)
        self.pipe, self.sink, self.keep = pipe, sink, keep
        self.buf, self.last = "", time.monotonic()

    def run(self):
        for raw in iter(self.pipe.readline, b""):
            line = raw.decode("utf-8", errors="replace")
            self.sink.write(line)
            self.sink.flush()
            self.buf = (self.buf + line)[-self.keep:]
            self.last = time.monotonic()
        self.pipe.close()


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--" not in argv:
        print("artifact_run: put the command after --  (e.g. --dir artifacts/<stem> -- python3 measure.py)",
              file=sys.stderr)
        return 2
    cut = argv.index("--")
    ap = argparse.ArgumentParser(prog="artifact_run.py")
    ap.add_argument("--dir", required=True)
    ap.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT)
    a = ap.parse_args(argv[:cut])
    cmd = argv[cut + 1:]
    if len(cmd) == 1 and " " in cmd[0]:
        cmd = shlex.split(cmd[0])
    if not cmd:
        print("artifact_run: no command after --", file=sys.stderr)
        return 2
    d = a.dir if os.path.isabs(a.dir) else os.path.join(WORKSPACE, a.dir)
    if not inside(d, ARTIFACTS):
        print("artifact_run: --dir must be inside %s/ (got %s)" % (ARTIFACTS, a.dir), file=sys.stderr)
        return 2
    os.makedirs(os.path.join(d, "runs"), exist_ok=True)
    timeout = max(1, min(int(a.timeout), MAX_TIMEOUT))
    stem = os.path.basename(os.path.realpath(d).rstrip(os.sep))
    synth = os.path.join(SYNTH_DIR, stem + ".md")
    started = datetime.now(timezone.utc)
    t0 = time.monotonic()
    path = os.path.join(d, "runs", started.strftime("%Y%m%dT%H%M%S%fZ") + ".json")
    rec = {"runner": VERSION, "state": "started", "command": cmd, "cwd": os.path.realpath(d),
           "started": started.isoformat(), "timeout_s": timeout,
           "synthesis_page": "wiki/synthesis/%s.md" % stem, "synthesis_exists": os.path.isfile(synth)}
    _write(path, rec)
    print("[artifact_run] started: %s (timeout %d s; record %s)" % (" ".join(cmd), timeout,
                                                                  os.path.relpath(path, WORKSPACE)), flush=True)
    box = {"proc": None, "out": None, "err": None}

    def finish(state, status):
        out, err = box["out"], box["err"]
        rec.update({"state": state, "exit_status": status, "ended": datetime.now(timezone.utc).isoformat(),
                    "elapsed_s": round(time.monotonic() - t0, 3),
                    "stdout_tail": out.buf if out else "", "stderr_tail": err.buf if err else "",
                    "files": file_md5s(d)})
        _write(path, rec)

    def on_signal(signum, _frame):
        p = box["proc"]
        if p is not None and p.poll() is None:
            p.kill()
        finish("interrupted", "interrupted (signal %d)" % signum)
        sys.exit(128 + signum)

    for sig in (signal.SIGTERM, signal.SIGHUP):
        signal.signal(sig, on_signal)
    try:
        proc = subprocess.Popen(cmd, cwd=d, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    except OSError as e:
        rec["stderr_start_error"] = str(e)
        finish("finished", "could_not_start")
        print("[artifact_run] could not start: %s" % e, file=sys.stderr)
        return 127
    box["proc"] = proc
    box["out"], box["err"] = _Pump(proc.stdout, sys.stdout, OUT_TAIL), _Pump(proc.stderr, sys.stderr, ERR_TAIL)
    box["out"].start()
    box["err"].start()
    status = None
    while status is None:
        try:
            status = proc.wait(timeout=1.0)
        except subprocess.TimeoutExpired:
            now = time.monotonic()
            if now - t0 > timeout:
                proc.kill()
                proc.wait()
                status = "timeout"
                break
            if now - max(box["out"].last, box["err"].last, t0) >= HEARTBEAT:
                print("[artifact_run] still running, %d s" % int(now - t0), flush=True)
                box["out"].last = now
    box["out"].join(2)
    box["err"].join(2)
    finish("finished", status)
    print("[artifact_run] exit=%s elapsed=%.1fs record=%s%s" % (
        status, rec["elapsed_s"], os.path.relpath(path, WORKSPACE),
        "" if rec["synthesis_exists"] else "  (no synthesis page named %s.md: is the directory name the page's stem?)"
        % stem), flush=True)
    return status if isinstance(status, int) else 124


if __name__ == "__main__":
    sys.exit(main())
