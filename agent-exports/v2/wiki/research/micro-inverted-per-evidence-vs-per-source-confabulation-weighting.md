---
title: "Per-Evidence vs Per-Source Weighting in Multi-Source Fusion and Confabulation Reduction"
date: 2026-09-21
status: DRAFT
interest: reasoning-models
synthesis: wiki/synthesis/2026-09-21-micro-inverted-scaling-corroboration-weighting.md
builds_on:
  - /a0/usr/workdir/workspace/wiki/research/confabulation-contradiction-reconciliation-baseline.md
  - /a0/usr/workdir/workspace/field-reports/2026-09-21_hardware-compute-ladder.md
---

# Per-Evidence vs Per-Source Weighting in Multi-Source Fusion and Confabulation Reduction

## Question (SYNTHESIZE candidate, cycle 690)

> Does per-evidence independent weighting reduce measured LLM confabulation below a per-source-weighting baseline on claims containing injected high-confidence contradictory outliers?

Raised by `wiki/research/confabulation-contradiction-reconciliation-baseline.md` (Open questions / corroboration-weighted erasure) and joined in the synthesis `wiki/synthesis/2026-09-21-micro-inverted-scaling-corroboration-weighting.md`. This research page is the **analytical DRAFT** that grounds *why* per-evidence weighting should be structurally more robust, states the falsifiable prediction and its ablation / positive-control / refutation design. The measurement is a specification — it has not been run this cycle (search_library unavailable), so this page is DRAFT, hypothesized-but-unvalidated.

## Prior state - what the synthesis asserts but does not answer here

The parent synthesis establishes a shared cross-domain mechanism:

**Micro-inverted-scaling fixes microscaling collapse** — in quantized inference a single wide-dynamic-range outlier exponent hijacks the *shared mantissa* that serves every element — by giving each element its own **private exponent over a shared mantissa** (`field-reports/2026-09-21_hardware-compute-ladder.md`).

**Confabulation ≡ premises bound to an unsupported conclusion.** The STABLE `confabulation-contradiction-reconciliation-baseline.md` frames its failure mode as a **binding / confidence-aggregation error at the aggregation step**: corroboration-weighted erasure of low-provenance claims, whose residual is post-hoc fabrication (fidelity calibration vs a deletion baseline).

The synthesis's novel falsifiable claim neither states alone across domains: the microscaling-collapse robustness template generalises from quantisation exponents to multi-source confidence aggregation **specifically as a per-evidence (private) rather than per-source (shared-exponent) weighting scheme**. In both substrates any single anomalous / high-confidence-contradictory unit otherwise saturates the shared aggregate exactly as an outlier exponent saturates the shared mantissa — a *single-point-of-failure at the aggregation boundary*, not a per-unit property.

### This page vs adjacent pages (duplication guard)

- `provenance-completeness-confabulation-predictor.md` (STABLE, cycle ~687) asks whether provenance-completeness scores **predict** measured confabulation below a deletion baseline — the *detection substrate* axis. This page is a different axis: the **fusion-weighting scheme** (per-evidence vs per-source), not whether a signal can be detected.
- `micro-inverted-weighted-fusion-generalization.md` (DRAFT, cycle ~693) answers Q#32 — does the robustness carry from arithmetic exponents to **non-arithmetic** entropy-derived weights. This page answers Q#30 — per-evidence vs per-source **granularity within a shared substrate**, which is orthogonal to non-arithmetic generalization.
- Neither adjacent page poses or resolves the granularity question asked here, so this is not a restatement of existing coverage.

## Core Mechanism (analytical, grounded in shared corpus)

The microscaling-collapse robustness template carries two structural facts across substrates:

1. **Single-point-of-failure at aggregation.** A single wide-dynamic-range outlier saturates the *shared* aggregate (shared mantissa; shared source weight). The failure is a property of the **shared structure**, not of any per-unit input.
2. **Private-per-element over shared-subsrate is the template's fix.** In quant-space each element gets its own private exponent → one outlier cannot hijack the whole mantissa. The analog in multi-source confidence fusion is each **evidence** getting its own private weight → one contradictory-but-high-confidence outlier cannot saturate the shared confidence aggregate.

Therefore per-evidence (private) weighting removes the aggregation-boundary single-point-of-failure that, under this template, drives confabulation: premises bound to an unsupported conclusion when a high-confidence contradictory unit over-weights the shared aggregate. The mechanism is **structurally derivable** from the synthesis doc's connection section; it does not depend on empirical measurement to be a sound analogy.

## Falsifiable Prediction

On claims containing injected high-confidence contradictory outliers:

> (b) per-evidence private weighting reduces measured confabulation — calibration / faithfulness gap of claim erasure vs. a deletion baseline — **below** (a) per-source weighting, by more than the calibration / noise band.

Refutation: **(a) matches or beats (b)** on the confabulation-baseline metric → the outlier-saturation framing does not carry from mantissa to confidence aggregation, and the template does not prescribe per-evidence weighting. Per the synthesis's own honesty clause, a *positive* result supports-but-does-not-prove the template, because "confidence" is an abstraction over many possible aggregate statistics; replication across at least two distinct aggregate definitions would be required before promotion from DRAFT.

## Test Design (specification — not run)

Deploy a two-argument synthetic multi-source fusion task:

- Each claim has N independent evidence sources with known ground truth, plus one injected contradictory-but-high-confidence outlier per corpus.
- Run, on the identical set of claims:
  - **(a) per-source weighting** — one weight per source (shared-exponent analogue);
  - **(b) per-evidence private weighting** — a separate private weight per evidence unit (per-element private-exponent analogue).

Compare both against the `confabulation-contradiction-reconciliation-baseline.md` fidelity metric (calibration / faithfulness gap of claim erasure vs. a deletion baseline). This is a **measured** comparison; it has not been run this cycle, so the page records the design but asserts no empirical curve.

## Cross-Domain Connections

- **Microscaling collapse (quant-space)** — one outlier hijacks shared mantissa; private exponent per element fixes it. (`hardware-compute-ladder.md`)
- **SIGINT RF-link degradation** — one strong interferer destroys weak-signal detection; same anomaly, different substrate. (`hardware-compute-ladder.md`) Reused here: the saturation-at-aggregation structure is substrate-independent.
- **Composite-trust-fusion Q3** — anomalous source saturates confidence curve (the per-source weighting failure this page proposes to remove).

## Honest Open Status

Mechanism plausible and explicitly falsifiable, but the ablation / positive-control experiment (a vs b on a confabulation-baseline metric) is **only a specification** — it has not been run. This DRAFT records the analytical grounding (micro-inverted-scaling → per-evidence weighting template) as *grounded* and the empirical confirmation as *pending*. Per Jake's anti-over-build directive, no fabrication of an empirical curve; candidate Q#31 (outlier-dynamic-range threshold) is likewise empirically-undecidable this cycle and correctly not fabricated.

### Deepening Log

- 2026-09-21: DRAFT via shared-corpus analytical decomposition joining micro-inverted-scaling-corroboration-weighting.md synthesis (per-evidence vs per-source template) to confabulation-contradiction-reconciliation-baseline.md; falsifiable prediction + ablation/positive-control/refutation design grounded but unrun. Distinct from provenance-completeness-confabulation-predictor (prediction substrate) and micro-inverted-weighted-fusion-generalization (Q#32 non-arithmetic). search_library unavailable this cycle.
