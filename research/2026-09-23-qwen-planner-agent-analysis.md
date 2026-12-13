# Qwen-Planner-Agent: Architecture Analysis and Exocortex Comparison

<!--
prior_art:
  - type: wiki_search
    query: "agent harness scaffolding model-harness co-evolution planner agent memory lifecycle"
    results_count: 53
    top_hit: "journal_entry_20260903_session053.md — HarnessDev paper analysis, model-harness co-adaptation mapped to Exocortex"
  - type: wiki_search
    query: "Qwen planner agent mobile planning reinforcement learning CARE competence-aware reward"
    results_count: 113
    top_hit: "agentic-self-learning.md — Agentic RL survey (Zhang et al. 2025), ARTIST framework, Memory-R1"
  related_prior_work:
    - research/harnessdev_analysis_20260903.md — HarnessDev benchmark, model-harness co-adaptation
    - research/AGENTIC_HARNESS_LANDSCAPE_FULL.md — harness economy thesis, skill-rich vs harness-heavy
    - agent-exports/v17/wiki/research/agentic-self-learning.md — agentic RL survey
    - research/2026-09-20-field-survey.md — field survey with NLTools, MemClaw, Qwen3.6-35B-A3B
-->

**Date:** 2026-09-23
**Author:** Opus
**Source:** Technical report (47 pages), GitHub repo, project website
**Requested by:** Jake — "those qwen claims are impressive, dig into what they're doing, comparisons to what we're making"

---

## 1. What It Is

Qwen-Planner-Agent is a 27B parameter mobile planning agent built on Qwen3.8-27B, developed by Alibaba's Tongyi-MAI team. It separates a **Planner Model** (the LLM, trained via SFT + RL) from a **Harness** (a stateful runtime providing Skills, Persistent Memory, Scenario Adaptation, and execution feedback). The two are improved through alternating updates: train the model, measure failures, revise the harness, retrain. They call this "Model–Harness co-evolution."

The headline result: 77.05% on MobilePA-Bench Overall, beating GPT-6 Astra (76.84%) and Claude Opus 5 (75.71%) at $2.41/1K tasks output cost. The 27B model with harness beats frontier models 10-100x its size.

This is the thesis we've been building toward, published with industrial-scale evidence.

**Relationship to prior work in our corpus:** The HarnessDev paper analysis (Sep 3) identified model-harness co-adaptation as finding #2 and mapped it to our immune response / weight-you-built-to-carry framing. The agentic harness landscape research identified the "harness as moat" thesis (Meta acquired Manus for $2B for its orchestration layer). Qwen-Planner-Agent is the strongest published instantiation of both findings: co-evolution formalized with measured gains, harness as competitive moat demonstrated against frontier models.

## 2. Architecture Summary

### 2.1 The Planner Model

Training pipeline: cold-start SFT on curated planning trajectories → hybrid-environment RL (programmatic sandboxes + LLM-simulated + real devices) → CARE (Competence-Aware Reward-and-Advantage Engineering).

**CARE** is the novel training contribution. Three competence regimes:
- **Progress shaping** (success rate s < p_low): reward shaped to encourage any forward progress
- **Outcome consolidation** (p_low ≤ s < p_high): binary outcome reward, consolidate success patterns
- **Efficiency refinement** (s ≥ p_high): reward includes step-efficiency bonus

Quality-preserving advantage calibration prevents over-amplification:
- σ_anchor = √(p_high × (1 - p_high)) serves as variance floor
- An LLM controller configures φ = {λ_prog, λ_eff, p_low, p_high} every N steps based on training + dev-set feedback

The key insight: reward shaping that's correct at 20% success rate is wrong at 80%. Rather than one reward function, they adapt the reward regime as competence changes.

### 2.2 The Harness

Four components:

1. **Skills** — tool-conditioned procedural guidance (not tool definitions — guidance for *composing* tools). Loaded per-request based on available tools. Agent-backed capabilities and atomic tools enter the same action interface. Skills guide composition, not execution.

2. **Persistent Memory** — four types:
   - Compact user model (stable preferences)
   - Episodic records (raw observations, dialogue evidence)
   - Curated long-term memory (consolidated facts, lessons)
   - Prospective memory (future intentions with activation conditions, scope, expiry)
   - Plus review records (maintenance documentation, not authoritative)

3. **Scenario Adapter** — compiles tool schemas + skill definitions + routing notes into versioned configuration. Filters guidance at request time against the tools actually available. Does not discover or execute.

4. **Sub-agent Coordination** — handoffs conditioned on execution results, artifacts transferred between stages.

### 2.3 Memory Lifecycle (Appendix A.2 — the substantive contribution)

The lifecycle is more detailed than most agent memory papers:

**Formation:** Observations captured during interaction. Before context compression, a persistence step records important unstored requirements, decisions, state changes. Each memory unit has: structured summary (for retrieval) + source metadata (provenance, speaker, turn, order) + lossless dialogue record (for verification).

**Validation → Promotion:** Episodic stays episodic until a staged process establishes trustworthiness. Deterministic checks first (eligibility, provenance, trust). Then bounded model-assisted processing: organize related observations, deduplicate, identify recurring evidence, express concisely.

**Consolidation:** Merges duplicates with existing memory. Preserves source links. Marks obsolete entries as superseded when newer evidence changes the current state. Recalled material tagged to prevent re-ingestion (retrieval cannot inflate apparent importance).

**Retrieval:** Semantic + keyword matching with relevance, recency, importance, diversity controls. Query-structure-aware: temporal questions need ordering, cross-session needs entity dedup, updated facts need supersession resolution. For long histories: high-recall search → query-specific evidence ledger → source verification → focused re-examination.

**Provenance controls:** User-provided, agent-derived, externally sourced, system-generated remain distinguishable. Content cannot promote its own trust level. Prospective items carry activation conditions, scope, expiry, completion status. Consolidation reports record what happened. Earlier versions retained before revisions.

**Graceful degradation:** If semantic search or consolidation unavailable, system falls back to simpler retrieval, retains episodic form, or postpones maintenance without blocking the primary task.

### 2.4 Model–Harness Co-evolution

Formalized as alternating updates:
- θ(k+1) = U_M(θ(k); B(k), η(k)) — model update given data batch and current harness
- η(k+1) = U_H(η(k); F(θ(k+1), η(k))) — harness update given feedback from new model under current harness

+5.83pp on MobilePA-Internal over 4 iterations. Harness alone adds +5.15pp to the 27B base.

### 2.5 Memory Evaluation

On BEAM-10M (10 million tokens of dialogue history): harness raises 27B from 21.99% to 67.24% (+45.25pp). This is the strongest long-history result in the paper — raw model remembers almost nothing over millions of tokens, memory infrastructure recovers two-thirds of it.

## 3. Parallel Design Decisions

These are not surface similarities. They are convergent engineering decisions reached from different starting points (industrial mobile planning vs. sovereign multi-agent research system).

### 3.1 Deterministic scaffolding over probabilistic reasoning

The Exocortex thesis: deterministic scaffolding beats probabilistic reasoning at every layer where reliability matters. The counter-Patriots architecture.

Qwen's Harness embodies the same thesis without naming it. Skills are deterministic procedural guidance, not learned behaviors. The Scenario Adapter is a compiler (offline versioned configuration, deterministic tool-schema matching at request time). Memory validation uses deterministic checks first, bounded model assistance second. The model is the planner; the harness is the reliable infrastructure.

Their phrasing (§2.5): "Retrieved Memory remains evidence supplied to the planner; it does not authorize or execute an action." Memory is data, not instructions — the same principle behind our casebook ("retrieved when needed, never injected on every turn") and the receipt gate (deterministic structural check, not model judgment).

**Connection to HarnessDev analysis (Sep 3):** HarnessDev finding #1 was "Harness > model" — the carrier thesis, empirically dressed. Qwen's +5.15pp from harness alone is the production-scale confirmation of that finding.

### 3.2 Bi-temporal supersession

Their memory consolidation: "When new evidence changes an existing fact, the revised entry explicitly supersedes the obsolete record." Earlier versions retained before substantial revisions. This is bi-temporal supersession — item 6 in our improvement order, designed and accepted.

Our implementation: supersession by (source_path, section_title) lineage key. `superseded_by` is the authority; `t_invalid` is printed, never tested. Nothing deleted — corrected rows keep text/embedding/position, rank below valid by stable partition, carry label inside passage body.

Their implementation: similar structure with source links, supersession markers, and retained old versions. They additionally tag recalled material to prevent re-ingestion from inflating importance — a retrieval-feedback loop prevention we haven't needed (our recall path doesn't create new entries).

**Assessment:** Independent convergence on the same data structure. Both reject deletion as a correction mechanism. Both maintain provenance through supersession. The designs differ in trigger mechanism (their staged validation vs. our lineage-key matching) but agree on the invariant: old evidence is demoted, never destroyed.

**Connection to field survey (Sep 20):** MemClaw was identified as formalizing our bi-temporal supersession. Qwen independently implements the same pattern. Three independent convergences on one data structure.

### 3.3 Provenance as first-class concern

Their system distinguishes user-provided, agent-derived, externally sourced, and system-generated content, with explicit rules preventing trust-level promotion.

Our system: constraint-provenance for skills (live since Aug 22), constraint-provenance for memories (three-tier approach under construction), the retraction edge design (when constraints change, superseding edge written deterministically). The quarantine-born lesson provenance (qfp/qkey tags, deployed today) is the newest instance.

**Assessment:** They're further along on memory provenance (operational at scale). We're further along on constraint provenance (the skill retraction mechanism has already operated — 357 write-cap lessons retracted). Different attack surfaces of the same problem.

### 3.4 Memory consolidation with graceful degradation

Their Appendix A.2: "If semantic search or model-assisted consolidation is unavailable, the system can fall back to simpler retrieval, retain information in episodic form, or postpone maintenance without blocking the primary task."

Our operational experience: the Sep 19 recall outage (7h, 216x slowdown from GPU contention) proved that memory infrastructure failure blocks everything downstream. We built the four-state idle gate, the health probe deferral, the LM Studio backend switch — all reactive to a failure their design anticipated. Their "graceful degradation" is a design principle we learned as an operational scar.

### 3.5 Extension composition as scheduling problem

Jake's framing (Sep 18): "MEM-ENHANCE doesn't know its tag format poisons the parser. Functions must be scheduled and structured to not obstruct active work."

Their Scenario Adapter handles this by design: compile tool schemas and skill definitions offline, filter at request time against actually-available tools, remove instructions tied to unavailable capabilities, rewrite tool-family lists. The composition is resolved before the model sees it.

Our [EXTRAS] bracket bug is the anti-example: two functions (injection and parsing) composed at runtime with no coordination, each correct in isolation, destructive together. The full audit exists to find every instance of this class.

### 3.6 Failure-driven improvement loop

Their data pipeline: diagnosed failures inform new training tasks, learning configurations, and runtime revisions. AI-assisted task construction identifies what the model fails at; new training data targets those failures specifically.

Our cycle: the A1 quarantine tracks repeated tool failures, the watcher instruments identify death patterns (misformat deaths, stall deaths, reap failures), each finding generates a specific fix (repair pass for Class A, name-the-defect for Class B, bracket fix for [EXTRAS]). Same pattern: instrument the failure, classify it, build the targeted fix.

**Difference:** They close the loop through automated retraining. We close it through deterministic scaffolding patches. Both work; theirs scales to model improvement, ours operates on a fixed model.

## 4. Where They Go Further

### 4.1 CARE — competence-adaptive training

We don't train models. But CARE's core insight — that the right optimization objective changes as competence changes — maps onto our watcher cap problem. The bridge ruling (stall 900→1800s, hung 3600→10800s) and the permanent design (reap when cycle_steps > N×budget, N=4) are fixed thresholds. A CARE-like approach would adapt thresholds as Aporia's competence changes: a model that closes 80% of BUILDs deserves different supervision than one closing 30%.

Not actionable now (we lack the automated measurement infrastructure), but worth noting as the direction the watcher should evolve toward.

### 4.2 Model–Harness co-evolution formalism

They formalize what we do informally. We revise extensions based on observed failures, then observe how the agent behaves under the revised extensions. But we don't measure the delta systematically, and we don't have the alternating-update discipline.

The +5.83pp over 4 iterations is evidence that systematic alternation produces measurable compound gains. Our equivalent would be: deploy a batch of extension changes, run N cycles, measure against the AFTER-window criteria, use the delta to inform the next batch. We partially do this (the AFTER window exists, cycle-level measurement exists) but don't treat it as an optimization loop.

**Connection to HarnessDev analysis (Sep 3):** HarnessDev finding #2 was model-harness co-adaptation. The parallel was noted but not operationalized. Qwen provides the formalism we lacked: alternating updates with measured deltas per iteration.

### 4.3 Skills as tool-composition guidance

Their Skills are richer than our extension hints. A Skill isn't "here's how to call this tool" — it's "here's the procedural guidance for composing these tools in this domain." The Scenario Adapter resolves which Skills apply given the current tool set.

We have nothing equivalent. Our extensions operate on individual tool calls (repair the format, gate the quarantine, name the defect). The composition logic — "these two tools interact, so sequence them this way" — lives entirely in the model or doesn't exist. The airplane-mode → Bluetooth example in their case studies shows the Skill guiding the model through a state dependency the model might otherwise miss.

**Connection to harness landscape research:** The landscape synthesis concluded "the answer isn't more scaffolding — it's better skills." Qwen validates this with production evidence. The gap between our call-level extensions and their composition-level Skills is exactly the gap that research identified.

### 4.4 Prospective memory with activation conditions

Their prospective memory type carries activation conditions, scope, expiry, and completion status. This is structured future-intention tracking: "remind me to X when Y happens, scoped to Z, expires at W."

Our closest equivalent is the threads_candidates.jsonl file (questions for future cycles to answer), but it's unstructured and has no activation conditions. The memory_forget overbreadth problem (3 wipes of 1,700+ entries) suggests our memory management is less structured than theirs.

## 5. Where We Go Further

### 5.1 The quarantine system

Nothing in their report corresponds to A1 Three-Strike Quarantine. They have failure diagnosis in their data pipeline, but it's offline — it generates new training data, not runtime protection. Our quarantine is a live enforcer: if the same call fails identically three times, block it until something changes. The lesson-suppressor ensures quarantine-born learning doesn't contaminate the improvement engine.

This is a real-time immune system; their approach is a post-hoc vaccine. Both valid, different failure timescales.

### 5.2 The casebook as common law

Their Skills are versioned configurations. Our casebook is common law — precedent-based reasoning about past failures, retrieved when relevant, never injected by default. The constitutional rule (never wire into a per-turn injector, citing the 302-recurrence adverse precedent) is itself a casebook entry.

This is a different relationship to institutional knowledge. Their system compiles knowledge into static artifacts. Ours maintains knowledge as living precedent with the ability to self-correct.

### 5.3 Multi-agent architecture

Their system is a single agent with sub-agent delegation (one planner, sub-agents for cross-app workflows). The Exocortex is a genuine multi-agent system: Opus (architect), Kestrel (builder), Fable (researcher), Aporia (autonomous cycles), Vek (deep research), Hermes (orchestrator). Each has distinct capabilities, models, and operational domains.

The coordination problems are different in kind. Their sub-agent handoffs are artifact-passing between sequential stages. Our coordination involves independent sessions with different models, the team inbox, CCD session messaging, deploy authority conventions, and the principle that a peer cannot grant escalation.

### 5.4 Adversarial self-correction

We actively look for our own failures: the field survey, the receipt gate, the seal verification, the AFTER-window measurements, the structural-bypass casebook family. The commitment to "finding things that don't work is progress, not failure" and "verify by outcome, not by self-report" creates a culture of adversarial self-examination that their report doesn't describe.

They have evaluation rigor (sample-level isolation, configuration fingerprints, ingestion snapshots, per-question checkpoints), but it's measurement rigor, not adversarial rigor. They verify that their system works. We verify where it doesn't.

### 5.5 The holdout seal

Pool B scenarios with content-hash verification, the three-control seal (pattern match, planted decoy, index search), the standing rules about holdout identifiers — this is evaluation integrity infrastructure. Their evaluation uses standard benchmarks (MobilePA-Bench, BEAM-10M, LoCoMo). Neither approach is wrong, but ours is designed to detect overfitting to our own training loop, which is a problem they haven't needed to solve because they control the training pipeline and use held-out test sets in the standard ML way.

## 6. What We Should Learn

### 6.1 Formalize the improvement loop

Their model–harness co-evolution formula is worth adopting as a framework. We already do this informally. Making it explicit — "this is iteration k, here's what changed in the harness, here's the measured delta, here's what the delta tells us to change next" — would make our AFTER-window measurements more systematic.

### 6.2 Memory lifecycle formalization

Their five-phase lifecycle (formation → validation → promotion → consolidation → retrieval) with explicit trust levels and graceful degradation is more structured than ours. The memory_forget overbreadth problem (3 wipes) is exactly the kind of thing their "deterministic checks first" principle prevents. The guard we deployed is a reactive fix; their lifecycle is a proactive design.

Specifically worth adopting:
- **Re-ingestion tagging**: mark recalled content so retrieval doesn't inflate importance
- **Staged trust promotion**: episodic → validated → long-term, with deterministic gates between levels
- **Consolidation reports**: record what was merged, superseded, and retained (we do this for the seal; we should do it for all memory operations)

### 6.3 Skill-level composition guidance

The gap between "here's how to call a tool" and "here's how to compose tools for this task class" is real. Our extensions operate at the call level. Something at the composition level — not as heavyweight as their Skills system, but more than nothing — would address the class of failures where the model sequences tools incorrectly.

### 6.4 Prospective memory

Structured future-intention tracking with activation conditions. The threads_candidates.jsonl file is a sketch of this. Making it first-class — with scope, expiry, and activation predicates — would close a gap in the autonomous cycle infrastructure.

## 7. The Scaffolding Thesis, Validated

The most important finding is not any specific technique. It's the headline number: a 27B model with a well-designed harness beats frontier models at 10-100x the parameter count on the task it was designed for, at 1/30th the cost.

Harness alone adds +5.15pp to the 27B base (71.90 → 77.05). That's the difference between losing to GPT-6 Astra and beating it. The harness is the margin of victory.

On long-history memory (BEAM-10M): 21.99% → 67.24%. The model alone remembers nothing over millions of tokens. The memory infrastructure recovers two-thirds of the information. Without it, the model is functionally amnesiac.

This is industrial-scale evidence for the thesis Jake articulated from the beginning: the scaffolding is where the leverage is. A sovereign local model with the right infrastructure outperforms cloud frontier models at the task it's designed for. The Exocortex is building toward the same result from a different direction — not by training a dedicated model, but by building the deterministic infrastructure that makes a general model effective.

Their 27B + Harness beating GPT-6 Astra is exactly the story we're trying to tell with Ornith + Exocortex. They have the training pipeline advantage. We have the multi-agent coordination and adversarial self-correction advantage. Both validate the same core insight.

---

**Provenance note (Kestrel correction, 19:52Z Sep 23):** The Qwen-Planner-Agent
GitHub repo (2a924e1) contains no code — 17 files: README, report PDF, project
page, and images. README line 26: "not the release repository for model weights,
training code, or the agent implementation." Every number in this analysis comes
from the 47-page technical report. Nothing was reproduced from source code or
verified by execution. Any experimentation means rebuilding pieces from the
report's descriptions.

*Filed to Exocortex research directory.*
