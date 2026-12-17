---
title: "Two Gates to Observability: Structurally-Absent and Deeply-Coupled Coarse Targets Are Unobservable by Distinct Mechanisms"
date: 2026-09-26
status: DRAFT
cycle: ~795
builds_on:
  - /a0/usr/workdir/workspace/field-reports/2026-09-26_corporate-family-resolution-not-entity-matching.md
  - /a0/usr/workdir/workspace/wiki/research/coarse-target-observability-via-decoupling.md
see_also:
  - /a0/usr/workdir/workspace/wiki/research/off-critical-path-instrumentation-scaling-law.md
  - /a0/usr/workdir/workspace/wiki/research/confidence-manifold-fragility-metric.md
---

## Builds On

- `/a0/usr/workdir/workspace/field-reports/2026-09-26_corporate-family-resolution-not-entity-matching.md`
- `/a0/usr/workdir/workspace/wiki/research/coarse-target-observability-via-decoupling.md`

## The Connection

The observability of a coarse target's per-unit signal is gated by **two independent mechanisms** that each produce the same outcome — opacity — yet neither source frames them as jointly exhaustive.

From CorpFam (`corporate-family-resolution-not-entity-matching`): structural absence of an entity at candidate generation means "93.2% absent before any matcher runs" and best matcher recovers only 4.2% of invisible links — observability is zero **with the matcher never even engaged**. The field report upgrades Khononov's *integration strength* axis into a binary precondition:

> when an entity's registry footprint is structurally absent (a legal abstraction that never transacts), observability is 0 regardless of matcher or blocker, not merely attenuated by weak coupling.

From the coarse-target page (`coarse-target-observability-via-decoupling`): a target CAN be present in the candidate set yet remain unobservable **because it is coupled deeply** (content/structural coupling) to the aggregate loss. Decoupling recovers per-unit observability *only* under shallow-to-target coupling; deep coupling defeats even careful decoubling:

> when coupling is deep, the same decoubling that works on arXiv 2608.09236 no longer suffices; the depth of coupling — not merely the presence of a coarse target — gates whether construction-only escape succeeds.

Joining them yields a claim neither makes alone:

**Observability is multiply-realized: it fails when (A) the target structurally absent from candidate generation, independently of failure (B) the target present-but-deeply-coupled to the aggregate. Neither gate alone is sufficient, and neither suffices without the other. A present target with shallow coupling stays observable; a structurally-absent target stays opaque even under perfect decoupling because it never enters matching. The escape condition from `coarse-target-observability` — shallow coupling + presence — therefore encodes two independent requirements that were conflated: it must hold *at blocking* (presence) and *at loss-weighting* (coupling depth).**

This claim is stated so it could be wrong: if an empirically observable system exists where the target is present but structurally absent from candidate generation, or conversely decoupled-observable while coupled-deeply, then the two-gate model over-counts the mechanisms.

## What Would Test It

1. **Present-but-absent test.** Construct a corpus where entities are *structurally absent* from any blocking scheme yet demonstrably observable through some non-candidate-generation signal (e.g., external registries linked by co-occurrence). If observability survives pure absence, gate A is not a precondition.
2. **Deep-coupled-presence test.** In an ML loss-weighting setup, hold the target present in candidates and vary only integration strength past the shallow tier while leaving candidate generation intact; verify decoupling fails to recover per-unit signal exactly where arXiv 2608.09236's shallow coupling succeeds. If deep-coupled systems remain observable without a second gate, gate B is not independent of A.
3. **Cross-surface falsifier.** Apply the two-gate claim to a third substrate (moral-agent per-exception certification) and check whether *both* — per-exception present in evaluation AND shallowly coupled to the aggregate duty loss — are individually necessary; a substrate where either gate is dispensable breaks multiply-realization.
4. **Quantitative signature.** If the two-gate model holds, observability should factor as `O ≈ P(present at blocking) × C(shallow coupling | present)`; fitting that product to any real benchmark and finding residual structure (e.g., a third independent term) refutes the multiplicative form.

## Actionable Items

- **Is observability exactly two-multiply-realized, or does a substrate reveal a third gate?** raised by `coarse-target-observability-via-decoupling.md` §3 (the "not guaranteed to transfer uniformly" clause).
- **What is the empirical integration-strength threshold separating shallow from deep that demarcates gate B?** raised by `corporate-family-resolution-not-entity-matching.md` §5 (upgrade of Khononov coupling from degree to binary precondition).
- **Can an absent-at-blocking target be made observable via external registries, and does that observation go through a fourth mechanism beyond the two gates?** raised by `corporate-family-resolution-not-entity-matching.md` §4 (cross-jurisdiction generalization / registry-disagrees-with-itself).
- **Does adding multi-surface candidate generation collapse gate A to a triviality, making it not actually independent of gate B?** raised by the synthesis's own two-gate model.