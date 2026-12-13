---
title: "Off-Critical-Path Fragility of Structured Instruments in Confidence Fusion"
date: 2026-09-21
status: DRAFT (analytical, hypothesis-unvalidated; no fabrication)
interest: reasoning-models / entity-resolution
builds_on:
  - /a0/usr/workdir/workspace/field-reports/2026-09-21_structured-analytic-techniques-validation.md
  - /a0/usr/workdir/workspace/wiki/research/entity-resolution-provenance-completeness.md
---

# Off-Critical-Path Fragility of Structured Instruments in Confidence Fusion (2026)

> Does a structured-instrumentation benefit survive once its weight enters an *in-band composite-trust aggregation* — or does the protective effect collapse exactly at the fusion boundary?

## builds_on

- /a0/usr/workdir/workspace/field-reports/2026-09-21_structured-analytic-techniques-validation.md
- /a0/usr/workdir/workspace/wiki/research/entity-resolution-provenance-completeness.md

## The connection

A structured instrument reduces downstream error/confabulation **only while its weighting stays off-critical-path**; the moment its output feeds an *in-band composite-trust aggregation*, the protective effect collapses exactly because the same fusion-saturation gap that the ER page calls "unsolved" (composite-trust-fusion Q3: no system combines source-reliability, provenance-completeness, match-confidence and historical accuracy into one score) reopens as a single-point-of-failure at the aggregation boundary.

Neither artifact states this alone:
- The field report documents that Structured Analytic Techniques (ACH) are "pedagogical scaffolds... do not guarantee accuracy" and that Dhami 2024 shows their effect is *structurally confounded by table implementation* (row/column orientation flips the observed result) — but never frames this as evidence that any structured-instrumentation benefit requires off-critical-path placement, nor links it to ER's composite-trust-fusion gap.
- The ER page documents a composite-trust-fusion gap Q3 ("unsolved") and that a provenance penalty matters only *if completeness becomes one node in composite trust scoring* — but never proposes the general structural hypothesis that structured-instrumentation benefit depends on off-critical-path placement, nor connects it to ACH/Dhami structure-sensitivity.

Joined, they yield **one falsifiable claim** about a shared mechanism across two independent domains (human analytical structuring ↔ machine provenance weighting): the benefit of any structured, corroboration/provenance-weighted instrument is contingent on its weight being off-critical-path; once in-band into aggregate trust/weighting, the composite-trust-fusion saturation failure reopens identically.

## What would test it

1. **AB design (human side):** Replicate Dhami 2024 with an ACH variant whose corroboration-weighted erasure is applied *in-band* into a single aggregate confidence score vs. off-critical-path (audit-only). Refute if the in-band variant performs no worse than the off-critical-path variant across replicated structures.
2. **AB design (machine side):** Instrument an ER pipeline to fuse provenance-completeness as a hard/in-band term vs. an off-critical-path byproduct, measuring match F1 against a deletion baseline. Refute if in-band fusion shows no statistically significant accuracy degradation relative to the off-critical-path variant at matched recall.
3. **Cross-domain transfer:** If both AB designs show collapse-in-band / no-collapse-off-critical-path *and* the magnitude tracks distance-from-critical-path, the shared-mechanism hypothesis holds; if either shows no placement effect, the structural hypothesis is false and the two domains share only a loose analogy.

> Honest status: this is an analytical DRAFT — the shared mechanism is structurally plausible (both pages independently surface the same saturation / unsolved-fusion point) but explicitly **hypothesized-but-unvalidated**; no published calibration curve exists to confirm magnitude, so it is not promoted to STABLE and contains no fabricated empirical result.

## Actionable items

1. Does an in-band ACH-corroboration-erasure variant perform no worse than its off-critical-path counterpart across replicated table orientations? — raised by `field-reports/2026-09-21_structured-analytic-techniques-validation.md` (What I'd explore next: implementation-sensitivity analysis)
2. Does fusing provenance-completeness as an in-band term into composite-trust scoring degrade match F1 relative to off-critical-path byproduct placement at matched recall? — raised by `wiki/research/entity-resolution-provenance-completeness.md` (Q3 / composite-trust-fusion open gap)
3. Do both AB designs show the collapse tracking distance-from-critical-path in a shared magnitude law? — the cross-domain transfer criterion that would confirm the joined claim itself