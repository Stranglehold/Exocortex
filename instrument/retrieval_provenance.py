#!/usr/bin/env python3
"""Measure retrieval vs generation in Aporia's cross-domain connections mechanically.

Reads chat.json logs from the container (via docker exec or mounted volume) to count
memory search calls per cycle. A cross-domain connection preceded by a search call with
a matching query is tagged RETRIEVAL; one with no preceding search is tagged GENERATION.

This avoids the demand effect of asking Aporia to self-report the source: the mechanical
signal (search calls with timestamps, queries, and result counts) already exists in
chat.json and doesn't require prompt changes.

    python retrieval_provenance.py --container agent-zero-v2 --cycles 20
    python retrieval_provenance.py --chats-dir /path/to/chats --cycles 20
"""
import argparse
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Optional

# Intent: define what counts as a cross-domain connection in field report text
CONNECTION_PATTERNS = [
    re.compile(r"(?i)cross[- ]domain\s+connection", re.MULTILINE),
    re.compile(r"(?i)connection\s+(?:between|across|linking)\s+", re.MULTILINE),
    re.compile(r"(?i)bridge[sd]?\s+(?:between|across)\s+", re.MULTILINE),
    re.compile(r"(?i)parallel\s+(?:between|with|to)\s+", re.MULTILINE),
    re.compile(r"(?i)resonance\s+(?:between|with)\s+", re.MULTILINE),
]

FIELD_REPORT_DIR = Path(os.environ.get(
    "FIELD_REPORTS", "D:/Vibecode/Agent-Zero/Exocortex/agent-exports/v2/field-reports"))


@dataclass
class SearchCall:
    """One memory search call from a chat.json log entry."""
    query: str
    timestamp: str
    result_count: Optional[int] = None


@dataclass
class CycleProvenance:
    """Provenance analysis for one cycle."""
    cycle_id: str
    chat_id: str
    search_calls: int
    unique_queries: int
    connections_found: int
    retrieval_tagged: int
    generation_tagged: int
    search_queries: list[str] = field(default_factory=list)


def parse_chat_json(data: dict) -> list[SearchCall]:
    # Intent: extract memory search calls from a chat.json log structure
    """Extract search calls from an A0 chat.json structure."""
    calls = []
    logs = data.get("log", {}).get("logs", [])
    for entry in logs:
        heading = entry.get("heading", "")
        if "Searching memories" in heading or "memory_search" in heading.lower():
            kvps = entry.get("kvps") or {}
            query = kvps.get("query", "")
            if query and "No relevant" not in query and "skipping" not in query.lower():
                calls.append(SearchCall(
                    query=query,
                    timestamp=entry.get("timestamp", ""),
                    result_count=kvps.get("results", kvps.get("count")),
                ))
    return calls


def load_chats_from_dir(chats_dir: str, limit: int = 50) -> dict[str, dict]:
    # Intent: load chat.json files from a local directory, most recent first
    """Load chat.json files from a directory, returning {chat_id: data}."""
    chats = {}
    chat_dir = Path(chats_dir)
    if not chat_dir.exists():
        return chats
    subdirs = sorted(chat_dir.iterdir(), key=lambda p: p.stat().st_mtime, reverse=True)
    for d in subdirs[:limit]:
        chat_file = d / "chat.json"
        if chat_file.exists():
            try:
                with open(chat_file, encoding="utf-8") as f:
                    chats[d.name] = json.load(f)
            except (json.JSONDecodeError, OSError):
                pass
    return chats


def load_chats_from_container(container: str, limit: int = 50) -> dict[str, dict]:
    # Intent: list and read chat.json files from inside a running Docker container
    """Read chat.json files from a running container via docker exec."""
    chats = {}
    try:
        result = subprocess.run(
            ["docker", "exec", container, "ls", "-t", "/a0/chats/"],
            capture_output=True, text=True, timeout=10)
        if result.returncode != 0:
            print("WARNING: cannot list container chats: %s" % result.stderr.strip(), file=sys.stderr)
            return chats
        dirs = [d.strip() for d in result.stdout.strip().split("\n") if d.strip()][:limit]
    except (subprocess.TimeoutExpired, OSError) as e:
        print("WARNING: container access failed: %s" % e, file=sys.stderr)
        return chats

    for chat_id in dirs:
        try:
            result = subprocess.run(
                ["docker", "exec", container, "cat", "/a0/chats/%s/chat.json" % chat_id],
                capture_output=True, text=True, timeout=10)
            if result.returncode == 0:
                chats[chat_id] = json.loads(result.stdout)
        except (subprocess.TimeoutExpired, json.JSONDecodeError, OSError):
            pass
    return chats


def find_connections_in_report(text: str) -> list[str]:
    # Intent: extract cross-domain connection claims from field report text using pattern matching
    """Find cross-domain connection sentences in field report text."""
    connections = []
    for pat in CONNECTION_PATTERNS:
        for m in pat.finditer(text):
            start = max(0, text.rfind("\n", 0, m.start()) + 1)
            end = text.find("\n", m.end())
            if end == -1:
                end = len(text)
            line = text[start:end].strip()
            if line and line not in connections:
                connections.append(line)
    return connections


def query_matches_connection(query: str, connection: str) -> bool:
    # Intent: heuristic check if a search query is related to a connection claim
    """Check if a search query plausibly relates to a connection (shared significant words)."""
    q_words = set(re.findall(r"\b[a-z]{4,}\b", query.lower()))
    c_words = set(re.findall(r"\b[a-z]{4,}\b", connection.lower()))
    stopwords = {"that", "this", "with", "from", "about", "which", "what", "have",
                 "been", "were", "their", "would", "could", "should", "between", "across"}
    q_sig = q_words - stopwords
    c_sig = c_words - stopwords
    if not q_sig or not c_sig:
        return False
    return len(q_sig & c_sig) >= 2


def analyze_cycle(chat_id: str, chat_data: dict, field_reports: dict[str, str]) -> Optional[CycleProvenance]:
    # Intent: for one cycle, count search calls and tag each connection as retrieval or generation
    """Analyze one cycle's search calls against its field report connections."""
    searches = parse_chat_json(chat_data)
    cycle_id = chat_data.get("name", chat_id)

    report_text = field_reports.get(chat_id, "")
    if not report_text:
        for key in field_reports:
            if chat_id in key or cycle_id in key:
                report_text = field_reports[key]
                break

    connections = find_connections_in_report(report_text) if report_text else []
    retrieval = 0
    generation = 0
    for conn in connections:
        if any(query_matches_connection(s.query, conn) for s in searches):
            retrieval += 1
        else:
            generation += 1

    return CycleProvenance(
        cycle_id=cycle_id,
        chat_id=chat_id,
        search_calls=len(searches),
        unique_queries=len(set(s.query for s in searches)),
        connections_found=len(connections),
        retrieval_tagged=retrieval,
        generation_tagged=generation,
        search_queries=[s.query for s in searches],
    )


def load_field_reports() -> dict[str, str]:
    # Intent: load all field reports by filename stem for matching against chat IDs
    """Load field report texts keyed by filename stem."""
    reports = {}
    if FIELD_REPORT_DIR.exists():
        for f in FIELD_REPORT_DIR.iterdir():
            if f.suffix == ".md":
                try:
                    reports[f.stem] = f.read_text(encoding="utf-8", errors="replace")
                except OSError:
                    pass
    return reports


def format_report(results: list[CycleProvenance]) -> str:
    # Intent: render analysis results as a human-readable markdown summary
    """Format analysis results as a markdown report."""
    lines = ["# Retrieval Provenance Report", ""]
    total_searches = sum(r.search_calls for r in results)
    total_connections = sum(r.connections_found for r in results)
    total_retrieval = sum(r.retrieval_tagged for r in results)
    total_generation = sum(r.generation_tagged for r in results)

    lines.append("Cycles analyzed: %d" % len(results))
    lines.append("Total search calls: %d (%.1f per cycle)" % (
        total_searches, total_searches / max(1, len(results))))
    lines.append("Cross-domain connections found: %d" % total_connections)
    if total_connections > 0:
        lines.append("Tagged retrieval: %d (%.0f%%)" % (
            total_retrieval, 100 * total_retrieval / total_connections))
        lines.append("Tagged generation: %d (%.0f%%)" % (
            total_generation, 100 * total_generation / total_connections))
    lines.append("")

    if results:
        lines.append("## Per-cycle breakdown")
        lines.append("")
        lines.append("| Cycle | Searches | Connections | Retrieval | Generation |")
        lines.append("|-------|----------|-------------|-----------|------------|")
        for r in results:
            lines.append("| %s | %d | %d | %d | %d |" % (
                r.cycle_id[:30], r.search_calls, r.connections_found,
                r.retrieval_tagged, r.generation_tagged))
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description="Mechanical retrieval provenance analysis")
    ap.add_argument("--container", default="agent-zero-v2",
                    help="Docker container name for live chat data")
    ap.add_argument("--chats-dir", help="Local directory with chat subdirs (overrides --container)")
    ap.add_argument("--cycles", type=int, default=20, help="Number of recent cycles to analyze")
    ap.add_argument("--json", help="Write raw results to JSON file")
    ap.add_argument("--output", "-o", help="Write report to file")
    args = ap.parse_args()

    if args.chats_dir:
        chats = load_chats_from_dir(args.chats_dir, limit=args.cycles)
        print("Loaded %d chats from %s" % (len(chats), args.chats_dir))
    else:
        chats = load_chats_from_container(args.container, limit=args.cycles)
        print("Loaded %d chats from container %s" % (len(chats), args.container))

    field_reports = load_field_reports()
    print("Loaded %d field reports" % len(field_reports))

    results = []
    for chat_id, data in chats.items():
        r = analyze_cycle(chat_id, data, field_reports)
        if r is not None:
            results.append(r)

    report = format_report(results)
    if args.output:
        Path(args.output).write_text(report, encoding="utf-8")
        print("Report written to %s" % args.output)
    else:
        print(report)

    if args.json:
        Path(args.json).write_text(
            json.dumps([asdict(r) for r in results], indent=2), encoding="utf-8")
        print("JSON written to %s" % args.json)


if __name__ == "__main__":
    main()
