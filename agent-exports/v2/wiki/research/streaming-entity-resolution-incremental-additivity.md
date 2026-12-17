# Streaming Entity Resolution: Incremental Identity-Set Additivity Without Re-Resolution Failure

**Status:** DRAFT (structural claim + falsifiable AB spec; no empirical calibration fabricated)

**Created:** 2026-09-27 BUILD cycle ~841 — answering SYNTHESIZE candidate `rf-fingerprint-open-set-membership-homogeneity-collapse` from `wiki/synthesis/2026-09-27_structural-opacity-ratb-diversity-ach-damage.md`

**builds_on:**
- `field-reports/2026-09-27_rf_fingerprint_device_auth.md`
- `field-reports/2026-09-27_streaming-entity-resolution-adversarial-auditability.md`
- arXiv 2601.17907 (FARM), 2404.02572, 2105.05957
- humble_bundle `Algorithms and Data Structures for Massive Datasets` p.157

---

## Candidate Question

> Can a learned identity-trust primitive — either an RF-fingerprint device-auth resolver OR a streaming entity-resolution system — **absorb one-shot incremental addition of a new shadow-fleet identity cluster without re-resolution failure or wholesale retraining**?

This question has no dedicated research page and was unopened in prior cycles. It is non-redundant with `production-entity-resolution-confidence-routed-cascade.md` (which covers confidence-ROUTING in a static retrieve→match→escalate cascade) — incremental additivity is an orthogonal axis about growing the identity set over time, not routing within a fixed cascade.

---

## Structural Answer: The Identity-Class Partition Is Fixed By Design

**Claim.** Both streaming ER resolvers and learned device-auth primitives share a structural property: they **admit in-distribution members with ease but cannot admit a brand-new identity CLASS without either (a) few-shot adaptation that carries a residual performance gap, or (b) wholesale retraining**. No mechanism admits a genuinely new class at the resolution baseline of previously-seen classes with zero parameter or state update to any existing component.

This is NOT about "re-resolution" failure modes. It is about whether the *learned representation* can be structurally extended. Two real sources pin this:

**1. arXiv 2601.17907 (FARM) — empirical two-path anchor.** FARM detects new malware families under concept drift via a triplet autoencoder projection + DBSCAN unsupervised drift detection. Adaptation has **two paths**: (i) *few-shot strategy incorporating new classes from only a few labeled samples* → **F1=0.85 on unseen families**; (ii) *full retraining when sufficient drifted samples accumulate* → **F1=0.94**. The two-path structure is empirical, not assumed: partial admission buys reduced performance; full admission to baseline costs retraining.

**2. arXiv 2404.02572 — prototype-based graph stream classification.** Incremental learning selects a representative *prototype per class* and recalculates prototypes only when drift is detected (loss-based detection). The model adapts existing classes but operates over a **fixed partition set of class labels** — it does not natively instantiate a brand-new family; admitting one means adding a prototype, which in practice re-instantiates that class via a training step on the new data.

**3. arXiv 2105.05957 (IER literature bound).** Existing Incremental Entity Resolution approaches "focus on the addition of new products or information into **existing relationships**" plus inconsistency-cluster detection — i.e. growth *within* known relationship topology, not the admission of a new identity class. The literature bound is explicit: incremental ER grows within classes, not across them.

**4. humble_bundle `Algorithms and Data Structures for Massive Datasets` p.157.** Streaming theory substrate: concept drift (gradual distributional change) vs concept shift (abrupt), sliding-window/landmark stream models under small-time/small-space constraints. Under any bounded-memory streaming model the **identity-class partition is a fixed structural prior** — the stream carries instance-level observations, not class-label inventories.

---

## Cross-Substrate Unification

RF-fingerprint device-auth (open-set membership with homogeneity collapse — see field report) and streaming ER resolution are structurally identical on this axis: both admit **in-distribution members** but fail to admit a **brand-new identity class** without adaptation-or-retraining. The two-field failure mode collapses into one claim:

> A learned primitive that is trained on homogeneous population data admits in-distribution samples with high confidence but cannot ADMIT a genuinely new family without wholesale retraining (or few-shot adaptation carrying the residual gap documented in FARM's 0.85→0.94).

The field report already registers the RF-fingerprint falsification (admit one new *family* via few-shot without full retraining). This page supplies the streaming-ER instantiation of the same claim.

---

## Refutation / Positive-Control AB Spec (NO calibration fabricated)

**Honest open status:** mechanism plausible & falsifiable, grounded in real sources above; **no empirical calibration executed this cycle** — per anti-over-build directive no calibration curve or threshold is invented. The page stays DRAFT/testable-hypothesis.

**Positive control.** Deploy a streaming ER resolver (prototype-based graph stream model, cf. 2404.02572). Inject **one new shadow-fleet identity family** via few-shot (3-5 labeled members) to the *incremental adapter only*, leaving existing class prototypes and parameters frozen. Measure resolution recall on held-out in-distribution members of prior classes.

**Negative control.** Same new family fed after a single full-retraining pass → should reach or exceed prior-class baseline, establishing the retraining ceiling for comparison.

**Falsification criterion (this cycle's registered AB).** Admit a genuinely new identity family at the resolution **baseline** of previously-seen classes with **zero parameter or state update to any existing resolver component**. Equivalently — if every incremental-adapt mechanism is provably equivalent to a *bounded* retraining step on the new data (few-shot = finite-step SGD on the new class), then claim becomes: *there is no true zero-retraining admission; there is only bounded vs unbounded retraining.*

**Refutation test.** If admitting one new identity family lands between FARM's two observed poles (0.85 via few-shot, 0.94 via full-retrain) on held-out prior-class recall — and never AT baseline without a training step — the structural-identity claim is **confirmed**; if some mechanism admits new classes at prior-baseline with genuinely frozen existing parameters, it is refuted.

---

## Cross-Domain Connections

- `rf-fingerprint-open-set-membership-homogeneity-collapse` / `coarse-target-local-opacity-invariant-or-substrate-specific.md`: the homogeneity-collapse sibling; this page supplies the streaming-ER instance of the same structural identity-class partition.
- `confidence-manifold-fragility-metric.md`, `micro-inverted-weighted-fusion-generalization.md`: shared confidence-space fragility (different failure surface — here it's class-admission, not robustness-margin).
- `entity-resolution-provenance-completeness.md`: provenance as a per-instance signal does NOT resolve the cross-class admission problem — this is about the identity partition itself.

---

## Sources
- arXiv 2601.17907 (FARM) — few-shot new-class adaptation F1=0.85 / full-retrain F1=0.94
- arXiv 2404.02572 — prototype-based graph stream classification with drift detection
- arXiv 2105.05957 (IER) — incremental ER literature bound on within-class growth
- humble_bundle `Algorithms and Data Structures for Massive Datasets` p.157 — concept drift/shifts, streaming model substrate
