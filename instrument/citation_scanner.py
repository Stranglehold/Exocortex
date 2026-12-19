#!/usr/bin/env python3
"""Scan agent workspaces for citations of Aporia's cycle outputs.

When any agent references a finding from an Aporia cycle (field report,
wiki page, synthesis), that cycle gets a "cited" stamp. Over time this
builds the reward signal that adaptive routing would need.
"""

import os
import re
import json
from pathlib import Path
from datetime import datetime, timezone
from dataclasses import dataclass, asdict
from typing import Optional

EXOCORTEX_ROOT = Path(os.environ.get(
    "EXOCORTEX_ROOT", r"D:\Vibecode\Agent-Zero\Exocortex"))
WORKSPACE_ROOTS = {
    "opus": Path(r"D:\Vibecode\Opus"),
    "kestrel": Path(r"D:\Vibecode\Kestrel"),
    "fable": Path(r"D:\Vibecode\Fable"),
}

# Aporia's output directories
APORIA_FIELD_REPORTS = EXOCORTEX_ROOT / "agent-exports" / "v2" / "field-reports"
APORIA_WIKI = EXOCORTEX_ROOT / "agent-exports" / "v2" / "wiki"
APORIA_SYNTHESES = APORIA_WIKI / "synthesis"
APORIA_RESEARCH = APORIA_WIKI / "research"

# Output
CITATION_LOG = EXOCORTEX_ROOT / "operational" / "citation-log.jsonl"


@dataclass
class Citation:
    """Record of one citation of Aporia's work by another agent."""
    cited_path: str       # path to the Aporia artifact being cited
    cited_by_agent: str   # which agent's workspace contains the citation
    cited_in_path: str    # path to the file containing the citation
    citation_type: str    # "path_reference", "title_reference", "content_quote"
    detected_at: str      # ISO timestamp of detection


def _aporia_artifacts() -> dict[str, str]:
    # Intent: index every Aporia output file by stem and name for fast citation lookup
    """Build lookup tables: filename/stem → relative path of the Aporia artifact."""
    artifacts = {}
    for root_dir in [APORIA_FIELD_REPORTS, APORIA_SYNTHESES, APORIA_RESEARCH]:
        if not root_dir.exists():
            continue
        for f in root_dir.iterdir():
            if f.suffix == ".md" and f.is_file():
                rel = str(f.relative_to(EXOCORTEX_ROOT)).replace("\\", "/")
                artifacts[f.stem] = rel
                artifacts[f.name] = rel
    return artifacts


def _build_search_index(artifacts: dict[str, str]) -> tuple[set[str], dict[str, str]]:
    # Intent: build a token→path dict for O(tokens) substring matching per file
    """Build a fast string-search index: set of searchable tokens → artifact path."""
    # Map every unique searchable string to its canonical artifact path
    token_to_path: dict[str, str] = {}
    tokens: set[str] = set()
    for name, path in artifacts.items():
        token_to_path[name] = path
        token_to_path[path] = path
        # Also match the path with backslashes (Windows)
        token_to_path[path.replace("/", "\\")] = path
        tokens.add(name)
        tokens.add(path)
    return tokens, token_to_path


def _scan_file(filepath: Path, tokens: set[str],
               token_to_path: dict[str, str], agent: str) -> list[Citation]:
    # Intent: check one file for substring matches against Aporia artifact tokens
    """Scan one file for references to Aporia artifacts using fast string search."""
    try:
        text = filepath.read_text(encoding="utf-8", errors="replace")
    except (OSError, PermissionError):
        return []

    citations = []
    seen_paths: set[str] = set()
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    # Single pass: check each token against the file text
    for token, cited_path in token_to_path.items():
        if cited_path in seen_paths:
            continue
        if token in text:
            seen_paths.add(cited_path)
            citations.append(Citation(
                cited_path=cited_path,
                cited_by_agent=agent,
                cited_in_path=str(filepath),
                citation_type="path_reference",
                detected_at=now,
            ))

    return citations


def scan_workspaces() -> list[Citation]:
    # Intent: walk all agent workspaces + Exocortex commons to find every Aporia citation
    """Scan all agent workspaces for citations of Aporia's work."""
    artifacts = _aporia_artifacts()
    if not artifacts:
        print("No Aporia artifacts found.")
        return []

    tokens, token_to_path = _build_search_index(artifacts)
    all_citations = []

    for agent, root in WORKSPACE_ROOTS.items():
        if not root.exists():
            continue
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames if not d.startswith(".")
                           and d not in ("__pycache__", "node_modules", ".git")]
            depth = str(dirpath).replace(str(root), "").count(os.sep)
            if depth >= 3:
                dirnames.clear()
                continue
            for fname in filenames:
                if not fname.endswith(".md"):
                    continue
                fpath = Path(dirpath) / fname
                cites = _scan_file(fpath, tokens, token_to_path, agent)
                all_citations.extend(cites)

    # Also scan the Exocortex commons but not agent-exports (self-citation)
    commons_dirs = ["specs", "operational", "design-notes", "casebook",
                    "research", "essays", "letters"]
    for subdir in commons_dirs:
        d = EXOCORTEX_ROOT / subdir
        if not d.exists():
            continue
        for f in d.rglob("*.md"):
            cites = _scan_file(f, tokens, token_to_path, "exocortex_commons")
            all_citations.extend(cites)

    return all_citations


def _load_existing_citations() -> set[tuple[str, str]]:
    # Intent: dedup by loading (cited_path, cited_in_path) pairs from the log
    """Load already-logged citations to avoid duplicates."""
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


def run_scan() -> dict:
    # Intent: run a full scan, append new citations to the log, return summary stats
    """Run the full citation scan and append new citations to the log."""
    all_cites = scan_workspaces()
    existing = _load_existing_citations()

    new_cites = [c for c in all_cites
                 if (c.cited_path, c.cited_in_path) not in existing]

    if new_cites:
        CITATION_LOG.parent.mkdir(parents=True, exist_ok=True)
        with open(CITATION_LOG, "a", encoding="utf-8") as f:
            for c in new_cites:
                f.write(json.dumps(asdict(c)) + "\n")

    # Summary by cited artifact
    by_artifact: dict[str, int] = {}
    for c in all_cites:
        by_artifact[c.cited_path] = by_artifact.get(c.cited_path, 0) + 1

    # Sort by citation count
    top_cited = sorted(by_artifact.items(), key=lambda x: x[1], reverse=True)

    return {
        "total_citations": len(all_cites),
        "new_citations": len(new_cites),
        "unique_artifacts_cited": len(by_artifact),
        "total_aporia_artifacts": len(_aporia_artifacts()) // 2,  # div by 2 because stem and name
        "top_cited": [{"artifact": k, "citations": v} for k, v in top_cited[:15]],
        "citing_agents": {agent: sum(1 for c in all_cites if c.cited_by_agent == agent)
                         for agent in set(c.cited_by_agent for c in all_cites)},
    }


def format_report(result: dict) -> str:
    # Intent: render citation stats as a markdown report with top-cited and agent breakdown
    """Render the citation scan as a readable report."""
    lines = ["# Citation Signal Report", ""]
    lines.append(f"Total citations found: {result['total_citations']}")
    lines.append(f"New since last scan: {result['new_citations']}")
    lines.append(f"Unique Aporia artifacts cited: {result['unique_artifacts_cited']} "
                 f"/ {result['total_aporia_artifacts']} total")
    lines.append("")

    if result["citing_agents"]:
        lines.append("## Citations by agent")
        for agent, count in sorted(result["citing_agents"].items(),
                                   key=lambda x: x[1], reverse=True):
            lines.append(f"- {agent}: {count}")
        lines.append("")

    if result["top_cited"]:
        lines.append("## Most-cited Aporia artifacts")
        for item in result["top_cited"]:
            lines.append(f"- **{item['artifact']}**: {item['citations']} citations")
        lines.append("")

    uncited_pct = (1.0 - result["unique_artifacts_cited"] / max(result["total_aporia_artifacts"], 1)) * 100
    lines.append(f"Uncited rate: {uncited_pct:.0f}% of Aporia's artifacts have never been cited.")

    return "\n".join(lines)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Scan for citations of Aporia's work")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    parser.add_argument("--output", "-o", help="Write report to file")
    args = parser.parse_args()

    result = run_scan()

    if args.json:
        output = json.dumps(result, indent=2)
    else:
        output = format_report(result)

    if args.output:
        Path(args.output).write_text(output, encoding="utf-8")
        print(f"Report written to {args.output}")
    else:
        print(output)
