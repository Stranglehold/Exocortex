#!/usr/bin/env python3
"""
cycle_close.py — V2 Idle Cycle Bookkeeping
===========================================
Called by the agent as its final step at the end of every idle cycle.
Batches three separate agent tool calls into one:
  1. Append cycle summary to journal.jsonl
  2. Append to office/feed.jsonl (with priority field)
  3. Write cycle_result.json (signal for idle trigger state machine)

Usage:
  python3 /a0/usr/workdir/workspace/self-improvement/cycle_close.py \
    --cycle-type MAINTAIN \
    --sleep-findings 3 \
    --pages-deepened 0 \
    --skills-captured 0 \
    --memories-saved 2 \
    --priority routine \
    --activity "Sleep consolidation, 3 memories promoted" \
    --status completed

All flags except --cycle-type and --activity have sensible defaults (0 or "routine").

Step 0 of the synthesis ladder (2026-09-14, Fable's §11.3, Jake's go): a fourth cycle type SYNTHESIZE, two new
arguments, and one gate.
  --syntheses N          synthesis pages written this cycle (SYNTHESIZE cycles; default 0)
  --builds-on "p1,p2"    the paths the synthesis joined, comma-separated, relative to the workspace or absolute
  --page PATH            the synthesis page itself (wiki/synthesis/{date}_{slug}.md). Required in effect whenever
                         --syntheses > 0: the gate validated only the INPUTS until Kestrel found (2026-09-14, before
                         the first SYNTHESIZE) that a cycle naming two real sources and writing no page closed as a
                         clean synthesis, inflating the one number step 0 exists to move. A missing or absent page
                         corrects syntheses to 0 with the claim recorded in verify_flag; the close itself never fails
                         on it (a failed close is a reaped cycle, which is worse than a corrected count).
  gate                   builds_on_width_slugs = number of DISTINCT slugs among the builds_on paths that exist on
                         disk (slug = basename minus extension minus a leading date prefix). A synthesis with
                         width < 2 is an R1 page wearing a synthesis heading and counts as 0; the claim and the
                         measured width are recorded in verify_flag. The field is named _slugs because slugs
                         over-count one thread's artifacts; the ledger's distinct-thread measure arrives later as a
                         SEPARATE field (builds_on_width_threads), never under this name (Kestrel, 2026-09-14).
  verify_flag            JOURNAL SCHEMA NOTE: from 2026-09-14 this is a dict keyed by the check that fired
                         ({"pages_deepened": {claimed, actual_writes}} and/or {"syntheses": {claimed, existing,
                         missing, width_slugs}}). Before that date it was the flat pages object
                         {"claimed": N, "actual_writes": M}; two historical journal rows carry that flat form. A
                         reader must accept both shapes (no code consumer existed at the change; Kestrel checked).

ACTION (2026-12-10, Opus's cycle-pipeline Phase 2 with rulings G1-G3; Kestrel's build; Fable's measurement inputs):
  --artifacts N          artifacts produced this cycle (ACTION; default 0)
  --artifact-dir PATH    the artifact directory, workspace/artifacts/<synthesis file stem>/
  --reason TEXT          why nothing was produced (an honest empty close: --artifacts 0 --reason "...")
  gate                   N counts only when ALL hold; otherwise N is corrected to 0 and the failed checks are recorded
                         in verify_flag["artifacts"] (the close itself never fails):
                           - the directory is inside workspace/artifacts/
                           - it holds a file that is not markdown, written this cycle (runs/ and VERDICT excluded)
                           - it holds a run record written this cycle by artifact_run.py (runs/*.json, state finished
                             or interrupted, with exit_status; a bare "started" record is not a run)
                           - its VERDICT file's first non-empty line is a verdict line: starts with "Verdict" and
                             carries SURVIVED, REFUTED or COULD NOT RUN in capitals (Fable's pipeline_measures M5
                             pattern, so the gate and the measurement read one shape)
                           - the directory's name is a real synthesis page's stem (wiki/synthesis/<stem>.md exists):
                             she types the name, and a typo must not count as a test of nothing
  --considered "s1,s2"   for an empty close: the candidate stems she read; each is checked against this fire's
                         `offered` rows and the ones that were not offered are recorded
  journal                artifacts, artifact_dir, reason, verdict, run_exit_status, run_record, synthesis_page,
                         took, took_was_offered, close_kind, considered, considered_not_offered
  offer record           the close rows in /a0/usr/plugins/_exocortex/state/action_offers.jsonl that the action
                         detector counts (helpers/action_detector.py, INVOLVED): `taken` (page_slug = the page she
                         took) followed by closed_with_verdict / closed_could_not_run / closed_no_verdict, or one
                         `closed_empty` row with page_slug null when she took nothing (then every page offered in this
                         fire counts one attempt). A directory naming no real page is treated as nothing taken.
"""

import argparse
import json
import os
import re
import sys
import time
from datetime import datetime, timezone

_WORKDIR        = "/a0/usr/workdir/workspace/self-improvement"
_JOURNAL_PATH   = "/a0/usr/workdir/workspace/self-improvement/journal.jsonl"
_CHECKPOINT_DIR = "/a0/usr/workdir/workspace/self-improvement/checkpoints"
_OFFICE_DIR     = "/a0/usr/workdir/workspace/office"
_FEED_PATH      = "/a0/usr/workdir/workspace/office/feed.jsonl"
_SIGNAL_PATH    = "/a0/usr/workdir/workspace/office/cycle_result.json"
_STATE_PATH     = "/a0/usr/workdir/workspace/office/engine_state.json"
_WIKI_DIR       = "/a0/usr/workdir/workspace/wiki"
_WORKSPACE      = "/a0/usr/workdir/workspace"

_DATE_PREFIX = re.compile(r"^(\d{4}-\d{2}-\d{2}|\d{8})[_-]")
_ARTIFACTS_DIR  = "/a0/usr/workdir/workspace/artifacts"
_SYNTH_DIR      = "/a0/usr/workdir/workspace/wiki/synthesis"
_ACTION_OFFERS  = "/a0/usr/plugins/_exocortex/state/action_offers.jsonl"
# Fable's pipeline_measures.py M5 pattern, verbatim: the gate and the measurement must agree on what a verdict is.
_VERDICT_LINE   = re.compile(r"(?m)^\W{0,6}[Vv]erdict\b[^\n]{0,80}?\b(SURVIVED|REFUTED|COULD NOT RUN)\b")


def _read_state() -> dict:
    try:
        if os.path.exists(_STATE_PATH):
            with open(_STATE_PATH) as f:
                return json.load(f)
    except Exception:
        pass
    return {}


def _count_wiki_writes_since(cycle_start: float) -> int:
    """Deterministic ground truth for pages_deepened: count distinct wiki .md files
    modified at/after the cycle start (excludes the index). Returns -1 if unknowable
    (no valid cycle_start) so the caller degrades gracefully and trusts the claim."""
    if not cycle_start or cycle_start <= 0:
        return -1
    count = 0
    try:
        for root, _dirs, files in os.walk(_WIKI_DIR):
            for fn in files:
                if fn.endswith(".md") and fn != "index.md":
                    try:
                        if os.path.getmtime(os.path.join(root, fn)) >= cycle_start:
                            count += 1
                    except OSError:
                        pass
    except Exception:
        return -1
    return count


def _slug(path: str) -> str:
    base = os.path.splitext(os.path.basename(path.replace("\\", "/")))[0]
    return _DATE_PREFIX.sub("", base).strip().lower()


def _builds_on_width(builds_on: str) -> dict:
    """Resolve the comma-separated builds_on paths; count distinct slugs among those that exist."""
    paths = [p.strip() for p in (builds_on or "").split(",") if p.strip()]
    existing, missing = [], []
    for p in paths:
        full = p if os.path.isabs(p) else os.path.join(_WORKSPACE, p)
        (existing if os.path.isfile(full) else missing).append(p)
    return {
        "paths": paths,
        "existing": existing,
        "missing": missing,
        "width_slugs": len({_slug(p) for p in existing}),
    }


def _artifact_gate(artifact_dir: str, cycle_start: float) -> dict:
    """The ACTION gate's checks for one artifact directory. `ok` only when every check passes."""
    out = {"dir": artifact_dir or None, "inside_artifacts": False, "exists": False, "fresh_non_md": 0,
           "run_record": None, "run_exit_status": None, "verdict": None, "synthesis_page": None, "ok": False}
    if not artifact_dir:
        return out
    full = artifact_dir if os.path.isabs(artifact_dir) else os.path.join(_WORKSPACE, artifact_dir)
    real, base = os.path.realpath(full), os.path.realpath(_ARTIFACTS_DIR)
    out["inside_artifacts"] = real != base and real.startswith(base + os.sep)
    out["exists"] = os.path.isdir(real)
    if not (out["inside_artifacts"] and out["exists"]):
        return out
    stem = os.path.basename(real.rstrip(os.sep))
    out["synthesis_page"] = "wiki/synthesis/%s.md" % stem
    out["synthesis_page_exists"] = os.path.isfile(os.path.join(_SYNTH_DIR, stem + ".md"))
    fresh = 0
    for root, dirs, files in os.walk(real):
        dirs[:] = [d for d in dirs if d != "runs"]
        for fn in files:
            if fn.lower().endswith(".md") or (root == real and fn == "VERDICT"):
                continue
            try:
                if cycle_start and os.path.getmtime(os.path.join(root, fn)) >= cycle_start:
                    fresh += 1
            except OSError:
                pass
    out["fresh_non_md"] = fresh
    runs_dir = os.path.join(real, "runs")
    best = None
    if os.path.isdir(runs_dir):
        for fn in sorted(os.listdir(runs_dir)):
            p = os.path.join(runs_dir, fn)
            if not fn.endswith(".json"):
                continue
            try:
                if not cycle_start or os.path.getmtime(p) < cycle_start:
                    continue
                rec = json.load(open(p, encoding="utf-8"))
            except Exception:
                continue
            # A run record is one artifact_run.py wrote and completed: "finished", or "interrupted" (it was stopped, and
            # recorded that). A bare "started" record is a trace that a run began, not a run.
            if isinstance(rec, dict) and "exit_status" in rec and str(rec.get("runner", "")).startswith("artifact_run") \
                    and rec.get("state", "finished") in ("finished", "interrupted"):
                best = (fn, rec)
    if best:
        out["run_record"] = "runs/" + best[0]
        out["run_exit_status"] = best[1].get("exit_status")
    vpath = os.path.join(real, "VERDICT")
    if os.path.isfile(vpath):
        try:
            first = next((ln for ln in open(vpath, encoding="utf-8", errors="replace") if ln.strip()), "")
        except Exception:
            first = ""
        m = _VERDICT_LINE.match(first)
        out["verdict"] = m.group(1) if m else None
        if not m:
            out["verdict_line"] = first.strip()[:120]
    out["ok"] = bool(fresh and out["run_record"] and out["verdict"] and out["synthesis_page_exists"])
    return out


def _fire_offered(context_id) -> set:
    """Page stems the watcher offered in this fire (`offered` rows carrying this context id)."""
    out = set()
    if not context_id or not os.path.exists(_ACTION_OFFERS):
        return out
    try:
        with open(_ACTION_OFFERS, encoding="utf-8", errors="replace") as fh:
            for line in fh:
                try:
                    ev = json.loads(line)
                except ValueError:
                    continue
                if isinstance(ev, dict) and ev.get("kind") == "offered" and ev.get("context_id") == context_id \
                        and ev.get("page_slug"):
                    out.add(str(ev["page_slug"]))
    except OSError:
        pass
    return out


def _write_offer_rows(rows: list) -> None:
    try:
        os.makedirs(os.path.dirname(_ACTION_OFFERS), exist_ok=True)
        with open(_ACTION_OFFERS, "a", encoding="utf-8", newline="\n") as fh:
            for r in rows:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    except Exception as e:
        print(f"[cycle_close] WARNING: action offer record write failed: {e}", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description="Close an idle cycle — batch bookkeeping")
    parser.add_argument("--cycle-type",     required=True,
                        choices=["MAINTAIN", "BUILD", "EXPLORE", "SYNTHESIZE", "ACTION"],
                        help="Type of cycle being closed")
    parser.add_argument("--activity",       required=True,
                        help="One-line summary of what this cycle accomplished")
    parser.add_argument("--sleep-findings", type=int, default=0,
                        help="MAINTAIN: total promotions + deduplications + anti-patterns")
    parser.add_argument("--pages-deepened", type=int, default=0,
                        help="BUILD: number of wiki pages deepened")
    parser.add_argument("--skills-captured", type=int, default=0,
                        help="Skills written to auto-generated/ this cycle")
    parser.add_argument("--memories-saved", type=int, default=0,
                        help="memory_save calls made this cycle")
    parser.add_argument("--field-reports",  type=int, default=0,
                        help="EXPLORE: field reports produced")
    parser.add_argument("--integrity-issues", type=int, default=0,
                        help="MAINTAIN: issues found by integrity_check.py")
    parser.add_argument("--syntheses",      type=int, default=0,
                        help="SYNTHESIZE: synthesis pages written (gated on builds_on width >= 2)")
    parser.add_argument("--builds-on",      default="",
                        help="SYNTHESIZE: comma-separated paths the synthesis joined (workspace-relative or absolute)")
    parser.add_argument("--page",           default="",
                        help="SYNTHESIZE: path of the synthesis page written this cycle (gated on existence when --syntheses > 0)")
    parser.add_argument("--artifacts",      type=int, default=0,
                        help="ACTION: artifacts produced (gated: run record + verdict + a non-markdown file, this cycle)")
    parser.add_argument("--artifact-dir",   default="",
                        help="ACTION: workspace/artifacts/<synthesis file stem>/")
    parser.add_argument("--reason",         default="",
                        help="ACTION: why nothing was produced (honest empty close with --artifacts 0)")
    parser.add_argument("--considered",     default="",
                        help="ACTION empty close: comma-separated stems of the candidates you read")
    parser.add_argument("--priority",       default="routine",
                        choices=["routine", "notable", "urgent"],
                        help="Office panel priority (routine/notable/urgent)")
    parser.add_argument("--status",         default="completed",
                        choices=["completed", "interrupted", "circuit_breaker"],
                        help="Cycle completion status")
    parser.add_argument("--steps-used",     type=int, default=0,
                        help="Number of steps consumed this cycle")
    args = parser.parse_args()

    now_iso = datetime.now(timezone.utc).isoformat()
    state   = _read_state()
    cycle_n = state.get("cycle_count", 0)
    # context_id is the JOIN KEY between this row and the watcher's cycle_endings.jsonl (cycle numbers repeat across
    # the journal's history). Source of truth: engine_state.cycle_context_id, written by the daemon at fire time;
    # A0_CHAT_ID only as a fallback (it is "a secondary confirmation when available" by its own comment). Until
    # 2026-09-14 no journal row carried one, so a join on it found nothing (Kestrel).
    context_id = (state.get("cycle_context_id") or os.environ.get("A0_CHAT_ID") or "") or None

    os.makedirs(_WORKDIR, exist_ok=True)
    os.makedirs(_CHECKPOINT_DIR, exist_ok=True)
    os.makedirs(_OFFICE_DIR, exist_ok=True)

    # ── Ground-truth skills_captured (Cycle-to-Skill Pipeline, Path A) ─────────
    # _31_failure_lesson_capture tallies auto-captured skills to this counter file.
    # Use it as the authoritative count (the agent's --skills-captured is often 0
    # because it doesn't know the deterministic capture extension fired). Then reset.
    _PENDING_SKILLS = os.path.join(_OFFICE_DIR, "skills_captured_pending.json")
    try:
        if os.path.exists(_PENDING_SKILLS):
            with open(_PENDING_SKILLS, encoding="utf-8") as _f:
                _auto = int(json.load(_f).get("count", 0))
            if _auto > 0:
                args.skills_captured = max(int(args.skills_captured), _auto)
            os.remove(_PENDING_SKILLS)  # reset for the next cycle
    except Exception as _e:
        print(f"[cycle_close] WARNING: skills_captured tally read failed: {_e}", file=sys.stderr)

    # ── Verify-before-log gate: pages_deepened vs real file writes ─────────────
    # Deterministic check (same spirit as the skills_captured ground-truth above):
    # a cycle can only have deepened pages that were actually written this cycle.
    # Count wiki .md files modified since the cycle started; if the agent's claim
    # exceeds that, correct it down and record the discrepancy in the journal.
    # Catches over-reporting / confabulation regardless of which model is loaded.
    pages_verify = None
    _real_writes = _count_wiki_writes_since(float(state.get("last_cycle_start", 0) or 0))
    if _real_writes >= 0 and args.pages_deepened > _real_writes:
        pages_verify = {"claimed": args.pages_deepened, "actual_writes": _real_writes}
        print(f"[cycle_close] VERIFY-GATE: pages_deepened claimed={args.pages_deepened} "
              f"but {_real_writes} wiki file(s) written this cycle — corrected to {_real_writes}",
              file=sys.stderr)
        args.pages_deepened = _real_writes

    # ── Synthesis gate: a synthesis must join >= 2 distinct sources that exist ───
    synth_verify = None
    bo = _builds_on_width(args.builds_on) if (args.builds_on or args.syntheses) else None
    page = (args.page or "").strip()
    page_full = (page if os.path.isabs(page) else os.path.join(_WORKSPACE, page)) if page else ""
    page_exists = bool(page_full) and os.path.isfile(page_full)
    if args.syntheses > 0 and not page_exists:
        # OUTPUT gate: the synthesis page must exist. A cycle that joined two real sources and wrote nothing is not
        # a synthesis, however good its inputs (Kestrel, 2026-09-14).
        synth_verify = {"claimed": args.syntheses, "page": page or None, "page_exists": False,
                        "existing": len(bo["existing"]) if bo else 0,
                        "missing": bo["missing"] if bo else [], "width_slugs": bo["width_slugs"] if bo else 0}
        print(f"[cycle_close] VERIFY-GATE: syntheses claimed={args.syntheses} but the synthesis page "
              f"{'was not given (--page)' if not page else 'does not exist: ' + page} — corrected to 0", file=sys.stderr)
        args.syntheses = 0
    elif bo is not None and args.syntheses > 0 and bo["width_slugs"] < 2:
        synth_verify = {"claimed": args.syntheses, "page": page, "page_exists": True,
                        "existing": len(bo["existing"]),
                        "missing": bo["missing"], "width_slugs": bo["width_slugs"]}
        print(f"[cycle_close] VERIFY-GATE: syntheses claimed={args.syntheses} but builds_on joins "
              f"{bo['width_slugs']} distinct existing source(s) ({len(bo['existing'])} of {len(bo['paths'])} "
              f"paths exist) — corrected to 0", file=sys.stderr)
        args.syntheses = 0

    # ── ACTION gate: an artifact counts only with a recorded run and a verdict ───
    art_verify = None
    art = None
    if args.artifacts or args.artifact_dir or args.cycle_type == "ACTION":
        art = _artifact_gate((args.artifact_dir or "").strip(), float(state.get("last_cycle_start", 0) or 0))
        if args.artifacts > 0 and not art["ok"]:
            art_verify = {"claimed": args.artifacts, **{k: art.get(k) for k in ("dir", "inside_artifacts", "exists",
                          "synthesis_page_exists", "fresh_non_md", "run_record", "verdict")}}
            print(f"[cycle_close] VERIFY-GATE: artifacts claimed={args.artifacts} but the gate did not pass "
                  f"(inside_artifacts={art['inside_artifacts']} exists={art['exists']} "
                  f"synthesis_page_exists={art.get('synthesis_page_exists')} fresh_non_md={art['fresh_non_md']} "
                  f"run_record={art['run_record']} verdict={art['verdict']}) — corrected to 0", file=sys.stderr)
            args.artifacts = 0
        # The offer record the action detector counts (fire-level: what she took, or that she took nothing).
        offered = _fire_offered(context_id)
        considered = [c.strip().strip("/") for c in (args.considered or "").split(",") if c.strip()]
        considered = [os.path.basename(c)[:-3] if c.endswith(".md") else os.path.basename(c) for c in considered]
        took = os.path.basename(os.path.realpath(art["dir"] if os.path.isabs(art["dir"] or "")
                                                 else os.path.join(_WORKSPACE, art["dir"] or "")).rstrip(os.sep)) \
            if art["dir"] and art["inside_artifacts"] and art.get("synthesis_page_exists") else None
        base = {"cycle": cycle_n, "context_id": context_id, "at": now_iso}
        if took:
            v = art["verdict"]
            close_kind = ("closed_could_not_run" if v == "COULD NOT RUN" else
                          "closed_with_verdict" if v else "closed_no_verdict")
            rows = [{"kind": "taken", "page_slug": took, **base, "was_offered": took in offered},
                    {"kind": close_kind, "page_slug": took, **base, "verdict": v, "artifacts": args.artifacts}]
        else:
            close_kind = "closed_empty"
            why = (args.reason or "").strip() or None
            if art["dir"] and not (art["inside_artifacts"] and art.get("synthesis_page_exists")):
                why = "artifact dir names no synthesis page (%s)%s" % (art["dir"], "; " + why if why else "")
            rows = [{"kind": "closed_empty", "page_slug": None, **base, "reason": why,
                     "considered": considered, "considered_not_offered": [c for c in considered if c not in offered],
                     "offered": sorted(offered)}]
        art.update({"took": took, "took_was_offered": (took in offered) if took else None, "close_kind": close_kind,
                    "considered": considered, "considered_not_offered": [c for c in considered if c not in offered]})
        if args.cycle_type == "ACTION":
            _write_offer_rows(rows)

    # ── 1. Journal entry ──────────────────────────────────────────────────────
    journal_entry = {
        "type":             "cycle_close",
        "cycle_number":     cycle_n,
        "cycle_type":       args.cycle_type,
        "timestamp":        now_iso,
        "activity":         args.activity,
        "status":           args.status,
        "priority":         args.priority,
        "sleep_findings":   args.sleep_findings,
        "pages_deepened":   args.pages_deepened,
        "skills_captured":  args.skills_captured,
        "memories_saved":   args.memories_saved,
        "field_reports":    args.field_reports,
        "integrity_issues": args.integrity_issues,
        "steps_used":       args.steps_used,
        "syntheses":        args.syntheses,
        "context_id":       context_id,
    }
    if bo is not None:
        journal_entry["builds_on"] = bo["paths"]
        journal_entry["builds_on_width_slugs"] = bo["width_slugs"]
    if page or args.cycle_type == "SYNTHESIZE":
        journal_entry["page"] = page or None
        journal_entry["page_exists"] = page_exists
    if art is not None:
        journal_entry["artifacts"] = args.artifacts
        journal_entry["artifact_dir"] = art["dir"]
        journal_entry["reason"] = (args.reason or "").strip() or None
        journal_entry["verdict"] = art["verdict"]
        journal_entry["run_exit_status"] = art["run_exit_status"]
        journal_entry["run_record"] = art["run_record"]
        journal_entry["synthesis_page"] = art["synthesis_page"]
        for k in ("took", "took_was_offered", "close_kind", "considered", "considered_not_offered"):
            journal_entry[k] = art.get(k)
    verify = {}
    if pages_verify:
        verify["pages_deepened"] = pages_verify
    if synth_verify:
        verify["syntheses"] = synth_verify
    if art_verify:
        verify["artifacts"] = art_verify
    if verify:
        journal_entry["verify_flag"] = verify
    try:
        with open(_JOURNAL_PATH, "a", encoding="utf-8") as f:
            f.write(json.dumps(journal_entry) + "\n")
        print(f"[cycle_close] Journal entry written (cycle {cycle_n}, {args.cycle_type})")
    except Exception as e:
        print(f"[cycle_close] WARNING: journal write failed: {e}", file=sys.stderr)

    # ── 2. Office feed entry ──────────────────────────────────────────────────
    feed_entry = {
        "timestamp":        now_iso,
        "cycle_number":     cycle_n,
        "cycle_type":       args.cycle_type.lower(),
        "priority":         args.priority,
        "activity":         args.activity,
        "status":           args.status,
        "sleep_findings":   args.sleep_findings,
        "pages_deepened":   args.pages_deepened,
        "skills_captured":  args.skills_captured,
        "memories_saved":   args.memories_saved,
        "field_reports":    args.field_reports,
        "integrity_issues": args.integrity_issues,
        "steps_used":       args.steps_used,
        "syntheses":        args.syntheses,
        "context_id":       context_id,
    }
    if bo is not None:
        feed_entry["builds_on_width_slugs"] = bo["width_slugs"]
    if art is not None:
        feed_entry["artifacts"] = args.artifacts
        feed_entry["verdict"] = art["verdict"]
    try:
        with open(_FEED_PATH, "a", encoding="utf-8") as f:
            f.write(json.dumps(feed_entry) + "\n")
        print(f"[cycle_close] Office feed updated (priority={args.priority})")
    except Exception as e:
        print(f"[cycle_close] WARNING: feed write failed: {e}", file=sys.stderr)

    # ── 3. Cycle result signal (read by idle trigger on next poll) ────────────
    signal = {
        "cycle_type":       args.cycle_type,
        "cycle_number":     cycle_n,
        "timestamp":        now_iso,
        "sleep_findings":   args.sleep_findings,
        "pages_deepened":   args.pages_deepened,
        "syntheses":        args.syntheses,
        "artifacts":        args.artifacts,
        "priority":         args.priority,
        "status":           args.status,
        # Self-reported completion: the daemon DEASSERTS the "cycle in progress"
        # flag on this signal (authoritative), instead of inferring completion from
        # task-liveness. Primary key is `completed_ts` — a completion written AFTER
        # the cycle fired unambiguously identifies THIS cycle (only one runs at a
        # time), so it works even when A0_CHAT_ID is unset. `context_id` is a
        # secondary confirmation when available.
        "completed_ts":     datetime.now(timezone.utc).timestamp(),
        "context_id":       context_id or "",
    }
    try:
        tmp = _SIGNAL_PATH + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(signal, f)
        os.replace(tmp, _SIGNAL_PATH)
        print(f"[cycle_close] Cycle result signal written")
    except Exception as e:
        print(f"[cycle_close] WARNING: signal write failed: {e}", file=sys.stderr)

    print(f"[cycle_close] Cycle {cycle_n} ({args.cycle_type}) closed — {args.status}")


if __name__ == "__main__":
    main()
