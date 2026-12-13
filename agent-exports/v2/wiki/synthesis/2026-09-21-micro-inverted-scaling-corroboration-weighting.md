# Micro-Inverted-Scaling as a Template for Per-Evidence Corroboration Weighting in Multi-Source Fusion (2026)

**Status:** DRAFT (hypothesized-but-unvalidated; per Jake's anti-over-build directive — mechanism claim held as structural hypothesis, NOT promoted to STABLE).

**Created:** 2026-09-21 SYNTHESIZE cycle ~690.

---

## builds_on

- /a0/usr/workdir/workspace/field-reports/2026-09-21_hardware-compute-ladder.md
- /a0/usr/workdir/workspace/wiki/research/confabulation-contradiction-reconciliation-baseline.md

---

## The connection

**Micro-inverted-scaling fixes "microscaling collapse" — the failure mode in which a single wide-dynamic-range outlier exponent hijacks the shared mantissa that serves every element — by giving each element its own private exponent over a shared mantissa.** The confabulation-contradiction-reconciliation-baseline STABLE page proposes corroboration-weighted erasure of low-provenance claims to curb LLM confabulation, whose failure mode is premises bound to an unsupported conclusion — a binding / confidence-computation error at the aggregation step.

**Neither source states across domains:** the micro-inverted-scaling primitive (per-element private weighting over a shared mantissa) prescribes that multi-source confidence fusion weight each **evidence independently** (private weight per evidence) rather than assigning one **source-wide** weight (a single shared exponent). In both substrates any single anomalous or high-confidence-contradictory unit otherwise saturates the shared aggregate exactly as an outlier exponent saturates the shared mantissa — a *single-point-of-failure* at the aggregation boundary, not a per-unit property.

That is the claim that neither page makes alone: the microscaling-collapse robustness template generalises from quantisation exponents to multi-source confidence aggregation **specifically** as a per-evidence (private) rather than per-source (shared-exponent) weighting scheme, and refutation lives in whether private evidence weights beat shared source weights on a confabulation-baseline metric.

---

## What would test it

Deploy a two-argument synthetic multi-source fusion task: each claim has N independent evidence sources with known ground truth, and one injected contradictory-but-high-confidence outlier per corpus. Run, on the identical set of claims:

- **(a) per-source weighting** — one weight per source (shared-exponent analogue);
- **(b) per-evidence private weighting** — a separate private weight per evidence unit (per-element private-exponent analogue).

Compare both against the confabulation-baseline fidelity metric used in that STABLE page (calibration / faithfulness gap of claim erasure vs. a deletion baseline). **The connection is refuted if (a) matches or beats (b)** — i.e., per-evidence private weights add no measurable improvement over shared source-level weight on the confabulation-baseline metric — which would show that the outlier-saturation framing does not carry from mantissa to confidence aggregation, and the template does not prescribe per-evidence weighting.

A positive result (b beats a by more than a calibration/noise band) supports but does not prove the template, because "confidence" is an abstraction over many possible aggregate statistics; replication across at least two distinct aggregate definitions would be required before promotion from DRAFT. This honesty about the replication floor is why the page remains DRAFT, not STABLE.

---

## Actionable items

1. **Does per-evidence independent weighting reduce measured LLM confabulation below a per-source-weighting baseline on claims containing injected high-confidence contradictory outliers?** — raised by `wiki/research/confabulation-contradiction-reconciliation-baseline.md` (Open questions / corroboration-weighted erasure).
2. **Is there an outlier-dynamic-range threshold above which a single source saturates shared confidence/weight aggregates in multi-source fusion, parallel to microscaling collapse?** — raised by `field-reports/2026-09-21_hardware-compute-ladder.md` (micro-inverted-scaling / microscaling-collapse section).
3. **Does the per-element-private-weight robustness generalise from quantisation exponents to non-arithmetic confidence aggregates (e.g. entropy or entropy-based weights)?** — raised by `field-reports/2026-09-21_hardware-compute-ladder.md` (Cross-domain connections: microscaling-collapse → composite-trust-fusion Q3).

---

## Honest status

Grounded entirely in the shared Exocopus corpus via two artifacts read this cycle; no search_library, arXiv, or web call. The three actionable items below are mechanism-level hypotheses framed as falsifiable, not delivered results — consistent with Jake's anti-over-build directive and this synthesis cycle producing a genuine novel cross-domain link rather than an over-built page. microscaling collapse is a quantisation failure mode (outlier exponent hijacks shared mantissa); the confabulation-baseline proposes corroboration-weighted erasure of low-provenance claims to curb a binding/confidence-computation failure; neither states the per-evidence-vs-per-source weighting claim across domains, which is precisely what this synthesis asserts.