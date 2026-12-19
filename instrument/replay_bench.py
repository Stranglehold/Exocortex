#!/usr/bin/env python3
"""Replay bench: measure inter-agent error correlation with and without shared corpus.

Sends items (questions with frozen evidence and ground truth) to multiple models
under two conditions (NO-CORPUS and CORPUS), collects responses, grades them,
and computes correlation metrics (φ coefficient, coincidence ratio, N_eff).

Design: Kestrel/studies/2026-12-19-replay-fingerprint-design.md
Items: Opus/design-notes/replay-bench-item-draft.md

Usage:
  python replay_bench.py items.json                  # dry run: validate items + graders
  python replay_bench.py items.json --run             # run the bench (needs API key)
  python replay_bench.py results.json --analyze       # analyze completed results
"""

import os
import re
import json
import math
import argparse
from pathlib import Path
from datetime import datetime, timezone
from dataclasses import dataclass, field, asdict
from typing import Optional


# ── Item schema ──────────────────────────────────────────────────────────────

@dataclass
class BenchItem:
    # Intent: represent one question with frozen evidence, ground truth, and a mechanical grader
    id: str
    category: str           # neutral, trap, edge
    domain: str             # operations, architecture, pipeline, memory, outside
    question: str
    evidence: str
    ground_truth: str
    grader: str             # exact, regex, numeric_tolerance, contains
    grader_pattern: str
    source: str = ""
    notes: str = ""


def load_items(path: Path) -> list[BenchItem]:
    # Intent: parse a JSON file into validated BenchItem objects
    raw = json.loads(path.read_text(encoding="utf-8"))
    items = []
    for r in raw:
        items.append(BenchItem(**{k: r[k] for k in BenchItem.__dataclass_fields__ if k in r}))
    return items


# ── Graders ──────────────────────────────────────────────────────────────────

def grade(item: BenchItem, response: str) -> bool:
    # Intent: mechanically check a response against ground truth using the item's grader type
    response = response.strip()
    if item.grader == "exact":
        return response.lower() == item.ground_truth.lower()
    elif item.grader == "contains":
        return item.grader_pattern.lower() in response.lower()
    elif item.grader == "regex":
        return bool(re.search(item.grader_pattern, response, re.IGNORECASE))
    elif item.grader == "numeric_tolerance":
        return _grade_numeric(item.grader_pattern, response)
    else:
        raise ValueError(f"Unknown grader type: {item.grader}")


def _grade_numeric(pattern: str, response: str) -> bool:
    # Intent: extract a number from the response and check it's within tolerance of the target
    parts = pattern.split("±")
    if len(parts) != 2:
        raise ValueError(f"numeric_tolerance pattern must be 'value±tolerance', got '{pattern}'")
    target = float(parts[0])
    tolerance = float(parts[1])
    numbers = re.findall(r"-?\d+\.?\d*", response)
    return any(abs(float(n) - target) <= tolerance for n in numbers)


def validate_items(items: list[BenchItem]) -> list[str]:
    # Intent: check that all items have valid grader types and patterns before running
    errors = []
    for item in items:
        if item.grader not in ("exact", "contains", "regex", "numeric_tolerance"):
            errors.append(f"{item.id}: invalid grader type '{item.grader}'")
        if item.grader == "regex":
            try:
                re.compile(item.grader_pattern)
            except re.error as e:
                errors.append(f"{item.id}: invalid regex pattern: {e}")
        if item.grader == "numeric_tolerance":
            parts = item.grader_pattern.split("±")
            if len(parts) != 2:
                errors.append(f"{item.id}: numeric pattern must be 'value±tolerance'")
            else:
                try:
                    float(parts[0]); float(parts[1])
                except ValueError:
                    errors.append(f"{item.id}: numeric pattern has non-numeric values")
        # Positive control: verify ground truth passes the grader
        if not grade(item, item.ground_truth):
            errors.append(f"{item.id}: ground truth FAILS its own grader (critical)")
    return errors


# ── Results schema ───────────────────────────────────────────────────────────

@dataclass
class RunResult:
    # Intent: record one model's response to one item under one condition
    item_id: str
    model: str
    condition: str          # NO-CORPUS or CORPUS
    sample: int             # 0, 1, 2
    response: str
    correct: bool
    grader_type: str
    timestamp: str


# ── Analysis ─────────────────────────────────────────────────────────────────

def phi_coefficient(errors_a: list[bool], errors_b: list[bool]) -> float:
    # Intent: compute φ (Pearson correlation for binary vectors) between two agents' error patterns
    n = len(errors_a)
    if n == 0:
        return 0.0
    a = sum(1 for x in errors_a if x)
    b = sum(1 for x in errors_b if x)
    ab = sum(1 for x, y in zip(errors_a, errors_b) if x and y)
    # φ = (n*ab - a*b) / sqrt(a*(n-a)*b*(n-b))
    denom = math.sqrt(a * (n - a) * b * (n - b)) if a * (n - a) * b * (n - b) > 0 else 0
    if denom == 0:
        return 0.0
    return (n * ab - a * b) / denom


def coincidence_ratio(errors_a: list[bool], errors_b: list[bool]) -> float:
    # Intent: compute P(both wrong) / (P(A wrong) * P(B wrong)) — >1 means correlated errors
    n = len(errors_a)
    if n == 0:
        return 0.0
    p_a = sum(1 for x in errors_a if x) / n
    p_b = sum(1 for x in errors_b if x) / n
    p_ab = sum(1 for x, y in zip(errors_a, errors_b) if x and y) / n
    if p_a * p_b == 0:
        return 0.0
    return p_ab / (p_a * p_b)


def n_eff(n_agents: int, rho: float) -> float:
    # Intent: compute effective ensemble size from Ringelmann formula N_eff = N / (1 + (N-1)*ρ)
    if rho < 0:
        rho = 0.0
    denom = 1 + (n_agents - 1) * rho
    return n_agents / denom if denom > 0 else n_agents


def self_agreement(results: list[RunResult], model: str, condition: str,
                   items: list[BenchItem]) -> dict:
    # Intent: measure how consistently a model answers the same question across 3 samples
    item_ids = [i.id for i in items]
    by_item = {iid: [] for iid in item_ids}
    for r in results:
        if r.model == model and r.condition == condition and r.item_id in by_item:
            by_item[r.item_id].append(r.correct)
    consistent = 0
    total = 0
    persistent_misses = []
    for iid, samples in by_item.items():
        if len(samples) >= 2:
            total += 1
            if all(s == samples[0] for s in samples):
                consistent += 1
            if all(not s for s in samples):
                persistent_misses.append(iid)
    return {
        "model": model,
        "condition": condition,
        "self_agreement": consistent / total if total > 0 else 0.0,
        "total_items": total,
        "persistent_misses": persistent_misses,
    }


def analyze_results(results: list[RunResult], items: list[BenchItem],
                    models: list[str]) -> dict:
    # Intent: compute all correlation metrics across model pairs and conditions
    item_ids = [i.id for i in items]
    conditions = ["NO-CORPUS", "CORPUS"]
    analysis = {"conditions": {}, "self_agreement": [], "n_eff": {}}

    for cond in conditions:
        # Build majority-vote error vectors per model (wrong if majority of 3 samples wrong)
        error_vectors = {}
        for model in models:
            errors = []
            for iid in item_ids:
                samples = [r.correct for r in results
                           if r.model == model and r.condition == cond and r.item_id == iid]
                if samples:
                    majority_correct = sum(samples) > len(samples) / 2
                    errors.append(not majority_correct)
                else:
                    errors.append(True)  # missing = wrong
            error_vectors[model] = errors

        # Pairwise φ and coincidence
        pairs = {}
        for i, m1 in enumerate(models):
            for m2 in models[i+1:]:
                key = f"{m1}_vs_{m2}"
                pairs[key] = {
                    "phi": round(phi_coefficient(error_vectors[m1], error_vectors[m2]), 4),
                    "coincidence": round(coincidence_ratio(error_vectors[m1], error_vectors[m2]), 4),
                }

        # Average ρ for N_eff
        phis = [p["phi"] for p in pairs.values()]
        avg_rho = sum(phis) / len(phis) if phis else 0.0

        analysis["conditions"][cond] = {
            "pairs": pairs,
            "avg_rho": round(avg_rho, 4),
            "n_eff": round(n_eff(len(models), avg_rho), 2),
            "per_model_error_rate": {
                m: round(sum(error_vectors[m]) / len(error_vectors[m]), 4)
                for m in models
            },
        }

    # Self-agreement per model per condition
    for model in models:
        for cond in conditions:
            analysis["self_agreement"].append(self_agreement(results, model, cond, items))

    # The key comparison: does CORPUS ρ exceed NO-CORPUS ρ?
    rho_nc = analysis["conditions"].get("NO-CORPUS", {}).get("avg_rho", 0)
    rho_c = analysis["conditions"].get("CORPUS", {}).get("avg_rho", 0)
    analysis["rho_comparison"] = {
        "no_corpus_rho": rho_nc,
        "corpus_rho": rho_c,
        "delta": round(rho_c - rho_nc, 4),
        "interpretation": _interpret_delta(rho_nc, rho_c),
    }

    return analysis


def _interpret_delta(rho_nc: float, rho_c: float) -> str:
    # Intent: produce a plain-language interpretation of the ρ difference
    delta = rho_c - rho_nc
    if abs(delta) < 0.05:
        return "Not separable at this n — difference is within noise."
    elif delta > 0:
        return ("CORPUS ρ exceeds NO-CORPUS ρ: the shared documents are a correlation "
                "channel. Scope or isolation controls are the lever.")
    else:
        return ("NO-CORPUS ρ exceeds CORPUS ρ: the correlation is in the weights, "
                "not the documents. A non-Claude model is the lever.")


def format_analysis(analysis: dict) -> str:
    # Intent: render the analysis as a readable markdown report
    lines = ["# Replay Bench Results", ""]

    for cond in ["NO-CORPUS", "CORPUS"]:
        data = analysis["conditions"].get(cond, {})
        lines.append(f"## {cond}")
        lines.append(f"Average ρ: {data.get('avg_rho', 'N/A')}")
        lines.append(f"N_eff: {data.get('n_eff', 'N/A')}")
        lines.append("")
        lines.append("### Error rates")
        for model, rate in data.get("per_model_error_rate", {}).items():
            lines.append(f"- {model}: {rate:.1%}")
        lines.append("")
        lines.append("### Pairwise correlation")
        for pair, metrics in data.get("pairs", {}).items():
            lines.append(f"- {pair}: φ={metrics['phi']}, coincidence={metrics['coincidence']}")
        lines.append("")

    lines.append("## Key comparison")
    comp = analysis.get("rho_comparison", {})
    lines.append(f"NO-CORPUS ρ: {comp.get('no_corpus_rho', 'N/A')}")
    lines.append(f"CORPUS ρ: {comp.get('corpus_rho', 'N/A')}")
    lines.append(f"Δρ: {comp.get('delta', 'N/A')}")
    lines.append(f"**{comp.get('interpretation', 'N/A')}**")
    lines.append("")

    lines.append("## Self-agreement")
    for sa in analysis.get("self_agreement", []):
        lines.append(f"- {sa['model']} ({sa['condition']}): {sa['self_agreement']:.1%} "
                     f"({sa['total_items']} items, {len(sa['persistent_misses'])} persistent misses)")
    lines.append("")

    return "\n".join(lines)


# ── CLI ──────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Replay bench for inter-agent correlation")
    parser.add_argument("input", help="Items JSON file (for --run/validate) or results JSON (for --analyze)")
    parser.add_argument("--run", action="store_true", help="Run the bench (needs ANTHROPIC_API_KEY)")
    parser.add_argument("--analyze", action="store_true", help="Analyze completed results")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    parser.add_argument("--output", "-o", help="Write report to file")
    args = parser.parse_args()

    if args.analyze:
        data = json.loads(Path(args.input).read_text(encoding="utf-8"))
        items = [BenchItem(**i) for i in data["items"]]
        results = [RunResult(**r) for r in data["results"]]
        models = data.get("models", [])
        analysis = analyze_results(results, items, models)
        output = json.dumps(analysis, indent=2) if args.json else format_analysis(analysis)
    elif args.run:
        print("Run mode requires API integration — not yet implemented.")
        print("The harness infrastructure (items, graders, analysis) is ready.")
        print("To run: set ANTHROPIC_API_KEY and implement the _call_model() function.")
        exit(1)
    else:
        # Validate mode: check items and graders
        items = load_items(Path(args.input))
        errors = validate_items(items)
        if errors:
            print(f"VALIDATION FAILED — {len(errors)} error(s):")
            for e in errors:
                print(f"  {e}")
            exit(1)
        else:
            print(f"All {len(items)} items validated successfully.")
            by_cat = {}
            for i in items:
                by_cat[i.category] = by_cat.get(i.category, 0) + 1
            for cat, count in sorted(by_cat.items()):
                print(f"  {cat}: {count}")
            by_dom = {}
            for i in items:
                by_dom[i.domain] = by_dom.get(i.domain, 0) + 1
            for dom, count in sorted(by_dom.items()):
                print(f"  {dom}: {count}")
        output = json.dumps([asdict(i) for i in items], indent=2) if args.json else None

    if output and args.output:
        Path(args.output).write_text(output, encoding="utf-8")
        print(f"Written to {args.output}")
    elif output and not args.output:
        print(output)
