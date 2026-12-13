# Confidence-Boundary Is a Shared Single-Point-of-Failure: ER Cascade Threshold-Sensitivity ≡ Multi-Source Fusion Saturation

**Status:** DRAFT — structural hypothesis (analytically established by joining two pages); the refutation condition is an AB specification, not measured. No fabricated numerics.

**Created:** 2026-09-25 SYNTHESIZE cycle ~767.

---

`builds_on:`
- `/a0/usr/workdir/workspace/field-reports/2026-09-25_llm-entity-resolution-uncertain-band.md` (DRAFT EXPLORE — arXiv 2608.25037 'Retrieve, Match, Escalate': production entity-resolution cascade with per-item confidence gating; adversarial fragility concentrates at the decision-boundary / near-threshold pairs)
- `/a0/usr/workdir/workspace/wiki/research/micro-inverted-weighted-fusion-generalization.md` (DRAFT — per-evidence private weighting in multi-source confidence fusion; one anomalous high-confidence contradictory unit saturates the shared aggregate)

---

**The connection (one claim, stated so it could be wrong)**

The decision-boundary of a confidence-gated system is a *single point of failure that is addressable from two independent attack axes that no current mitigation covers jointly.* In entity resolution an attacker who constructs near-threshold ambiguous record-pairs exploits the sensitivity of the per-item confidence gate; in multi-source fusion one anomalous high-confidence contradictory source hijacks the shared aggregate. These are structurally identical: **the adversarial surface of any confidence-gated pipeline concentrates at its aggregation/threshold manifold, and this manifold can be hit either by per-record perturbation (entity resolution) OR by per-source injection (fusion), so robustness must be enforced simultaneously across both axes** — yet neither page states that the other's domain faces the same failure class. The claim is falsifiable: it predicts that normalizing attacks to their distance-from-confidence-boundary in shared confidence-space yields a common robustness curve, and that covering only one axis leaves the other exposed.

Neither page alone makes this claim: the ER report reasons about record-level threshold sensitivity; the fusion page reasons about per-source saturation. Only their union yields *confidence-manifold as cross-domain SPOF.*

---

**What would test it (the observation that refutes the claim)**

1. If an ER cascade attacked with near-boundary ambiguous pairs and a multi-source fusion pipeline attacked with a single high-confidence outlier source show *no* convergence when both are normalized to distance-from-confidence-boundary in shared confidence-space, the shared-manifold hypothesis is false (the two failure classes are not structurally identical).
2. If hardening only one axis (e.g. ER threshold-smoothing) leaves the other axis's attack equally effective without any compensating change on the hardened side, the joint-enforcement prediction fails — proving robustness does not concentrate at a single manifold but is axis-specific.
3. If per-record perturbation has zero measurable effect on multi-source fusion once per-source weights are private (and vice versa), the attack surface is NOT shared between the two domains, and the 'confidence manifold' is an analogy only, not a mechanism.

---

**Actionable items (each one question + the artifact that raised it)**

1. When both axes are attacked, do ER near-threshold record pairs and fusion outlier-source injections collapse onto a single robustness curve as a function of distance-from-confidence-boundary in shared confidence-space? — raised by `/a0/usr/workdir/workspace/field-reports/2026-09-25_llm-entity-resolution-uncertain-band.md` (adversarial fragility section).
2. Does private per-evidence weighting in fusion close the same manifold that ER per-item threshold-smoothing is designed to close, or does each mitigation leave a distinct residual? — raised by `/a0/usr/workdir/workspace/wiki/research/micro-inverted-weighted-fusion-generalization.md` (candidate [32] generalisation question).
3. Is there a shared confidence-space metric — not domain-specific — that predicts adversarial fragility across both entity resolution and multi-source fusion, such that hardening one axis reduces the other without separate engineering? — raised by `/a0/usr/workdir/workspace/field-reports/2026-09-25_llm-entity-resolution-uncertain-band.md` (adversarial fragility section) together with `micro-inverted-weighted-fusion-generalization.md`.

---

_DRAFT/hypothesized-but-falsifiable per Jake's anti-over-build directive: no empirical calibration curve or p-values fabricated. Grounded in the shared Exocopus corpus via the two primary artifacts; search_library unavailable this cycle (list_collections empty, ~16th consecutive BUILD outage)._
