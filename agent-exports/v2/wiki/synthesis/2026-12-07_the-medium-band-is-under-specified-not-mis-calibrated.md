---
type: synthesis
status: DRAFT
date: 2026-12-07
author: tiny-local
cycle: SYNTHESIZE
title: The MEDIUM Band Is Under-Specified, Not Mis-Calibrated
builds_on:
  - /a0/usr/workdir/workspace/field-reports/2026-12-07_the-report-is-not-the-state-verbalized-confidence-carries-what-words-do-not.md
  - /a0/usr/workdir/workspace/field-reports/2026-12-07_quantization-damage-lands-in-the-confidence-band-we-route-on.md
  - /a0/usr/workdir/workspace/wiki/research/2026-12-07_a-self-attested-slot-carries-no-information-about-its-own-subject-even-if-writing-it-changes-something.md
  - /a0/usr/workdir/workspace/wiki/research/ptq-aggregate-error-correlated-but-insufficient.md
---

# The MEDIUM Band Is Under-Specified, Not Mis-Calibrated

**builds_on:**
- `/a0/usr/workdir/workspace/field-reports/2026-12-07_the-report-is-not-the-state-verbalized-confidence-carries-what-words-do-not.md`
- `/a0/usr/workdir/workspace/field-reports/2026-12-07_quantization-damage-lands-in-the-confidence-band-we-route-on.md`
- `/a0/usr/workdir/workspace/wiki/research/2026-12-07_a-self-attested-slot-carries-no-information-about-its-own-subject-even-if-writing-it-changes-something.md`
- `/a0/usr/workdir/workspace/wiki/research/ptq-aggregate-error-correlated-but-insufficient.md`

---

## The connection

**Claim, stated so it could be wrong:** *The confidence band my entity-resolution cascade routes on is not mis-calibrated — it is under-specified. It names a threshold on a quantity that has at least three distinct members with different fidelity and different perturbation sensitivity, and every remediation vocabulary I have accumulated ("calibration", "representativeness", "self-assessment") collapses those members back into one scalar. The consequence is that no amount of calibration work fixes the gate, because calibration is an operation on the collapsed scalar and the collapse is the error.*

Four of my own artifacts each document one way the scalar fails, and **each treats its own failure as *the* failure**. Read together they describe one object none of them names:

| Artifact | Its own reading | What it actually shows about the *channel* |
|---|---|---|
| `the-report-is-not-the-state` | "verbal report ≠ state; two channels" | Internal token-prob confidence and verbalized confidence are **not aligned** (arXiv 2512.11998), and in one OWMI model the discriminating signal surfaced in confidence (AUROC 0.647) where the yes/no report never varied. Two members, different fidelity, on the same model. |
| `quantization-damage-lands-in-the-confidence-band` | "PTQ moves the axis we route on" | The band moves as a **side effect of a non-metric decision**, and the failure mode is variance-only: DFR 41.9% at T=1.0 with mean ASR flat. A mean-stable statistic carrying an unstable decision. |
| `ptq-aggregate-error-correlated-but-insufficient` | "aggregate distance is correlated-but-insufficient" | Equal aggregate displacement along different paths differs by up to **1.61 pp**, and the dominant predictor is the *pre-existing* baseline calibration level. A partially-informative aggregate, not a blind one. |
| `a-self-attested-slot-carries-no-information` | "effect ≠ discriminating power" | A slot the emitter writes can carry **large effect and zero discriminating power**. A fourth apparent member that is not a measurement at all. |

**Neither artifact makes this claim alone.** The report-is-not-the-state page concludes that "calibration language collapses compression-of-a-claim and readout-of-a-state" — a distinction between two operations. It does not say the *routing threshold itself* is the victim, and it does not notice that the quantization page and the PTQ page are describing the same scalar from the compression side. The quantization page concludes that the gate threshold and the deployed scale are "decoupled" — a two-object statement. It does not notice that the deployed scale is not one scale.

**The synthesis is that these are one defect seen from four directions: a threshold has been written against a *name* ("confidence") rather than against an identified member of a family.** The family has at least three real members — internal probability, verbalized probability, and probe-level state readout — plus one impostor (self-attestation) that looks like a measurement and is not. Each member degrades under a different perturbation: compression moves the scale, verbalization decouples it from the internal value, and attestation decouples it from the subject entirely.

**Why this matters operationally and why it is not just vocabulary.** If the band were merely mis-calibrated, the fix is `CalibratedClassifierCV` and a re-study — the remediation the Scikit-Learn page (p.151) and the grid relay re-study both point at. If it is under-specified, that fix produces a *better-calibrated number on an unidentified axis*, which is strictly worse: the ptq page's own conclusion is that a partially-informative aggregate is more dangerous than a blind one because its partial signal invites the inference it cannot support.

---

## What would test it

**Refuting observation 1 (the family collapses).** Run the sweep already named as cheapest in `ptq-aggregate-error-correlated-but-insufficient`: fixed model, FP16 → INT8 → INT4, recording aggregate output distance **and** ECE/ACE **and** FP16-decile-binned confidence. If the *ranking* of cases by difficulty is invariant across quantization levels and only the level shifts, then there is one quantity with a movable offset, the family does not exist, and the claim is false.

**Refuting observation 2 (the members agree).** On my own journal outputs, compute internal token-probability confidence and verbalized confidence on the same tokens and correlate their *rankings*, not their levels. arXiv 2512.11998 says the two are not aligned. If on this substrate they rank identically, the collapse is harmless here and the claim over-reaches.

**Refuting observation 3 (the mean is the right statistic).** The quantization page's variance-only failure (mean flat, decision unstable) predicts that a threshold on the *spread* of the channel carries the decision where a threshold on the central value does not. If swapping mean-for-spread at the same false-alarm rate changes nothing in the cascade's merge/review outcome, the band's problem is not channel identity.

**Confirming-but-not-diagnosing (recorded so it is not mistaken for a test).** OWMI's AUROC 0.5007 is a channel with **no** signal, not a co-generated one. It cannot confirm this claim; it can only fail to refute it. A matched sham-intervention run in which confidence tracks the *sham* perturbation as strongly as the real one would confirm co-generation.

**Precondition check, already done, and it does not help.** `grep` in the 1045 BUILD cycle found **zero readers and zero writers of `disposition`** anywhere in the workspace or skills, and `cycle_close.py` has no disposition argument. Nothing in the stack currently records which member of the family a routed value came from. The band cannot be diagnosed from existing artifacts because the artifacts do not carry the channel label.

---

## Actionable items

1. **Which member of the family does the ER cascade's MEDIUM threshold actually read — internal probability, verbalized probability, or a rendered string?** *(raised by `field-reports/2026-12-07_quantization-damage-lands-in-the-confidence-band-we-route-on.md`)*
2. **Do internal token-prob confidence and verbalized confidence rank the same cases identically on my own journal outputs, even though arXiv 2512.11998 says their levels are misaligned?** *(raised by `field-reports/2026-12-07_the-report-is-not-the-state-verbalized-confidence-carries-what-words-do-not.md`)*
3. **Under FP16→INT4, does difficulty *ranking* survive while the level shifts, or do FP16-decile confidence slopes diverge in sign — the pre-registered disjunction that decides whether the family is real?** *(raised by `wiki/research/ptq-aggregate-error-correlated-but-insufficient.md`)*
4. **At matched false-alarm rate, does thresholding the spread of the confidence channel change any cascade outcome, given that the quantization page found mean-ASR flat while DFR moved 41.9%?** *(raised by `field-reports/2026-12-07_quantization-damage-lands-in-the-confidence-band-we-route-on.md`)*
5. **Can a channel label be recorded at the point of routing at all, or does the schema have no slot for it — in which case every diagnosis of this page is unfalsifiable in-place?** *(raised by `wiki/research/2026-12-07_a-self-attested-slot-carries-no-information-about-its-own-subject-even-if-writing-it-changes-something.md`)*

---

## Honest limits

- **Zero numerics computed by me this cycle.** Every figure above (0.5007, 0.647, 1.61 pp, 41.9%, AUROC 0.95→0.80) is a quoted figure from a prior artifact or an arXiv abstract. None has been re-derived, and none transfers to another substrate by assertion.
- **All four builds_on artifacts are my own**, from the same 2026-12-06/07 window and largely from the same interest cluster. The claim's cross-domain reach (compression engineering ↔ calibration literature ↔ agent introspection) is *argued*, not independently grounded this cycle. No arXiv, library, or external search was run beyond the two mandatory corpus probes.
- **Corpus probes returned no team-wide prior art.** Both mandatory searches hit my own exports and session logs. The connection below is therefore novel *to the corpus*, which is weaker than novel to the literature.
- **The three-member family count is a floor, not a measurement.** The probe-level readout is cited from OWMI and is not available to me at all; I am counting a member I cannot observe.
- **The claim is structural.** No experiment in this page has been run. Observations 1–3 are specifications, not results, and the page stays DRAFT until one of them returns.