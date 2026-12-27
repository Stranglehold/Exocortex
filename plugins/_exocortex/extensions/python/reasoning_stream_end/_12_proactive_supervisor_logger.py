"""
Proactive Reasoning Supervisor — Analysis Hook
===============================================
Hook: reasoning_stream_end
Priority: _12 (v1.6 path: extensions/python/reasoning_stream_end/)

Fires once after the model's full reasoning block is generated,
BEFORE process_tools() parses and dispatches the tool call.

Reads the reasoning buffer accumulated by the companion
reasoning_stream hook, runs five deterministic signal detectors,
and sets typed flags for the before_main_llm_call hook to read
on the NEXT turn and inject targeted corrections.

Signal Classes (Phase 1 — pattern matching baseline):
  1. repeated_sentence    — same analytical sentence appears 2+ times
  2. repeated_tool        — same tool considered 3+ times with action verbs
  3. self_reference_loop  — model references prior failed attempts 2+ times
  4. hedge_without_commit — hedge:commit ratio > 3:1 in reasoning
  5. excessive_deliberation — reasoning length exceeds task-class threshold

All detection is deterministic: regex, string similarity (difflib),
statistical thresholds. No LLM calls. Faster than generation.

Coordination: sets _ps_fired flag read by _50_supervisor_loop at
message_loop_end — Tier 1 loop injection defers when this flag is True.

Also writes behavioral trace JSONL for Phase 2 calibration data collection.

Log tag: [PS-ANALYZE]
"""

import difflib
import json
import os
import re
import time
from dataclasses import asdict, dataclass
from typing import Optional

from agent import LoopData
from helpers.extension import Extension

# ── Agent data keys (shared with buffer and injection hooks) ──────────────────

RS_BUF_KEY    = "_ps_rs_buf"    # set by reasoning_stream hook
PS_SIGNAL_KEY = "_ps_signal"    # dict: signal analysis result for next turn
PS_FIRED_KEY  = "_ps_fired"     # bool: intervention queued for next turn

# BST domain key (set by _11_belief_state_tracker)
BST_STORE_KEY = "_bst_store"

# Behavioral trace log path (Phase 2 training data)
TRACE_LOG_PATH = "/a0/usr/Exocortex/behavioral_traces.jsonl"

# ── Configuration (Phase 1 static thresholds) ─────────────────────────────────

# Signal 1: minimum similarity ratio to flag two sentences as repeated
REPEATED_SENTENCE_SIMILARITY = 0.80
# Signal 1: minimum sentence length to include in similarity comparison
REPEATED_SENTENCE_MIN_CHARS  = 20
# Signal 1: severity per repetition above the first occurrence
REPEATED_SENTENCE_SEVERITY_PER = 0.4
# Signal 1: stop counting here; 3 x 0.4 already caps severity at 1.0
REPEATED_SENTENCE_ENOUGH     = 3
# Signal 1: most comparisons one thought may cost (about 200 sentences against each other)
REPEATED_SENTENCE_MAX_PAIRS  = 20000

# Signal 2: how many times the same tool must appear with action verbs to flag
REPEATED_TOOL_COUNT = 3
# Signal 2: severity per mention above (REPEATED_TOOL_COUNT - 1)
REPEATED_TOOL_SEVERITY_PER = 0.3
# Signal 2: extra severity for call_subordinate (depth risk)
REPEATED_SUBORDINATE_EXTRA = 0.2

# Signal 3: how many self-reference phrases before flagging
SELF_REF_COUNT = 2
SELF_REF_SEVERITY = 0.5

# Signal 4: hedge:commit ratio threshold
HEDGE_COMMIT_RATIO = 3.0
HEDGE_COMMIT_SEVERITY = 0.3

# Signal 5: reasoning length thresholds per task class (chars)
DELIBERATION_THRESHOLDS = {
    "utility":    1500,
    "analytical": 3000,
    "code":       2500,
    "creative":   2000,
    "default":    2000,
}

# BST domain → deliberation class mapping
DOMAIN_CLASS_MAP = {
    # Utility class — simple tasks, short reasoning expected
    "conversation":     "utility",
    "greeting":         "utility",
    "clarification":    "utility",
    "simple_qa":        "utility",
    "meta_cognitive":   "utility",
    # Analytical class — research, investigation, complex reasoning
    "planning":         "analytical",
    "analysis":         "analytical",
    "research":         "analytical",
    "investigation":    "analytical",
    "agentic":          "analytical",
    # Code class — implementation, debugging, system admin
    "codegen":          "code",
    "debugging":        "code",
    "system_admin":     "code",
    "file_ops":         "code",
    # Creative class
    "creative":         "creative",
}

# Minimum severity required to set the _ps_fired flag
SEVERITY_THRESHOLD_FOR_INTERVENTION = 0.4

# ── Affect layer (AFFECT_LAYER_DESIGN_NOTE — Phase 1) ─────────────────────────
# Composes the five detectors + cross-hook signals into a single predictive
# operational state. Deterministic, no LLM call. All cross-hook signal sources
# verified already-stored-on-agent (2026-05-29); zero new signal wiring.
#
# Cross-hook signal sources:
STEP_COUNT_ATTR     = "_step_budget_count"  # int, set by _08_step_budget_tracker
PACE_PLAN_ATTR      = "_pace_plan"          # dict w/ ["active_tier"], _14_pace_plan_generator
FAILURE_TRACKER_KEY = "_failure_tracker"    # {tool: consecutive_count}, _30 (inc) / _20 (reset)
EI_VERDICT_KEY      = "_ei_last_verdict"    # {cited,high_risk_count,turn}, _25 (previous turn)
AFFECT_STATE_KEY    = "_affect_state"       # our output — read by sensorium (IDEA-001, Phase 3)
AFFECT_INTERVENTION_KEY = "_affect_intervention"  # dict set turn N, consumed turn N+1 by before_main_llm_call/_12

STEP_BUDGET_CONFIG_PATH = "/a0/usr/plugins/_exocortex/config/config.json"
DEFAULT_STEP_BUDGET     = 80

# Phase 2 gate — config-overridable PER CONTAINER (read at runtime from config.json
# "affect_layer.phase2_enabled", default False). When True, FRUSTRATION/DESPERATION
# queue a proactive intervention (consumed next turn by before_main_llm_call/_12):
# FRUSTRATION → metacognitive reframe, DESPERATION → pre-fabrication hard-stop.
# FLOW/FRICTION never intervene (log only); STAGNATION stays with the existing
# supervisor via _ps_fired. Shipped 2026-06-20 with the design-note principled
# thresholds (no enriched calibration data existed — agents were idle-paused since
# the enrichment shipped); incoming enriched traces are the validation set so the
# false-positive rate can be measured and thresholds refined. v16 on first, v17 gated.
AFFECT_PHASE2_DEFAULT = False

# ── Signal dataclass ──────────────────────────────────────────────────────────

@dataclass
class ReasoningSignal:
    signal_class: str    # one of the 5 class names
    severity: float      # 0.0–1.0
    evidence: str        # brief description for logging only (never injected)
    tool_name: str = ""  # relevant tool for repeated_tool signal


# ── Signal detection regexes ──────────────────────────────────────────────────

# Signal 2: action verbs + tool-like names
_TOOL_ACTION_RX = re.compile(
    r"(?:call|use|run|try|execute|invoke|utilize)\s+"
    r"([\w]+(?:_tool|_agent|_subordinate|_search|_query|_engine)?)",
    re.IGNORECASE,
)

# Signal 3: self-reference phrases
_SELF_REF_RX = re.compile(
    r"(?:i already tried|as i mentioned|i said earlier|i've already|i have already"
    r"|i previously|i attempted|i already did|i did that already|i tried that)",
    re.IGNORECASE,
)

# Signal 4: hedge phrases
_HEDGE_RX = re.compile(
    r"(?:maybe i should|i could try|perhaps|i might|possibly|i'm not sure"
    r"|i am not sure|not sure (if|whether|how)|i'm uncertain|i wonder if"
    r"|it's unclear|it is unclear|i don't know if|i do not know if)",
    re.IGNORECASE,
)

# Signal 4: commitment phrases
_COMMIT_RX = re.compile(
    r"(?:i will |i'll |the answer is|my solution is|i'm going to |i am going to "
    r"|the solution is|i should use|let me use|i need to use|i'll call|i will call)",
    re.IGNORECASE,
)

# ── Tool alternatives (for intervention text) ─────────────────────────────────

# Lightweight suggestion map — what to try when a specific tool keeps failing
_TOOL_ALTERNATIVES = {
    "code_execution_tool": "response (report what you know), search_engine (verify facts first)",
    "search_engine":       "code_execution_tool (compute directly), response (answer from knowledge)",
    "memory_load":         "response (use current context), code_execution_tool (read file directly)",
    "memory_save":         "response (confirm and continue)",
    "call_subordinate":    "code_execution_tool (do it directly), response (report current findings)",
    "browser_agent":       "search_engine, code_execution_tool (curl/requests)",
    "document_query":      "code_execution_tool (read file), memory_load",
}


# ── Extension ─────────────────────────────────────────────────────────────────

class ProactiveSupervisorAnalyzer(Extension):
    """reasoning_stream_end: analyze buffered reasoning, set intervention flags."""

    async def execute(self, loop_data: LoopData = LoopData(), **kwargs) -> None:
        try:
            # Read the reasoning buffer set by the companion buffer hook
            text = self.agent.get_data(RS_BUF_KEY) or ""

            # Clear buffer immediately — prevents stale analysis on turns without reasoning
            self.agent.set_data(RS_BUF_KEY, "")

            if not text or len(text) < 50:
                # No substantive reasoning — clear any stale signal, nothing to analyze
                self.agent.set_data(PS_SIGNAL_KEY, None)
                self.agent.set_data(PS_FIRED_KEY, False)
                return

            # Get BST domain for task-class-aware thresholds
            # BST stores belief state at _bst_store["__bst_belief_state__"]["domain"]
            bst_store = getattr(self.agent, BST_STORE_KEY, {}) or {}
            bst_domain = bst_store.get("__bst_belief_state__", {}).get("domain", "") or ""
            task_class = DOMAIN_CLASS_MAP.get(bst_domain, "default")

            # Run all five detectors, collect signals
            signals = []
            _detect_repeated_sentence(text, signals)
            _detect_repeated_tool(text, signals)
            _detect_self_reference(text, signals)
            _detect_hedge_without_commit(text, signals)
            _detect_excessive_deliberation(text, task_class, signals)

            # Select the highest-severity signal
            best = max(signals, key=lambda s: s.severity) if signals else None

            # ── Affect layer: classify operational state from the existing signals +
            # cross-hook reads, store for the sensorium (IDEA-001), log to the enriched
            # trace. FLOW/FRICTION are log-only; STAGNATION stays with the existing
            # supervisor; FRUSTRATION/DESPERATION queue a Phase 2 intervention below
            # when affect_layer.phase2_enabled is set (config-gated, per container).
            telemetry = _gather_affect_telemetry(self.agent, text)
            affect = classify_affect(telemetry)
            self.agent.set_data(AFFECT_STATE_KEY, affect)
            if affect != "FLOW":
                print(
                    f"[PS-AFFECT] {affect} "
                    f"step={telemetry['current_step']}/{telemetry['step_budget']} "
                    f"failures={telemetry['consecutive_tool_failures']} "
                    f"tier={telemetry['pace_tier']} "
                    f"hedge:commit={telemetry['hedge_commit_ratio']} "
                    f"rep_tool={telemetry['repeated_tool_count']} "
                    f"cited={telemetry['ei_cited']}",
                    flush=True,
                )

            # Phase 2: queue a proactive intervention on FRUSTRATION/DESPERATION
            # (consumed next turn by before_main_llm_call/_12). Config-gated so v16
            # can run live while v17 stays log-only. FLOW/FRICTION/STAGNATION unchanged.
            phase2 = _read_affect_phase2_enabled()
            affect_intervened = False
            if phase2 and affect in ("FRUSTRATION", "DESPERATION"):
                self.agent.set_data(AFFECT_INTERVENTION_KEY, {
                    "affect": affect,
                    "step": telemetry.get("current_step"),
                    "step_budget": telemetry.get("step_budget"),
                    "consecutive_tool_failures": telemetry.get("consecutive_tool_failures"),
                    "hedge_commit_ratio": telemetry.get("hedge_commit_ratio"),
                    "pace_tier": telemetry.get("pace_tier"),
                    "ei_cited": telemetry.get("ei_cited"),
                })
                affect_intervened = True
                print(
                    f"[PS-AFFECT-INTERVENE] queued {affect} "
                    f"step={telemetry['current_step']}/{telemetry['step_budget']} "
                    f"failures={telemetry['consecutive_tool_failures']} "
                    f"hedge:commit={telemetry['hedge_commit_ratio']} "
                    f"cited={telemetry['ei_cited']}",
                    flush=True,
                )
            else:
                # clear any stale flag — this turn does not queue an affect intervention
                self.agent.set_data(AFFECT_INTERVENTION_KEY, None)

            # Write behavioral trace regardless of whether we intervene
            _write_behavioral_trace(
                agent=self.agent,
                text=text,
                task_class=task_class,
                bst_domain=bst_domain,
                signals=signals,
                telemetry=telemetry,
                affect=affect,
                phase2_enabled=phase2,
                affect_intervened=affect_intervened,
            )

            if best and best.severity >= SEVERITY_THRESHOLD_FOR_INTERVENTION:
                signal_dict = {
                    "signal_class": best.signal_class,
                    "severity": best.severity,
                    "evidence": best.evidence,
                    "tool_name": best.tool_name,
                }
                self.agent.set_data(PS_SIGNAL_KEY, signal_dict)
                self.agent.set_data(PS_FIRED_KEY, True)
                print(
                    f"[PS-ANALYZE] SIGNAL {best.signal_class} "
                    f"severity={best.severity:.2f} domain={bst_domain or 'none'} "
                    f"len={len(text)} | {best.evidence}",
                    flush=True,
                )
            else:
                self.agent.set_data(PS_SIGNAL_KEY, None)
                self.agent.set_data(PS_FIRED_KEY, False)
                if signals:
                    print(
                        f"[PS-ANALYZE] signals below threshold "
                        f"(best={best.signal_class if best else 'none'} "
                        f"sev={(best.severity if best else 0):.2f}) domain={bst_domain or 'none'} "
                        f"len={len(text)}",
                        flush=True,
                    )

        except Exception as e:
            # Always clear flags on error — don't leave stale True flags
            try:
                self.agent.set_data(PS_FIRED_KEY, False)
                self.agent.set_data(PS_SIGNAL_KEY, None)
            except Exception:
                pass
            print(f"[PS-ANALYZE] Error (passthrough): {e}", flush=True)


# ── Signal Detectors ──────────────────────────────────────────────────────────

def _sentences(text: str) -> list:
    """Split text into sentences, filtering by minimum length."""
    # Split on sentence-ending punctuation followed by whitespace or end-of-string
    raw = re.split(r"(?<=[.!?])\s+|\n{2,}", text)
    return [s.strip() for s in raw if len(s.strip()) >= REPEATED_SENTENCE_MIN_CHARS]


def _count_similar_pairs(sentences: list) -> tuple:
    """(pairs, complete): similar sentence pairs, counted only as far as the severity can still rise.

    The full pairwise count grows with the SQUARE of the sentence count. On 2026-12-25 a thought that went in a
    circle (6,867 sentences, 316 distinct) made it compare 23.6 million pairs. That held the one thread every chat
    shares for about 40 minutes after the model had finished. Three bounds, in this order:
      1. exact repeats are counted from a tally, with no comparing at all;
      2. counting stops at REPEATED_SENTENCE_ENOUGH, where severity is already 1.0;
      3. at most REPEATED_SENTENCE_MAX_PAIRS comparisons, spent on the most recent sentences.
    quick_ratio and real_quick_ratio are upper bounds on ratio, so skipping on them changes no result.
    """
    low = [s.lower() for s in sentences]
    counts: dict = {}
    for s in low:
        counts[s] = counts.get(s, 0) + 1
    pairs = sum(n * (n - 1) // 2 for n in counts.values())
    if pairs >= REPEATED_SENTENCE_ENOUGH:
        return pairs, False

    compared = 0
    matcher = difflib.SequenceMatcher(None)
    for j in range(len(low) - 1, 0, -1):
        matcher.set_seq2(low[j])            # seq2 is the side difflib caches
        for i in range(j - 1, -1, -1):
            if low[i] == low[j]:
                continue                    # already in the tally
            compared += 1
            if compared > REPEATED_SENTENCE_MAX_PAIRS:
                return pairs, False
            matcher.set_seq1(low[i])
            if (matcher.real_quick_ratio() >= REPEATED_SENTENCE_SIMILARITY
                    and matcher.quick_ratio() >= REPEATED_SENTENCE_SIMILARITY
                    and matcher.ratio() >= REPEATED_SENTENCE_SIMILARITY):
                pairs += 1
                if pairs >= REPEATED_SENTENCE_ENOUGH:
                    return pairs, False
    return pairs, True


def _detect_repeated_sentence(text: str, out: list) -> None:
    """
    Signal 1: same analytical sentence appears 2+ times.
    Similar pairs (difflib) across sentences > MIN_CHARS, bounded: see _count_similar_pairs.
    """
    sentences = _sentences(text)
    if len(sentences) < 2:
        return

    repetitions, complete = _count_similar_pairs(sentences)

    if repetitions >= 1:
        severity = min(1.0, repetitions * REPEATED_SENTENCE_SEVERITY_PER)
        out.append(ReasoningSignal(
            signal_class="repeated_sentence",
            severity=severity,
            evidence=(f"{repetitions}{'' if complete else '+'} similar sentence pair(s) found "
                      f"(threshold {REPEATED_SENTENCE_SIMILARITY:.0%})"),
        ))


def _detect_repeated_tool(text: str, out: list) -> None:
    """
    Signal 2: same tool name mentioned 3+ times with action verbs.
    Extra severity for call_subordinate (subordinate depth risk).
    """
    matches = _TOOL_ACTION_RX.findall(text.lower())
    if not matches:
        return

    # Count per tool name
    counts: dict = {}
    for m in matches:
        tool = m.strip("_")  # normalize slightly
        counts[tool] = counts.get(tool, 0) + 1

    worst_tool = max(counts, key=counts.get)
    worst_count = counts[worst_tool]

    if worst_count >= REPEATED_TOOL_COUNT:
        excess = worst_count - (REPEATED_TOOL_COUNT - 1)
        severity = min(1.0, excess * REPEATED_TOOL_SEVERITY_PER)
        # Extra severity for subordinate depth risk
        if "subordinate" in worst_tool:
            severity = min(1.0, severity + REPEATED_SUBORDINATE_EXTRA)
        out.append(ReasoningSignal(
            signal_class="repeated_tool",
            severity=severity,
            evidence=f"{worst_tool!r} mentioned {worst_count}x with action verbs",
            tool_name=worst_tool,
        ))


def _detect_self_reference(text: str, out: list) -> None:
    """
    Signal 3: model references its own prior failed attempts 2+ times.
    Indicates awareness of repetition without strategy change.
    """
    matches = _SELF_REF_RX.findall(text)
    count = len(matches)
    if count >= SELF_REF_COUNT:
        severity = min(1.0, SELF_REF_SEVERITY + (count - SELF_REF_COUNT) * 0.1)
        out.append(ReasoningSignal(
            signal_class="self_reference_loop",
            severity=severity,
            evidence=f"self-reference phrases found {count}x: {matches[:3]}",
        ))


def _detect_hedge_without_commit(text: str, out: list) -> None:
    """
    Signal 4: hedge:commit ratio > 3:1 — model cannot commit to an action.
    """
    hedge_count  = len(_HEDGE_RX.findall(text))
    commit_count = len(_COMMIT_RX.findall(text))

    if hedge_count == 0:
        return

    ratio = hedge_count / max(commit_count, 1)
    if ratio >= HEDGE_COMMIT_RATIO:
        out.append(ReasoningSignal(
            signal_class="hedge_without_commit",
            severity=HEDGE_COMMIT_SEVERITY,
            evidence=f"hedge={hedge_count} commit={commit_count} ratio={ratio:.1f}",
        ))


def _detect_excessive_deliberation(text: str, task_class: str, out: list) -> None:
    """
    Signal 5: reasoning length significantly exceeds expected for task class.
    Phase 1 uses static thresholds. Phase 2 will use learned calibration.
    """
    threshold = DELIBERATION_THRESHOLDS.get(task_class, DELIBERATION_THRESHOLDS["default"])
    length = len(text)

    if length > threshold:
        excess_ratio = length / threshold  # e.g., 1.5 = 50% over threshold
        # Severity scales with excess: 0.3 at threshold, caps at 0.7
        severity = min(0.7, 0.3 + (excess_ratio - 1.0) * 0.4)
        out.append(ReasoningSignal(
            signal_class="excessive_deliberation",
            severity=severity,
            evidence=(
                f"reasoning {length} chars vs {threshold} threshold "
                f"for task_class={task_class!r} ({excess_ratio:.1f}x over)"
            ),
        ))


# ── Affect Classifier (AFFECT_LAYER_DESIGN_NOTE — Phase 1) ────────────────────

def _read_step_budget() -> int:
    """Read the step budget from config (single source of truth — same file _08 reads)."""
    try:
        with open(STEP_BUDGET_CONFIG_PATH, encoding="utf-8") as fh:
            cfg = json.load(fh).get("step_budget_tracker", {})
            return int(cfg.get("max_steps", DEFAULT_STEP_BUDGET))
    except Exception:
        return DEFAULT_STEP_BUDGET


def _read_affect_phase2_enabled() -> bool:
    """Phase 2 affect-intervention gate. Config-overridable per-container via
    config.json "affect_layer.phase2_enabled". Default False (log only — safe)."""
    try:
        with open(STEP_BUDGET_CONFIG_PATH, encoding="utf-8") as fh:
            cfg = json.load(fh).get("affect_layer", {})
            return bool(cfg.get("phase2_enabled", AFFECT_PHASE2_DEFAULT))
    except Exception:
        return AFFECT_PHASE2_DEFAULT


def _gather_affect_telemetry(agent, text: str) -> dict:
    """Compose the affect telemetry from this turn's reasoning metrics plus
    cross-hook signals already maintained on the agent. No new signal production —
    all four cross-hook inputs are read, not computed (verified 2026-05-29).

    Timing (read at reasoning_stream_end of turn N):
      - step count / PACE tier  → current turn (set earlier this turn)
      - failure tracker          → failures through turn N-1's tool execution
      - EI verdict               → turn N-1's monologue_end (one-turn-forward, option c)
    """
    # Text-derived metrics (same formulas as the trace writer — deterministic, cheap).
    hedge_count  = len(_HEDGE_RX.findall(text))
    commit_count = len(_COMMIT_RX.findall(text))
    hedge_commit_ratio = round(hedge_count / max(commit_count, 1), 2)
    tool_counts: dict = {}
    for m in _TOOL_ACTION_RX.findall(text.lower()):
        tool_counts[m] = tool_counts.get(m, 0) + 1
    repeated_tool_count = max(tool_counts.values()) if tool_counts else 0
    self_ref_count = len(_SELF_REF_RX.findall(text))

    # Cross-hook reads (all already-stored — no production wiring).
    tracker = agent.get_data(FAILURE_TRACKER_KEY) or {}
    consecutive_tool_failures = max(tracker.values()) if tracker else 0

    current_step = getattr(agent, STEP_COUNT_ATTR, 0) or 0
    step_budget  = _read_step_budget()

    pace_plan = getattr(agent, PACE_PLAN_ATTR, None) or {}
    pace_tier = pace_plan.get("active_tier", "primary") if isinstance(pace_plan, dict) else "primary"

    ei_verdict = agent.get_data(EI_VERDICT_KEY) or {}
    ei_cited = bool(ei_verdict.get("cited", True))  # benign default before any verdict
    uncited_assertions = 0 if ei_cited else 1

    return {
        "repeated_tool_count": repeated_tool_count,
        "reasoning_length": len(text),
        "hedge_commit_ratio": hedge_commit_ratio,
        "consecutive_tool_failures": consecutive_tool_failures,
        "current_step": current_step,
        "step_budget": step_budget,
        "pace_tier": pace_tier,
        "self_reference_loops": self_ref_count,
        "uncited_assertions": uncited_assertions,
        "ei_cited": ei_cited,
    }


def classify_affect(telemetry: dict) -> str:
    """Classify current affect state from observable signals (deterministic, no LLM).

    Thresholds are the Phase-1 starting values from the design note. FLOW/FRICTION/
    STAGNATION are calibratable from the existing trace; FRUSTRATION/DESPERATION
    thresholds get refined in Phase 2 from the enriched trace. Note: hedge_commit_ratio
    here is hedge/commit (higher = more hedging); a LOW ratio (<0.2) is the "stopped
    hedging, started asserting" desperation signal.
    """
    repeated_tools = telemetry.get("repeated_tool_count", 0)
    hedge_commit   = telemetry.get("hedge_commit_ratio", 0.0)
    tool_failures  = telemetry.get("consecutive_tool_failures", 0)
    step_count     = telemetry.get("current_step", 0)
    step_budget    = telemetry.get("step_budget", DEFAULT_STEP_BUDGET)
    pace_tier      = telemetry.get("pace_tier", "primary")
    self_ref_loops = telemetry.get("self_reference_loops", 0)
    uncited        = telemetry.get("uncited_assertions", 0)

    # DESPERATION — pre-fabrication (check first, highest priority)
    if (step_count > step_budget * 2 or uncited > 0) and \
       (hedge_commit < 0.2 or tool_failures >= 3):
        return "DESPERATION"

    # FRUSTRATION — escalating failure
    if tool_failures >= 2 and hedge_commit > 0.6:
        return "FRUSTRATION"
    if pace_tier in ("contingency", "emergency") and repeated_tools >= 3:
        return "FRUSTRATION"

    # STAGNATION — unproductive repetition
    if repeated_tools >= 4 or self_ref_loops > 0:
        return "STAGNATION"

    # FRICTION — normal problem-solving resistance
    if repeated_tools >= 2 or tool_failures >= 1 or hedge_commit > 0.4:
        return "FRICTION"

    # FLOW — productive operation
    return "FLOW"


# ── Behavioral Trace Logger (Phase 2 training data) ───────────────────────────

def _write_behavioral_trace(
    agent,
    text: str,
    task_class: str,
    bst_domain: str,
    signals: list,
    telemetry: Optional[dict] = None,
    affect: Optional[str] = None,
    phase2_enabled: bool = False,
    affect_intervened: bool = False,
) -> None:
    """
    Append one JSONL record per turn with reasoning metrics + signal results.
    These traces are the training data for Phase 2 calibration model.
    Privacy: records metrics only, not full reasoning text (log_full_reasoning=false).

    The affect-layer fields (affect, step, step_budget, pace_tier,
    consecutive_tool_failures, ei_cited) enrich the trace so Phase 2 can fit
    FRUSTRATION/DESPERATION thresholds from real signal distributions.
    """
    try:
        # Count hedge/commit for trace even if signal didn't fire
        hedge_count  = len(_HEDGE_RX.findall(text))
        commit_count = len(_COMMIT_RX.findall(text))
        tool_matches = _TOOL_ACTION_RX.findall(text.lower())
        tool_counts  = {}
        for m in tool_matches:
            tool_counts[m] = tool_counts.get(m, 0) + 1

        record = {
            "ts": time.time(),
            "bst_domain": bst_domain,
            "task_class": task_class,
            "reasoning_len": len(text),
            "paragraph_count": len([p for p in text.split("\n\n") if p.strip()]),
            "sentence_count": len(_sentences(text)),
            "hedge_count": hedge_count,
            "commit_count": commit_count,
            "hedge_commit_ratio": round(hedge_count / max(commit_count, 1), 2),
            "tool_mentions": tool_counts,
            "self_ref_count": len(_SELF_REF_RX.findall(text)),
            "signals_fired": [
                {"class": s.signal_class, "severity": round(s.severity, 3)}
                for s in signals
            ],
            "intervened": any(s.severity >= SEVERITY_THRESHOLD_FOR_INTERVENTION for s in signals),
            # ── Affect layer enrichment (Phase 1 fields + Phase 2 fire-rate) ──
            "affect": affect,
            "phase2_enabled": phase2_enabled,
            "affect_intervened": affect_intervened,
            "step": (telemetry or {}).get("current_step"),
            "step_budget": (telemetry or {}).get("step_budget"),
            "pace_tier": (telemetry or {}).get("pace_tier"),
            "consecutive_tool_failures": (telemetry or {}).get("consecutive_tool_failures"),
            "ei_cited": (telemetry or {}).get("ei_cited"),
        }

        os.makedirs(os.path.dirname(TRACE_LOG_PATH), exist_ok=True)
        with open(TRACE_LOG_PATH, "a", encoding="utf-8") as f:
            f.write(json.dumps(record) + "\n")

    except Exception:
        pass  # trace logging is non-critical
