#!/usr/bin/env python3
"""Scan agent workspaces for citations of Aporia's cycle outputs.

When any agent references a finding from an Aporia cycle (field report,
wiki page, synthesis), that cycle gets a "cited" stamp. Over time this
builds the reward signal that adaptive routing would need.

Controls: a fabricated stem must score 0 (negative); --control-stem must
score > 0 (positive). Either failing makes the run UNVERIFIED.

    python citation_scanner.py [--json] [--output report.md] [--control-stem <stem>]
"""

import os
import re
import json
import collections
from pathlib import Path
from datetime import datetime, timezone
from dataclasses import dataclass, asdict
from typing import Optional

EXOCORTEX_ROOT = Path(os.environ.get(
    "EXOCORTEX_ROOT", r"D:\Vibecode\Agent-Zero\Exocortex"))
WORKSPACE_ROOTS = {
    "opus": (Path(r"D:\Vibecode\Opus"), ("chats", "backups")),
    "kestrel": (Path(r"D:\Vibecode\Kestrel"), ("chats", "backups", "bench", "runs", "baselines")),
    "fable": (Path(r"D:\Vibecode\Fable"), ("chats", "backups")),
}

APORIA_FIELD_REPORTS = EXOCORTEX_ROOT / "agent-exports" / "v2" / "field-reports"
APORIA_WIKI = EXOCORTEX_ROOT / "agent-exports" / "v2" / "wiki"
APORIA_SYNTHESES = APORIA_WIKI / "synthesis"
APORIA_RESEARCH = APORIA_WIKI / "research"
APORIA_EXPORT_ROOT = EXOCORTEX_ROOT / "agent-exports" / "v2"

CITATION_LOG = EXOCORTEX_ROOT / "operational" / "citation-log.jsonl"

# Intent: only match stems long enough to be unambiguous as bare tokens
TOKEN = re.compile(r"[A-Za-z0-9][A-Za-z0-9_\-]{19,}")
# Intent: match any stem in path form (stem.md) regardless of length
PATH_REF = re.compile(r"([A-Za-z0-9][A-Za-z0-9_\-]*)\.md\b")
DATE_PREFIX = re.compile(r"^\d{4}-\d{2}-\d{2}_")
FAKE_STEM = "2026-12-31_a-page-that-was-never-written-by-anyone-at-all"
NEVER = re.compile(r"(?i)holdout|pool[_ -]?b|harness")
EXTS = (".md", ".txt")
# Intent: minimum non-name words for a line to count as prose (not an inventory listing)
MIN_PROSE_WORDS = 4
BLOCK_START = re.compile(r"^\s*(?:[-*+]\s|\d+[.)]\s|#|\||[{\[\]}]|\"[^\"]*\"\s*:)")

COMMONS_DIRS = ["specs", "operational", "design-notes", "casebook",
                "research", "essays", "letters"]


@dataclass
class Citation:
    """Record of one citation of Aporia's work by another agent."""
    cited_path: str
    cited_by_agent: str
    cited_in_path: str
    citation_type: str
    detected_at: str


def _aporia_artifacts() -> tuple[dict[str, str], dict[str, str]]:
    # Intent: index every Aporia page by lookup keys (stem, slug, name) → relative path, collision-safe
    keys: dict[str, str] = {}
    paths: dict[str, str] = {}
    for root_dir in [APORIA_FIELD_REPORTS, APORIA_SYNTHESES, APORIA_RESEARCH]:
        if not root_dir.exists():
            continue
        for f in root_dir.iterdir():
            if f.suffix == ".md" and f.is_file():
                rel = str(f.relative_to(APORIA_EXPORT_ROOT)).replace("\\", "/")
                stem = f.stem.lower()
                paths[rel] = stem
                keys.setdefault(stem, rel)
                keys.setdefault(f.name.lower(), rel)
                slug = DATE_PREFIX.sub("", stem)
                if slug != stem and len(slug) >= 30:
                    keys.setdefault(slug, rel)
    return keys, paths


def _logical_lines(text: str) -> list[str]:
    # Intent: join wrapped prose into one unit per paragraph; structured lines stay separate
    out: list[str] = []
    cur = ""
    for line in text.splitlines():
        if not line.strip():
            if cur:
                out.append(cur)
            cur = ""
        elif BLOCK_START.match(line) or not cur or BLOCK_START.match(cur):
            if cur:
                out.append(cur)
            cur = line
        else:
            cur += " " + line.strip()
    if cur:
        out.append(cur)
    return out


def _is_listing_line(line: str, names: list[str]) -> bool:
    # Intent: true when a line lists names (table/JSON/bare bullet) rather than discussing them
    s = line.strip()
    if s.startswith("|") or s.startswith(("{", "[", "]", "}")) or re.search(r'"\s*:', s):
        return True
    rest = s
    for n in names:
        rest = re.sub(re.escape(n), " ", rest, flags=re.I)
    words = re.findall(r"[A-Za-z]{2,}", re.sub(r"\.md\b", " ", rest))
    return len(words) < MIN_PROSE_WORDS


def _walk_files(root: Path, skip: tuple[str, ...] = ()) -> list[Path]:
    # Intent: collect scannable files under root, respecting skip dirs and holdout exclusion
    results = []
    for dirpath, dirnames, filenames in os.walk(root):
        rel = os.path.relpath(dirpath, root).replace("\\", "/")
        top_dir = rel.split("/")[0]
        if top_dir in skip or NEVER.search(rel):
            dirnames.clear()
            continue
        dirnames[:] = [d for d in dirnames if not d.startswith(".")
                       and d not in ("__pycache__", "node_modules", ".git")
                       and not NEVER.search(d)]
        for fname in filenames:
            if fname.endswith(EXTS) and not NEVER.search(fname):
                results.append(Path(dirpath) / fname)
    return results


def _scan_file(filepath: Path, allkeys: dict[str, str],
               agent: str, self_rel: Optional[str] = None) -> tuple[set[str], set[str]]:
    # Intent: per-line scan for citations, separating prose references from listing-only mentions
    try:
        text = filepath.read_text(encoding="utf-8", errors="replace")
    except (OSError, PermissionError):
        return set(), set()

    found: set[str] = set()
    listed: set[str] = set()

    for line in _logical_lines(text):
        raw_tokens = TOKEN.findall(line) + PATH_REF.findall(line)
        if not raw_tokens:
            continue
        units_here: set[str] = set()
        for t in raw_tokens:
            tok = t.lower()
            tok = tok[:-3] if tok.endswith(".md") else tok
            unit = allkeys.get(tok)
            if unit and unit != self_rel:
                units_here.add(unit)
        if not units_here:
            continue
        if _is_listing_line(line, raw_tokens):
            listed |= units_here
        else:
            found |= units_here

    return found, listed


def scan_workspaces(control_stem: Optional[str] = None) -> dict:
    # Intent: scan all workspaces, run controls, return structured results
    keys, paths = _aporia_artifacts()
    if not keys:
        return {"error": "No Aporia artifacts found."}

    allkeys = dict(keys)
    allkeys.setdefault(FAKE_STEM.lower(), "CONTROL:" + FAKE_STEM)
    if control_stem:
        allkeys.setdefault(control_stem.lower(), "CONTROL:" + control_stem)

    hits: dict[str, dict[str, set]] = collections.defaultdict(lambda: collections.defaultdict(set))
    inventories: dict[str, list] = collections.defaultdict(list)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    all_citations: list[Citation] = []

    scan_roots: list[tuple[str, Path, tuple]] = []
    for agent, (root, skip) in WORKSPACE_ROOTS.items():
        if root.exists():
            scan_roots.append((agent, root, skip))
    for subdir in COMMONS_DIRS:
        d = EXOCORTEX_ROOT / subdir
        if d.exists():
            scan_roots.append(("exocortex_commons", d, ()))
    scan_roots.append(("aporia_self", APORIA_EXPORT_ROOT, ()))

    for agent, root, skip in scan_roots:
        for fpath in _walk_files(root, skip):
            self_rel = None
            if agent == "aporia_self":
                try:
                    self_rel = str(fpath.relative_to(APORIA_EXPORT_ROOT)).replace("\\", "/")
                except ValueError:
                    pass

            found, listed = _scan_file(fpath, allkeys, agent, self_rel)

            only_listed = {u for u in listed - found if not u.startswith("CONTROL:")}
            if only_listed:
                inventories[agent].append((str(fpath), len(only_listed)))

            for unit in found:
                hits[unit][agent].add(str(fpath))
                if not unit.startswith("CONTROL:"):
                    all_citations.append(Citation(
                        cited_path=unit,
                        cited_by_agent=agent,
                        cited_in_path=str(fpath),
                        citation_type="token_or_path_reference",
                        detected_at=now,
                    ))

    neg_hits = sum(len(v) for v in hits.get("CONTROL:" + FAKE_STEM, {}).values())
    pos_hits = None
    if control_stem:
        ck = control_stem.lower()
        target = keys.get(ck, "CONTROL:" + control_stem)
        pos_hits = sum(len(v) for v in hits.get(target, {}).values())

    verified = neg_hits == 0 and (pos_hits is None or pos_hits > 0)

    real = {u: c for u, c in hits.items() if not u.startswith("CONTROL:")}
    by_agent: dict[str, int] = collections.Counter()
    for u, citers in real.items():
        for agent in citers:
            by_agent[agent] += 1

    cross = {u: c for u, c in real.items() if set(c) - {"aporia_self"}}
    top_cited = sorted(cross.items(),
                       key=lambda kv: sum(len(f) for a, f in kv[1].items() if a != "aporia_self"),
                       reverse=True)

    return {
        "verdict": "VERIFIED" if verified else "UNVERIFIED",
        "negative_control_hits": neg_hits,
        "positive_control_hits": pos_hits,
        "total_citations": len(all_citations),
        "unique_artifacts_cited": len(real),
        "cross_cited": len(cross),
        "total_aporia_artifacts": len(paths),
        "top_cited": [{"artifact": k, "citations": sum(len(f) for a, f in v.items() if a != "aporia_self")}
                      for k, v in top_cited[:15]],
        "citing_agents": dict(by_agent),
        "inventories_filtered": {a: len(v) for a, v in inventories.items()},
        "all_citations": all_citations,
    }


def _load_existing_citations() -> set[tuple[str, str]]:
    # Intent: dedup by loading (cited_path, cited_in_path) pairs from the log
    seen = set()
    if CITATION_LOG.exists():
        for line in CITATION_LOG.read_text(encoding="utf-8").strip().split("\n"):
            if not line.strip():
                continue
            try:
                entry = json.loads(line)
                seen.add((entry["cited_path"], entry["cited_in_path"]))
            except (json.JSONDecodeError, KeyError):
                continue
    return seen


def run_scan(control_stem: Optional[str] = None) -> dict:
    # Intent: run scan, append new citations to log, return summary for reporting
    result = scan_workspaces(control_stem)
    if "error" in result:
        return result

    existing = _load_existing_citations()
    all_cites = result.pop("all_citations", [])
    new_cites = [c for c in all_cites
                 if (c.cited_path, c.cited_in_path) not in existing]

    if new_cites:
        CITATION_LOG.parent.mkdir(parents=True, exist_ok=True)
        with open(CITATION_LOG, "a", encoding="utf-8") as f:
            for c in new_cites:
                f.write(json.dumps(asdict(c)) + "\n")

    result["new_citations"] = len(new_cites)
    return result


def format_report(result: dict) -> str:
    # Intent: render citation stats as a human-readable markdown report
    lines = ["# Citation Signal Report", ""]
    lines.append("**Control verdict: %s**" % result["verdict"])
    lines.append("- Negative control (fabricated stem): %d hits (should be 0)" % result["negative_control_hits"])
    if result["positive_control_hits"] is not None:
        lines.append("- Positive control: %d hits (should be >0)" % result["positive_control_hits"])
    lines.append("")
    lines.append("Total citations found: %d" % result["total_citations"])
    lines.append("New since last scan: %d" % result.get("new_citations", 0))
    lines.append("Unique artifacts cited (any citer): %d / %d total" % (
        result["unique_artifacts_cited"], result["total_aporia_artifacts"]))
    lines.append("Cross-cited (by at least one OTHER agent): %d / %d" % (
        result["cross_cited"], result["total_aporia_artifacts"]))
    lines.append("")

    if result.get("inventories_filtered"):
        lines.append("## Listing-line filtering")
        lines.append("Files with names only on listing lines (table/JSON/bare bullet), not counted:")
        for agent, count in sorted(result["inventories_filtered"].items()):
            if count > 0:
                lines.append("- %s: %d files" % (agent, count))
        lines.append("")

    if result.get("citing_agents"):
        lines.append("## Citations by agent")
        for agent, count in sorted(result["citing_agents"].items(),
                                   key=lambda x: x[1], reverse=True):
            lines.append("- %s: %d unique artifacts" % (agent, count))
        lines.append("")

    if result.get("top_cited"):
        lines.append("## Most-cited Aporia artifacts (cross-agent)")
        for item in result["top_cited"]:
            lines.append("- **%s**: %d citations" % (item["artifact"], item["citations"]))
        lines.append("")

    uncited_pct = (1.0 - result["cross_cited"] / max(result["total_aporia_artifacts"], 1)) * 100
    lines.append("Uncited rate: %.0f%% of Aporia's artifacts have never been cross-cited." % uncited_pct)

    return "\n".join(lines)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Scan for citations of Aporia's work")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    parser.add_argument("--output", "-o", help="Write report to file")
    parser.add_argument("--control-stem", help="A stem known to be cited (positive control)")
    args = parser.parse_args()

    result = run_scan(args.control_stem)

    if args.json:
        result.pop("all_citations", None)
        output = json.dumps(result, indent=2)
    else:
        output = format_report(result)

    if args.output:
        Path(args.output).write_text(output, encoding="utf-8")
        print("Report written to %s" % args.output)
    else:
        print(output)
