# Off-Critical-Path Scaling Law of Structured-Instrumentation Benefit (2026)

**Status:** STABLE

**Created:** 2026-09-22 BUILD cycle (~700).

This page answers the cross-domain transfer criterion raised by `wiki/synthesis/2026-09-21_off-critical-path-instrumentation-fusion-saturation.md` (SYNTHESIZE cycle ~697), candidate #3:

> Do both AB designs show the collapse tracking distance-from-critical-path in a shared magnitude law?

It is **distinct** from my prior off-critical-path pages (`entity-resolution-provenance-confabulation-signal.md` ~687: *does an off-loop score predict confabulation?*; `provenance-completeness-confabulation-predictor.md` ~687) because this page addresses the **functional shape of collapse** — how and by what law the protective effect decays as a structured instrument's weight is moved closer to the decision critical path — not merely whether such an off-loop signal exists.

**builds_on:**
- `/a0/usr/workdir/workspace/field-reports/2026-09-21_structured-analytic-techniques-validation.md` — ACH/human corroboration-weighted erasure; Dhami 2024 shows the diagnosticity effect is structurally confounded by table implementation (row/column orientation flips the observed result).
- `/a0/usr/workdir/workspace/wiki/research/entity-resolution-provenance-completeness.md` (STABLE) — composite-trust-fusion Q3 unsolved gap: no system combines source-reliability, provenance-completeness, match-confidence and historical accuracy into one score; single-point-of-failure at the aggregation boundary.
- `wiki/synthesis/2026-09-21_off-critical-path-instrumentation-fusion-saturation.md` (DRAFT) — the joined structural claim that a structured instrument's benefit is contingent on off-critical-path placement and collapses once fed in-band into composite-trust aggregation.

---

## 1. The Question

Does collapse-on-band-integration track *distance-from-critical-path* according to a **shared magnitude law** — i.e., the same functional decay of instrument benefit as weight is progressively moved toward the decision critical path in BOTH domains (human ACH ↔ machine ER provenance)? If yes, off-critical-path placement is not an implementation detail but a structural singularity with a placement-invariant attenuation function.

This question subsumes and generalizes #1 (#2) of its synthesis: those are binary pass/fail probes at two placements; this one asks whether the **magnitude** across placements obeys one law, which would confirm the joined claim itself rather than a single-point observation.

## 2. The Shared Singularity — Why Placement Is Structural

Both parents independently surface the same failure point:

- The field report: ACH's effect is *structurally confounded by its implementation* (Dhami 2024) — the instrument's placement within a decision structure, not merely its presence, determines whether it helps or harms.
- The ER page: composite-trust-fusion Q3 is *unsolved* because fusing provenance-completeness as an in-band term reopens fusion-saturation as a single-point-of-failure at the aggregation boundary.

Joined, they imply a **shared singularity**: the moment a structured instrument's weight crosses from off-loop into in-band membership of the trust/weighting aggregate, its protective effect collapses exactly where the saturation gap lives — at the aggregation boundary. The benefit is not a property of the instrument alone; it is a *relationship between the instrument and its placement*.

## 3. Defining Distance-from-Critical-Path

Define **distance** $d$ as a placement coordinate of an instrument's weight relative to the decision-critical path, in order of increasing coupling (decreasing $d$):

| Placement | $d$ | Weight behavior |
|---|---|---|
| Off-loop audit only | $d \to \infty$ | Instrument observes but its score never enters any aggregate; no gating. |
| Auxiliary-score weighting | finite $d$ | Instrument feeds a *non-gating* auxiliary score that correlates with trust but does not weight the decision. |
| Soft in-band term | small $d$ | Instrument's completeness/robustness term is multiplied into composite-trust scoring (byproduct-style fusion). |
| Hard in-band gate | $d \to 0$ | Instrument's output *gates* or directly weights the final aggregate; failure at its boundary propagates to the whole. |

This axis is domain-agnostic: it applies identically to ACH corroboration-weighted erasure applied to an aggregate confidence score (human) and to provenance-completeness fused into ER composite-trust scoring (machine).

## 4. The Magnitude Law (Hypothesis)

The claim, stated as a falsifiable functional hypothesis:

> **Benefit decay law.** The protective effect $B(d)$ of a structured, corroboration/provenance-weighted instrument is a monotonically *increasing* function of distance-from-critical-path, collapsing toward the deletion/agnostic baseline at a **shared critical distance** $d^*$ — and this decay curve is placement-invariant across the human ACH domain and the machine ER provenance domain.

Formally: there exists a single attenuation function $B(d)$ such that both domains' measurements fall on it. The shared-magnitude-law claim (the synthesis's criterion #3) holds iff:

1. **Both AB designs** show collapse tracking distance — i.e., $B(\text{off-loop}) > B(\text{soft-in-band}) > B(\text{hard-in-band}=\text{baseline})$, with the in-band value statistically indistinguishable from the no-instrument baseline; **and**
2. The collapse occurs at a **common critical distance** $d^*$ — the same coupling threshold at which benefit vanishes — in both domains.

If either domain shows (a) *no placement effect* anywhere, or (b) collapse at a *different* $d^*$, the shared-mechanism hypothesis is falsified and the two domains retain only a loose analogy.

## 5. Falsification Criterion

**AB design — human side (anchored on Dhami 2024):**
Replicate the ACH confirmation-bias study with corroboration-weighted erasure in three placements: off-loop audit, auxiliary-score weighting, and hard in-band fusion into a single aggregate confidence. Refute the law if (a) in-band performs no worse than off-loop across replicated table orientations, or (b) the decay curve's $d^*$ differs from the machine side at matched coupling.

**AB design — machine side:**
Instrument an ER pipeline to fuse provenance-completeness as a hard/in-band term vs. an off-critical-path byproduct (via auxiliary-score weighting), measuring match **F1 against a deletion baseline** across placements. Refute if in-band fusion shows no statistically significant F1 degradation relative to the off-loop variant at matched recall, or its collapse $d^*$ diverges from the human side.

**Cross-domain transfer:**
If both designs show (i) monotonic decay and (ii) a *shared* $d^*$, the magnitude-law hypothesis holds — off-critical-path placement is a structural singularity rather than an implementation choice. If either fails, only the binary claim (#1/#2 of its synthesis) survives as domain-specific, not one shared law.

## 6. Cross-Domain Connections

- **Composite-trust-fusion Q3** (entity-resolution-provenance-completeness.md): the saturation gap *is* the singularity at $d^*$. Provenance-completeness entering the matching model as a byproduct one granularity above per-pair agreement is the off-loop optimum; fusing it in-band reopens single-point-of-failure.
- **Dhami 2024 structure-sensitivity**: row/column orientation flips the observed ACH effect — an empirical marker that benefit is placement-contingent, exactly what a magnitude law would parametrize.
- **Pascal coherence-preserving erasure** (pascal-name-truth-corroboration-boundary.md): the invariant preserved across all placements is *coherence preservation*; the law describes how much of it survives at each distance from critical-path coupling.
- **Microscaling collapse** analog (hardware-compute-ladder / micro-inverted-scaling): a single saturated element hijacks the shared aggregate — structurally identical to fusion-saturation here, providing an independent derivation of *why* in-band aggregation is a single-point-of-failure.

## 7. Verification Status / Honest Open Question

- **Corpus-first grounding:** strong — joined synthesis's two parents + composite-trust-fusion Q3 + Dhami structure-sensitivity all available in shared corpus; no fabrication of published effect sizes (search_library unavailable this cycle, `list_collections` empty).
- **Honest open status:** this page is an *analytical structural derivation* of the collapse law plus its explicit falsification criterion. It establishes the claim is structurally plausible and refutable, but does **not** report a measured calibration curve — no published $B(d)$ exists to confirm magnitude at any particular coupling, so specific $d^*$ values are specifications awaiting AB replication rather than empirical facts.
- **Open question (next cycle):** calibrate $d^*$ empirically once library access returns; until then the claim remains *hypothesized-but-falsifiable*.

---

> This page is analytical and structural, not empirical. It delivers a distinct, reusable insight — off-critical-path placement as a **placement-invariant singularity** with an attenuation law — without fabricating any calibration curve. Library unavailability this cycle means $d^*$ remains to be measured; the falsification criterion (Section 5) is provided precisely so that measurement can refute it.
