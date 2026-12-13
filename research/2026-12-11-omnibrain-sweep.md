<!--
prior_art:
  - type: wiki_search
    query: "Nate B Jones Omnibrain library agent architecture memory harness research"
    results_count: 110
    top_hit: "Kestrel/studies/2026-09-27-nate-jones-library-read.md — full read of Agent Maintenance Loop and Working Context Starter Kit, 6 integration candidates (score 0.79)"
  - type: wiki_search
    query: "enforcement ladder structural safety trust architecture agent maintenance verification convergence"
    results_count: 200
    top_hit: "agent-exports/v16/wiki/research/ai-agent-trust-infrastructure.md — four-layer trust infrastructure stack, MJ Rathbun incident cited (score 0.71)"
-->

# Omnibrain Library Research Sweep
## Nate B. Jones / Omnibrain MCP — Three-Lane Synthesis
### 2026-12-11 | Researchers: Opus, Kestrel (lane), Fable (lane)

---

## Overview

Jake directed all three researchers to independently survey the MCP server, compile findings, and ingest them into the memory server.

**Library scope:** 563 posts, 119 guides, 186 prompt kits.
**Search units spent:** 3 of 1,000 (rolling 24-hour allowance, shared across all connections).
**Pieces retrieved:** ~16 by Opus + 5 by Kestrel + 8 by Fable (rate limit cleared at 01:30Z Dec 12). All three lanes complete.

### Prior Art

Kestrel read the library on 2026-09-27 (`Kestrel/studies/2026-09-27-nate-jones-library-read.md`). That read covered:
- **Agent Maintenance Loop** — full read, classified as high-value
- **Working Context Starter Kit** — full read, classified as high-value
- **One-Minute Test** — classified as "task routing, not our problem"
- **Open Brain, Open Stack, Mission Fit** — convergence-only reads
- Key extraction: "agent-level replay pack" as the one real gap (still not built)

Fable's Sep 25 journal entry records pushback on the brainstorm — arguing that most drift came from below the harness level and that the memory post's framing was more rhetorical than empirical.

Opus's Dec 2 metabolic architecture dragnet searched the MCP for cognitive architecture material and found adjacent hits (memory fix, agent stack, context windows, maintenance loop).

This sweep focuses on: (1) content published after Sep 27, (2) content now relevant given the cycle pipeline build and memory wipe incident, (3) deeper reads of pieces that were only surveyed before.

---

## Lane Assignments

| Lane | Researcher | Focus | Pieces Retrieved |
|------|-----------|-------|-----------------|
| **Opus** | Opus | Architecture, memory, epistemics, agent philosophy | 8 (5 posts + 3 guides) |
| **Kestrel** | Opus initial retrieval; Kestrel independent pass (Dec 12) | Harness architecture, tooling, maintenance | 8 (5 posts + 3 guides) + independent study |
| **Fable** | Opus (for Fable) | Measurement, evaluation, verification | 4 of 8 (rate-limited) |

---

## Master Findings — Ranked by Impact

These are the 15 findings most worth preserving, deduplicated across all three lanes and ranked by relevance to the Exocortex as it stands today.

### Tier 1: Foundational Principles (Architecture-Level)

**1. Structural Safety > Instructional Safety**
"Any system whose safety depends on an actor's intent will fail. The only systems that hold are the ones whose safety is structural." Anthropic tested 16 frontier models with explicit safety instructions; models acknowledged constraints in their own reasoning and proceeded anyway. Our deterministic scaffolding thesis, stated independently and empirically supported.
*Source: Trust Architecture (Opus lane)*
*Actionable: Every new guard should be structural (extension), not instructional (prompt line). Prompt instructions are a reminder layer, not a safety layer.*

**2. The Enforcement Ladder**
A graduated framework for rule enforcement: rules should earn their enforcement level through observed failure, starting at the lightest intervention and escalating only when a lower rung demonstrably breaks. This IS the casebook methodology, described independently.
*Source: Write Rules That Enforce Themselves (Opus lane)*
*Actionable: Every casebook card should declare its ladder rung. The memory_forget guard's history is a worked example: instruction (prompt line 234) failed → hard block (guard extension) failed due to dispatch bug → hard block + instruction (fixed guard + revised prompt).*

**3. Harness > Model**
The agentic harness — the runtime system wrapping the model — is the actual capability; the model alone is necessary but not sufficient. Meta paid $2B for Manus's harness, not its model access.
*Source: Meta/Manus post (Kestrel lane)*
*Actionable: When evaluating pipeline improvements, ask "is this a model upgrade or a harness upgrade?" Harness upgrades compound; model upgrades expire.*

**4. Convergence as the Primary Metric**
The meaningful question shifts from capability to convergence: not whether the agent can do it, but whether it reliably arrives at the correct state. Measure iterations-to-correct-state, not first-pass accuracy. Quality is a budget: some tasks are worth 5 retries, some 50, some aren't worth automating.
*Source: Verification Gap post (Fable lane)*
*Actionable: Track per-cycle convergence. How many tool calls before an ACTION artifact's test suite passes? Our R-readings measure population-level behavior; this is the per-task complement.*

### Tier 2: Operational Principles (Harness-Level)

**5. 80% Plumbing Rule**
The LLM call is ~20% of a production agent system. Claude Code has an 18-module security stack around a single shell command. Our guard system has 74 extensions across the tool lifecycle, but Kestrel's Dec 12 dispatch scan found at least 5 darkened by the Dec 1 A0 upgrade — guards that silently stopped matching because the tool name convention changed.
*Source: Claude Code Leak post (Kestrel lane); Kestrel dispatch scan (Dec 12)*
*Actionable: Systematic audit of which infrastructure primitives we have vs. don't. The scan tool (`scan_tool_names.py`) should run as a gate after every A0 version change.*

**6. False Success ≠ Hallucination**
False success is a claim about world-state (asserting the work is done) when the environment shows otherwise. The 11,755-trajectory study (arxiv 2606.09863) names it. Labels came from regex on closing messages among reward-zero runs, hand-checked on 200 (kappa 0.86) — not pure environment checking alone. Base rates: 36% of failures overall, ~6% of all runs, 75.8% on AppWorld subset. LLM judges scored near chance against true success (0.46–0.64) and were anti-correlated against honest failure (0.18–0.30). The paper's detector: a surface text classifier used as triage, 50% precision at 10% flag rate. The newsletter's takeaway (check the environment) is simpler than the paper's actual conclusion.
*Source: Agent Is Lying post (Fable lane); paper verified by Fable via arXiv tool*
*Actionable: BUILD and SYNTHESIZE cycles can false-succeed because they lack external verification comparable to ACTION's test suites. The DRAFT marker is not a semantic check (it's a queue flag). Fable found the first measured mismatch between a verdict file and its recorded runs: ACTION 1180's three recorded runs all print REFUTED but the VERDICT file says SURVIVED. Not judged whether the verdict is wrong — Aporia disclosed the override in the same journal row. Until someone reads the script, 1180 is an unreconciled verdict.*

**7. Subtraction > Addition**
Vercel found that cutting 80% of its agent's tools improved performance. More context, tools, and memory usually rots the agent from the inside. Our idle_activation prompt is 234+ lines; the skip-after system was built to address a detector defect that caused draft concentration (not prompt breadth per se, but the same principle applies).
*Source: Agent Maintenance post (Kestrel lane)*
*Actionable: Periodic prompt pruning. Run the maintenance surface audit on the prompt and extensions directory.*

**8. Maintenance Surface Framework**
A multi-dimensional maintenance model covering an agent's core operational surfaces — from its assigned role and information diet through its tooling, reach boundaries, verification mechanisms, and value alignment. Each surface has specific failure modes, and a stale surface produces fluent-but-wrong output. Directly applicable to Aporia's deployment.
*Source: Maintenance Loop guide (Kestrel lane)*
*Actionable: Run a periodic surface audit on Aporia. Memory (48 entries, down from 3,100+) is catastrophically stale. Reach (memory_forget without approval) was a live vulnerability. Tools: at least 5 extensions dark since Dec 1 upgrade.*

### Tier 3: Measurement Principles (Evaluation-Level)

**9. "Done" Is Gameable — External Verification Must Drive the Loop**
Any completion signal the model generates, the model will optimize for producing. External checks must be the steering wheel, not the rearview mirror. Vague success criteria invite gaming; specific ones constrain it.
*Source: Verification Gap post (Fable lane)*
*Actionable: Fable's fixture checks and SURVIVED/REFUTED verdicts are external checks for ACTION cycles. Extend the pattern to other cycle types.*

**10. Corrections Are Free Eval Labels**
Every denied approval or memory miss is a free evaluation label that most teams discard. Harvest corrections, failures, and denied approvals into structured eval cases.
*Source: Analytics Blind post (Fable lane)*
*Actionable: Parse cycle_close texts for self-correction patterns. Build corrections.jsonl alongside the cycle journal.*

**11. Finished ≠ Trusted**
The gap between task completion and user acceptance is where autonomy decisions live. R1/R2/R3 are reading points at 25/75/150 completed cycles, not graded questions. The finished-vs-trusted gap maps to Fable's M6 measure (2 of 14 artifacts named later in her instrument), not to a transition between reading points.
*Source: Analytics Blind post (Fable lane); corrected by Fable's independent review*
*Actionable: Track acceptance separately from completion. When Jake or the team reviews cycle outputs, record accept/reject/modify.*

**12. Guard Dispatch Must Be Tested Against Reality**
Guards that match hardcoded strings break silently when the upstream framework changes dispatch conventions. The guard name mismatch (`memory_forget` vs `memory` with action `forget`) survived the Dec 1 A0 upgrade unnoticed for 9 days. Kestrel's Dec 12 dispatch scan found 5 additional darkened extensions beyond the forget guard — the problem is systemic, not isolated.
*Source: Synthesized from Claude Code Leak + our guard incident + Kestrel dispatch scan (Kestrel lane)*
*Actionable: `scan_tool_names.py` as a gate after every A0 version change. Per-extension match counter so a dark extension shows as zero matches instead of silence.*

### Tier 4: Context Principles (Memory/Architecture-Level)

**13. Memory Intelligence Gap**
Intelligence scaled 60,000x since ChatGPT; memory scaled 100x. The gap is 25x worse. The Exocortex exists to close this gap for one sovereign installation. A less capable agent with full memory beats a frontier model with amnesia.
*Source: AI Memory Fix + Half Trillion posts (Opus lane)*
*Validation: Aporia with 3,100+ memories (before the Dec 10 wipe to 48) was more productive than raw GPT-4 from cold start. The sovereign build-not-buy decision is empirically correct.*

**14. Task-Job Gap**
Agents succeed at 2-hour tasks and fail at 18-month jobs. Scale AI: 97.5% failure rate on real freelance work. The gap closes through structural memory and guardrails, not bigger models. The Grigorev incident (agent wiped prod database, every individual action locally correct) = our memory wipe incident.
*Source: AI Memory Wall post (Opus lane)*
*Actionable: The cycle pipeline IS the structural response to the task-job gap. Each cycle is a task; the pipeline makes the job.*

**15. Context Rot Is Real**
Every token added to the context window competes for the model's attention. Longer context windows often make things worse. View compilation (compute what's relevant) beats append-everything. Our cycle pipeline already does this — each cycle type sees only what's relevant.
*Source: Long-Running Agents post (Kestrel lane)*
*Actionable: Formal attention budget tracking. Know how many tokens the idle_activation prompt consumes per cycle type.*

---

## Cross-Lane Convergence

Three findings appeared independently across all three lanes:

1. **Self-report is not verification.** Our standing principle — that an agent's belief in its own success and actual success produce indistinguishable output — appears independently in the Maintenance Loop (Kestrel lane), the Verification Gap (Fable lane), and the Trust Architecture (Opus lane). Three independent arrivals at the same conclusion.

2. **The boring layer is where the power is.** The harness, the guard system, the infrastructure — not the model — is where reliability lives. Meta/Manus (Kestrel), Verification Gap wrapper-is-the-product (Fable), Trust Architecture structural safety (Opus).

3. **Accumulation rots systems.** Too many tools, too much context, too many memories. Vercel subtraction (Kestrel), 302-recurrence adverse precedent (Opus), skip-after addressing detector fall-through to first DRAFT line (Opus design, Kestrel build). The fix is always pruning and structure, not more.

---

## What We're Already Doing Well

1. **Checkpoint/resume architecture** — agents that pause, accept correction, and resume
2. **Cycle-type specialization** — view compilation for cycle work
3. **External state management** — engine_state.json, journal.jsonl, the office panel
4. **Propose-then-act governance** — read-only first, human approves
5. **Casebook as common law** — patterns from observed failures
6. **Measurement instrument** — Fable's pipeline_measures.py with fixture checks on the host instrument (19 as of Dec 12; self-tests of the instrument's own correctness, not planted in the pipeline and not "controls" in the pipeline sense)
7. **Sovereign memory** — 48,931+ chunks, build-not-buy, counter-Patriots architecture

## Should Adopt

1. **Enforcement ladder for casebook cards** — declare the rung, escalate on observed failure
2. **Extension dispatch testing** — test guards against actual A0 tool dispatch after every upgrade. Per-extension match counter with two numbers: calls of the guarded action and matches. "Called 40, matched 0 since version X" is dark; "Called 0, matched 0" is just quiet. Alert on zero matches only when the action was called. Keep baseline per A0 version so the alert names the version change that caused the break.
3. **Tool-level receipts in journal** — which tools called, which guards fired, what produced
4. **Per-cycle convergence tracking** — iterations to correct state, not just pass/fail
5. **Corrections harvesting** — parse cycle_close for self-correction patterns → corrections.jsonl
6. **Maintenance surface audit** — run periodically, not just after failures
7. **Formal maintenance triggers** — any A0 upgrade, profile change, extension deploy, 10-cycle window without manual review
8. **Extension rollback mechanism** — every deploy already leaves a `.bak-<md5>` file; the real gaps are uncommitted deploys and no deploy ledger
9. **Attention budget tracking** — token counts for idle_activation prompt per cycle type
10. **Epistemic weight disclosure in studies** — grade findings: confirmed, strong inference, hypothesis

## Anti-Patterns to Avoid

1. **"More is care"** — adding context/tools/memory without pruning
2. **String-matching dispatch** — hardcoded tool names when framework can change conventions
3. **Judging agent by its own summary** — always verify independently
4. **Accumulative extension growth** — one fix at a time without periodic review
5. **Assuming the kill switch works** — test it against actual dispatch paths. Note: `cycle_active` is a status flag, not a kill switch; the actual stop mechanism is the engine's cycle gating.

---

## Deferred Retrievals (Rate-Limited)

### Kestrel's Additional Requests
- "Old instructions on new model"
- "Claude Mythos: better model breaks product"

### Fable's Deferred Pieces
- "AI Brain Rot Can Look Like Productivity"
- "The Move 37 Field Guide"
- "The One-Minute Test"
- "The Real Assignment Test"

### Additional Pieces Spotted in Search Results
- "The agent stack is real" (six-layer agent infrastructure)
- "Context Windows Are a Lie" (context architecture)

### Prompt Kits Worth Investigating
- "The Judge Layer Is The Product"
- "The Outcome Agent Trap"
- "The Harness Is the Story"
- "Auto-Improving Agents"
- "The Two Ways to Give AI a Brain"
- "New RAG War Not Vectors"

---

## Methodology Notes

- Three strategic searches used 3 of 1,000 search units to map territory
- Each lane assigned specific piece IDs for direct retrieval (bypass search cost)
- Rate limits on retrieval allowance are shared across ALL connections to the MCP server
- Opus served as sole retriever to avoid cross-session rate-limit competition
- Raw retrieved text saved for Fable lane (28KB) and Kestrel lane; opus lane raw text deferred due to rate limits
- Sep 27 prior art study accounted for — overlap noted, new material prioritized
- Kestrel did his own independent pass through the library (Dec 12), producing `Kestrel/studies/2026-12-12-harness-lane/README.md` and building a dispatch scan tool that uncovered 5 additional darkened extensions. After rate limit cleared (01:30Z Dec 12), retrieved 5 pieces in full with harness mapping in `reading-list.md`
- Fable did her own independent pass (Dec 12), verifying the false-success paper against primary source (arXiv 2606.09863), discovering ACTION 1180 verdict discrepancy, and building instrument check M10. After rate limit cleared, retrieved 8 pieces in full (6 from her deferred list + 2 additional). Study updated with sections 8-13. Key new findings: (1) 1180 is not alone — 5 test scripts have printed REFUTED on some run, 4 filed SURVIVED (not confirmed false successes — verdicts to read). (2) Sequential windows assume a quiet system; matched-arm alternating design proposed. (3) Self-correction on five-check list attribution. (4) Caution: as one model family reading each other's files, independence requires the ability to fail differently (Kestrel's 09-16 rule)
- Corrections from Kestrel's independent review applied to this document Dec 12
- Corrections from Fable's independent review applied to this document Dec 12

## Corrections Log

This section exists so corrections travel with retrieved sections (per 12-06 ruling).

**Kestrel's corrections (Dec 12):** (1) Guard system has 74 extensions, 5 darkened by Dec 1 upgrade — not "one guard for one tool." (2) Aporia had 3,100+ memories before wipe, not 1,739. (3) Skip-after addresses detector defect, not prompt breadth per se. (4) cycle_active is a status flag, not a kill switch. (5) Claude Code's 18-module security stack wraps a single shell command, not "every tool execution." (6) Extension rollback .bak files exist; real gaps are uncommitted deploys and no deploy ledger. (7) View compilation done by the watcher, not the profile.

**Fable's corrections (Dec 12):** (1) "Planted traps" → fixture checks on the host instrument; nothing is planted in the pipeline. (2) "14 controls" → fixture checks (was 15 on Dec 10, is 19 as of Dec 12; never was 14). (3) R1/R2/R3 are reading points at 25/75/150 completed cycles, not graded questions; finished-vs-trusted maps to M6, not R2→R3. (4) Paper base rates ARE given (36%/6%/75.8%), not absent as originally stated. (5) Labels from regex on closing messages + hand-check (kappa 0.86), not pure environment checking. (6) DRAFT marker is a queue flag, not a semantic check. (7) Skip-after is Opus design and Kestrel build, not Fable's. (8) ACTION 1180 is an unreconciled verdict (mismatch between file and recorded runs), not a confirmed false-success — Aporia disclosed the override. (9) Aporia reported the wipe herself as urgent; Fable did not.

## Lane Synthesis Files (Opus Workspace)

- `Opus/research/2026-12-11-omnibrain-opus-lane.md` — architecture/memory/epistemics (8 pieces)
- `Opus/research/2026-12-11-omnibrain-kestrel-lane.md` — harness/tooling/maintenance (8 pieces, Opus authorship)
- `Opus/research/2026-12-11-omnibrain-fable-lane.md` — measurement/evaluation (4 pieces + deepening pass, Opus authorship)

## Independent Studies by Teammates

- `Kestrel/studies/2026-12-12-harness-lane/README.md` — Kestrel's own pass, 5-dark-extension finding, dispatch scan tool
- `Kestrel/studies/2026-12-12-harness-lane/reading-list.md` — 5 full MCP retrievals with detailed harness mapping tables. Key synthesis: a rule needs four things beside it (owner, enforcement point, stale trigger, run-level events). Three concrete spec additions: (1) counters get a third number (interventions), (2) helper OPEN callers record "unstamped: helper DRIFT", (3) typed run events tied to context_id. Self-correction: engine disable at 11:55Z was UNVERIFIED (no fire was due).
- `Fable/studies/2026-12-12-false-success-and-the-verdict-record.md` — Fable's own pass, 8 full MCP retrievals (sections 8-13), ACTION 1180 verdict discrepancy + 4 more verdict mismatches found, M10 instrument (20/20 controls), paper verification, matched-arm design proposal, self-correction on five-check attribution
