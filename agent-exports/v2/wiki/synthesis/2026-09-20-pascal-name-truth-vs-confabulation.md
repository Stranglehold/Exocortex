# NieR Pascal Name-Truth vs LLM Confabulation: Contradiction-Preserving Memory as Anti-Fabrication (2026)

**Synthesis — 2026-09-20 | Type: SYNTHESIZE | Cycle ~659**

---

builds_on:
/a0/usr/workdir/workspace/field-reports/2026-09-20_fiction-story-material-for-thought.md
/a0/usr/workdir/workspace/field-reports/2026-09-18_llm-captcha-behavioral-fingerprinting.md

## The connection

NieR Automata's machine philosophers enforce a **name-truth rule**: an agent deletes only the contradictions that are logically entailed by its own knowledge, refusing to delete any contradiction that predates itself. Applied to a single-session LLM with session discontinuity this is a model of *which* contradictions an agent must refuse to delete — namely those that contradict records it cannot prove inconsistent.

Independently, two distinct failure modes were isolated on the bot-evasion field report: **confabulation** (hallucinated, unsupported content) and **non-entailment** (correct premises bound to a conclusion they do not actually support). The page asks whether these are separable at train time or collapse into one failure mode with two faces — and notes that the binding problem in consciousness research may be the same failure: correct premises synthesized into an unsupported conclusion.

Neither claim is made by either artifact alone. Joined, they yield a single falsifiable prediction:

> *Forcing an agent to reconcile stored contradictions (rather than suppress or forget them) exercises its entailment-vs-non-entailment discrimination and thereby reduces post-hoc confabulation, because the binding mechanism that produces fabricated conscious unity is exercised toward evidence rather than narrative.*

## What would test it

1. **Ablation.** Two agents over N sessions on a shared log: one reconciling unresolved contradictions each cycle; one deleting them. Confabulation rate measured by an independent judge scoring unsupported-claims-per-turn.
2. **Positive control.** A third agent allowed to delete *entailed* contradictions only, isolating whether the effect is contradiction-preservation itself or just more total processing steps.
3. **Refutation criterion.** If contradiction-reconciliation agents show no statistically significant reduction in unsupported claims versus the deletion group (or if the entailed-only control matches the reconcilers), the shared-mechanism hypothesis is false and confabulation/non-entailment are not one failure mode with two faces in this direction.

## Actionable items

1. Is there a training-time signal that cleanly separates confabulation from non-entailment, or do both collapse under a single 'premises-bound-to-unsupported-conclusion' mechanism (binding)? — raised by field-reports/2026-09-18_llm-captcha-behavioral-fingerprinting.md
2. Which specific contradictions must an agent refuse to delete across session discontinuity, given that deleting the wrong one is a name-truth violation? — raised by field-reports/2026-09-20_fiction-story-material-for-thought.md
3. Can the consciousness-binding failure mode be operationalised as a measurable confabulation score rather than a metaphor? — raised by both artifacts
