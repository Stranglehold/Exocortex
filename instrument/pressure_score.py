#!/usr/bin/env python3
"""Compute staleness pressure scores for Exocortex artifacts.

Scans generated and operational files, scores each on how urgently it needs
attention. Output is a pressure map: what's going stale, what's been verified
recently, what might contradict current state. Agents query it to find what
needs a RETURN step.
"""

import os
import re
import json
import time
import hashlib
from pathlib import Path
from datetime import datetime, timezone, timedelta
from dataclasses import dataclass, field, asdict
from typing import Optional

# ── Config ────────────────────────────────────────────────────────────────────

EXOCORTEX_ROOT = Path(os.environ.get(
    "EXOCORTEX_ROOT", r"D:\Vibecode\Agent-Zero\Exocortex"))
WORKSPACE_ROOTS = [
    Path(r"D:\Vibecode\Opus"),
    Path(r"D:\Vibecode\Kestrel"),
    Path(r"D:\Vibecode\Fable"),
]

# ── Cadence expectations ──────────────────────────────────────────────────────
# Maps path patterns to expected update cadence in days. A file older than its
# cadence is stale. The score rises linearly with how many cadences have passed.

CADENCE_RULES = [
    # Operational files — expected to be updated frequently
    {"pattern": "operational/last-live-control.md", "cadence_days": 3,
     "description": "Standing mechanisms tracker"},
    {"pattern": "operational/corrections-ledger.md", "cadence_days": 7,
     "description": "Corrections record"},
    {"pattern": "**/NOW.md", "cadence_days": 1,
     "description": "Agent living-truth file"},
    {"pattern": "**/STATE.md", "cadence_days": 7,
     "description": "Agent state archive"},
    {"pattern": "**/FINDINGS.md", "cadence_days": 7,
     "description": "Findings register"},
    {"pattern": "**/inbox_status.md", "cadence_days": 1,
     "description": "Inbox status tracker"},

    # Active design and specs — moderate cadence
    {"pattern": "specs/*.md", "cadence_days": 60,
     "description": "Specification document"},
    {"pattern": "**/design-notes/*.md", "cadence_days": 30,
     "description": "Design note"},
    {"pattern": "buildplans/*.md", "cadence_days": 30,
     "description": "Build plan"},

    # Research — these age gracefully
    {"pattern": "**/research/*.md", "cadence_days": 60,
     "description": "Research document"},

    # Reference and archival — long cadence, these are meant to stand
    {"pattern": "**/essays/*.md", "cadence_days": 365,
     "description": "Essay (archival)"},
    {"pattern": "casebook/*.md", "cadence_days": 90,
     "description": "Casebook card"},
    {"pattern": "chronology/**/*.md", "cadence_days": 365,
     "description": "Historical record (archival)"},
    {"pattern": "identity/*.md", "cadence_days": 90,
     "description": "Identity document"},
    {"pattern": "letters/**/*.md", "cadence_days": 365,
     "description": "Correspondence (archival)"},
    {"pattern": "journals/**/*.md", "cadence_days": 365,
     "description": "Journal entry (archival)"},
    {"pattern": "agent-exports/**/*.md", "cadence_days": 365,
     "description": "Agent export (archival)"},
    {"pattern": "docs/**/*.md", "cadence_days": 90,
     "description": "Documentation"},
    {"pattern": "skills/*.md", "cadence_days": 90,
     "description": "Skill document"},
    {"pattern": "eval/**/*.md", "cadence_days": 90,
     "description": "Evaluation document"},

    # Code — cadence depends on whether it's active infrastructure
    {"pattern": "harness/*.py", "cadence_days": 30,
     "description": "Harness runner"},
    {"pattern": "instrument/*.py", "cadence_days": 60,
     "description": "Instrument script"},
    {"pattern": "eval_framework/*.py", "cadence_days": 60,
     "description": "Eval framework"},
]

# Default cadence for files matching no rule — generous to avoid noise
DEFAULT_CADENCE_DAYS = 90


@dataclass
class PressureScore:
    """Staleness score for one artifact."""
    path: str
    description: str
    age_days: float
    cadence_days: float
    staleness_ratio: float  # age / cadence — >1.0 means overdue
    pressure: str           # "fresh", "aging", "stale", "critical"
    last_modified: str
    size_bytes: int
    has_verification_claim: bool = False
    last_verification_date: Optional[str] = None
    verification_age_days: Optional[float] = None


_git_time_cache: dict[Path, dict[str, float]] = {}

def _load_git_times(root: Path) -> dict[str, float]:
    # Intent: batch-load all git commit times in one call instead of per-file (100x faster on Windows)
    """Load a map of {relative_path: epoch_timestamp} for all tracked files in one git call."""
    if root in _git_time_cache:
        return _git_time_cache[root]
    import subprocess
    times: dict[str, float] = {}
    try:
        result = subprocess.run(
            ["git", "-C", str(root), "log", "--format=%ct", "--name-only", "--diff-filter=ACMR", "HEAD"],
            capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            current_time = None
            for line in result.stdout.splitlines():
                line = line.strip()
                if not line:
                    continue
                if line.isdigit() and len(line) >= 10:
                    current_time = float(line)
                elif current_time is not None and line not in times:
                    times[line.replace("\\", "/")] = current_time
    except (subprocess.TimeoutExpired, ValueError, OSError):
        pass
    _git_time_cache[root] = times
    return times


def _file_age_days(path: Path, root: Optional[Path] = None) -> float:
    # Intent: return elapsed days since content last changed (git time for tracked files, mtime for generated)
    """Days since file content last changed. Uses git commit time for tracked files, mtime for untracked."""
    if root is not None:
        git_times = _load_git_times(root)
        rel = str(path.relative_to(root)).replace("\\", "/")
        if rel in git_times:
            commit_dt = datetime.fromtimestamp(git_times[rel], tz=timezone.utc)
            return (datetime.now(timezone.utc) - commit_dt).total_seconds() / 86400
    mtime = datetime.fromtimestamp(path.stat().st_mtime, tz=timezone.utc)
    return (datetime.now(timezone.utc) - mtime).total_seconds() / 86400


def _match_cadence(rel_path: str) -> tuple[float, str]:
    # Intent: match a file path to its expected update cadence via glob rules
    """Find the cadence rule for a relative path. Returns (cadence_days, description)."""
    from fnmatch import fnmatch
    for rule in CADENCE_RULES:
        if fnmatch(rel_path, rule["pattern"]) or fnmatch(rel_path.replace("\\", "/"), rule["pattern"]):
            return rule["cadence_days"], rule["description"]
    return DEFAULT_CADENCE_DAYS, "Uncategorized document"


def _pressure_label(ratio: float) -> str:
    # Intent: bucket age/cadence ratio into fresh/aging/stale/critical
    """Convert staleness ratio to a human-readable pressure label."""
    if ratio < 0.5:
        return "fresh"
    elif ratio < 1.0:
        return "aging"
    elif ratio < 2.0:
        return "stale"
    else:
        return "critical"


# ── Verification detection ────────────────────────────────────────────────────
# Looks for patterns in document text that suggest a verification claim.

# Intent: match verification claims while excluding negated forms like "not verified since"
_VERIFY_PATTERNS = [
    re.compile(r"(?i)(?<!\bnot\s)(?<!\bnever\s)\bverified\b.*\b(\d{4}-\d{2}-\d{2})\b"),
    re.compile(r"(?i)(?<!\bnot\s)(?<!\bnever\s)\btested\b.*\b(\d{4}-\d{2}-\d{2})\b"),
    re.compile(r"(?i)(?<!\bnot\s)(?<!\bnever\s)\blast\s+(fired|tested|checked|verified)\b.*\b(\d{4}-\d{2}-\d{2})\b"),
    re.compile(r"(?i)\b(\d{4}-\d{2}-\d{2})\b.*(?<!\bnot\s)(?<!\bnever\s)\b(verified|tested|confirmed)\b"),
]

_DATE_RE = re.compile(r"\b(20\d{2}-\d{2}-\d{2})\b")


def _find_latest_verification(text: str) -> Optional[str]:
    # Intent: find the newest date near a verification keyword in document text
    """Extract the most recent verification date from document text."""
    dates = []
    for pat in _VERIFY_PATTERNS:
        for m in pat.finditer(text):
            for g in m.groups():
                if _DATE_RE.match(g or ""):
                    dates.append(g)
    if not dates:
        return None
    dates.sort(reverse=True)
    return dates[0]


_RETIRED_PATTERNS = [
    re.compile(r"(?i)\b(retired|deprecated|superseded|archived|obsolete)\b"),
]


def _is_retired(text: str) -> bool:
    # Intent: detect retired/deprecated docs so they get zero pressure
    """Check if the first 500 chars suggest this document is explicitly retired."""
    head = text[:500]
    return any(p.search(head) for p in _RETIRED_PATTERNS)


def score_file(path: Path, root: Path, require_rule: bool = False) -> Optional[PressureScore]:
    # Intent: score one file's staleness by comparing its age to its expected cadence
    """Compute the pressure score for a single file. If require_rule, skip files matching no cadence rule."""
    if not path.is_file() or path.suffix not in (".md", ".py", ".json"):
        return None
    if path.name.startswith(".") or "__pycache__" in str(path):
        return None

    rel = str(path.relative_to(root)).replace("\\", "/")
    age = _file_age_days(path, root)
    cadence, desc = _match_cadence(rel)
    if require_rule and desc == "Uncategorized document":
        return None
    ratio = age / cadence if cadence > 0 else 0.0

    has_verify = False
    verify_date = None
    verify_age = None
    retired = False

    if path.suffix == ".md":
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
            retired = _is_retired(text)
            verify_date = _find_latest_verification(text)
            if verify_date:
                has_verify = True
                try:
                    vd = datetime.strptime(verify_date, "%Y-%m-%d").replace(tzinfo=timezone.utc)
                    verify_age = (datetime.now(timezone.utc) - vd).total_seconds() / 86400
                except ValueError:
                    pass
        except (OSError, PermissionError):
            pass

    # Retired documents get zero pressure — they're explicitly done
    if retired:
        ratio = 0.0

    return PressureScore(
        path=rel,
        description=desc,
        age_days=round(age, 1),
        cadence_days=cadence,
        staleness_ratio=round(ratio, 2),
        pressure=_pressure_label(ratio),
        last_modified=datetime.fromtimestamp(
            path.stat().st_mtime, tz=timezone.utc).strftime("%Y-%m-%d %H:%M"),
        size_bytes=path.stat().st_size,
        has_verification_claim=has_verify,
        last_verification_date=verify_date,
        verification_age_days=round(verify_age, 1) if verify_age is not None else None,
    )


ALLOWED_DOT_DIRS = {".claude"}

def scan_root(root: Path, max_depth: int = 3, require_rule: bool = False) -> list[PressureScore]:
    # Intent: walk a directory tree and return pressure scores for every eligible file
    """Scan a root directory and score all eligible files. If require_rule, skip files matching no cadence rule."""
    scores = []
    for dirpath, dirnames, filenames in os.walk(root):
        rel_to_root = Path(dirpath).relative_to(root)
        depth = len(rel_to_root.parts) if str(rel_to_root) != "." else 0
        if depth >= max_depth:
            dirnames.clear()
            continue
        dirnames[:] = [d for d in dirnames
                       if (not d.startswith(".") or d in ALLOWED_DOT_DIRS)
                       and d not in ("__pycache__", "node_modules", ".git",
                                     "backups", "archive")]
        for fname in filenames:
            fpath = Path(dirpath) / fname
            s = score_file(fpath, root, require_rule=require_rule)
            if s:
                scores.append(s)
    return scores


def build_pressure_map(include_workspaces: bool = True, require_rule: bool = True) -> dict:
    # Intent: aggregate pressure scores across all roots into a summary map with top-N rankings
    """Build the full pressure map across the Exocortex and optionally agent workspaces.
    If require_rule (default True), only files matching a cadence rule are scored — this avoids
    marking documentation and one-time files as critical when they have no expected update cadence."""
    all_scores = []

    # Exocortex
    exo_scores = scan_root(EXOCORTEX_ROOT, require_rule=require_rule)
    for s in exo_scores:
        s.path = f"Exocortex/{s.path}"
    all_scores.extend(exo_scores)

    # Agent workspaces
    if include_workspaces:
        for ws in WORKSPACE_ROOTS:
            if ws.exists():
                ws_scores = scan_root(ws, max_depth=2, require_rule=require_rule)
                for s in ws_scores:
                    s.path = f"{ws.name}/{s.path}"
                all_scores.extend(ws_scores)

    all_scores.sort(key=lambda s: s.staleness_ratio, reverse=True)

    # Summary statistics
    critical = [s for s in all_scores if s.pressure == "critical"]
    stale = [s for s in all_scores if s.pressure == "stale"]
    aging = [s for s in all_scores if s.pressure == "aging"]
    fresh = [s for s in all_scores if s.pressure == "fresh"]

    unverified_claims = [s for s in all_scores
                         if s.has_verification_claim and s.verification_age_days
                         and s.verification_age_days > 14]

    return {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "summary": {
            "total_files": len(all_scores),
            "critical": len(critical),
            "stale": len(stale),
            "aging": len(aging),
            "fresh": len(fresh),
            "stale_verifications": len(unverified_claims),
        },
        "top_pressure": [asdict(s) for s in all_scores[:20]],
        "stale_verifications": [asdict(s) for s in unverified_claims[:10]],
    }


def format_pressure_report(pmap: dict) -> str:
    # Intent: render the pressure map as a human-readable markdown table
    """Render the pressure map as a readable markdown report."""
    lines = ["# Pressure Map", ""]
    s = pmap["summary"]
    lines.append(f"Generated: {pmap['generated_at']}")
    lines.append(f"Total files scanned: {s['total_files']}")
    lines.append(f"Critical: {s['critical']} | Stale: {s['stale']} | "
                 f"Aging: {s['aging']} | Fresh: {s['fresh']}")
    if s["stale_verifications"]:
        lines.append(f"Stale verification claims: {s['stale_verifications']}")
    lines.append("")

    if pmap["top_pressure"]:
        lines.append("## Highest pressure (top 20)")
        lines.append("")
        lines.append("| File | Pressure | Age (days) | Cadence | Ratio | Last modified |")
        lines.append("|------|----------|-----------|---------|-------|---------------|")
        for item in pmap["top_pressure"]:
            lines.append(
                f"| {item['path']} | {item['pressure']} | {item['age_days']} | "
                f"{item['cadence_days']}d | {item['staleness_ratio']}x | {item['last_modified']} |"
            )
        lines.append("")

    if pmap["stale_verifications"]:
        lines.append("## Stale verification claims (>14 days since last verified date)")
        lines.append("")
        for item in pmap["stale_verifications"]:
            lines.append(f"- **{item['path']}**: last verified {item['last_verification_date']} "
                         f"({item['verification_age_days']}d ago)")
        lines.append("")

    return "\n".join(lines)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Compute pressure scores for Exocortex artifacts")
    parser.add_argument("--json", action="store_true", help="Output raw JSON instead of markdown")
    parser.add_argument("--no-workspaces", action="store_true",
                        help="Skip agent workspace scanning")
    parser.add_argument("--all-files", action="store_true",
                        help="Score all files, not just those matching a cadence rule")
    parser.add_argument("--output", "-o", help="Write report to file instead of stdout")
    args = parser.parse_args()

    pmap = build_pressure_map(include_workspaces=not args.no_workspaces,
                              require_rule=not args.all_files)

    if args.json:
        output = json.dumps(pmap, indent=2)
    else:
        output = format_pressure_report(pmap)

    if args.output:
        Path(args.output).write_text(output, encoding="utf-8")
        print(f"Report written to {args.output}")
    else:
        print(output)
