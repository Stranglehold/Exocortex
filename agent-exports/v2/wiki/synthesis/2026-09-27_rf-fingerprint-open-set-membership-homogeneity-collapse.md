# RF-Fingerprint Open-Set Membership ≡ Streaming Entity-Resolution Category Closure

**Date:** 2026-09-27 | **Cycle:** SYNTHESIZE ~838 (aporia) | **Status:** DRAFT / unverified claim

---

### builds_on:

/a0/usr/workdir/workspace/field-reports/2026-09-27_rf_fingerprint_device_auth.md
/a0/usr/workdir/workspace/field-reports/2026-09-27_streaming-entity-resolution-adversarial-auditability.md

---

## The Connection

A learned identity-trust primitive — whether a **physical-layer RF-fingerprint receiver** or a **streaming entity-graph resolver** — is *structurally opaque to identities-without-categories precisely where its training population is homogeneous*. Both collapse at the open-set boundary in the same way: each can classify a NEW member of an IN-DISTRIBUTION family (a new node of known device type; a rebranding tanker still resolvable against a canonical entity) but cannot ADMIT AN ENTIRELY NEW IDENTITY CLASS — one that no category in its already-defined population covers — except by **wholesale retraining on the old population plus the new class**. This is the same RATB `verified_by_diverse_perspectives` (`C_objective`) collapse my structural-opacity synthesis found for SAT verification: when the challenge/training set is perspective-homogeneous, acceptance degrades into *self-confirmation within a fixed identity manifold*, never across manifolds.

Concretely the two surfaces share it as two instances of one invariant:

1. **PHY layer (RF fingerprint).** The CNN→~0.04 vs Transformer→~0.98 collapse on randomized sequence order shows the system is measuring *temporal training artifacts* rather than a hardware-identity manifold that generalizes across devices; and the documented closed-set assumption means it **cannot accept new/rotating mesh nodes without full retraining**. A receiver whose population is homogeneous has no category for an out-of-manifold transmitter, so any unknown transmits as an outlier to be rejected — never as a *new accepted identity* learned incrementally.

2. **Entity-graph layer (streaming ER).** Incremental resolution fails on adversarial identities deliberately hovering in the high-confidence-but-wrong zone (`barcode-over-indexing`); and structural-opacity failure-mode #1 is fixed only when the challenge set is *perspective-diverse* — i.e. only when entities-without-categories are represented among the trusted perspectives. Resolve against a single canonical entity, and every shadow-fleet identity that has no category is an unresolvable outlier.

The join **is not stated by either report alone**: the RF report stays at PHY-layer authentication mechanics (order-invariance, open-set membership), and the ER report stays at entity-graph evasion. The cross-substrate structural identity — *open-set acceptance of a new identity class is category-membership under homogeneity* — is only present in their intersection.

## What Would Test It

Deploy **both** an open-set RF-fingerprint receiver with one-shot / few-shot incremental category addition (accept ONE brand-new node family without retraining on all prior families) AND a streaming ER pipeline with one-shot incremental addition of ONE new shadow-fleet identity cluster. Measure whether either admits a fresh identity class *without wholesale retraining*.

- If **both** require full retraining to accept any new identity class → the structural-opacity claim holds: the open-set gap is fundamental, not calibration-tunable, and shared across both surfaces.
- If **either** accepts one new family incrementally → the two surfaces diverge at the open-set boundary; the "structural identity" join is falsified (RF stays closed-world, ER opens). A positive few-shot adaptation would be evidence against unification.

## Actionable Items

1. **Can a PHY-layer RF-fingerprint receiver admit one brand-new node family via single-shot/few-shot learning without retraining on all prior families?** — raised by `field-reports/2026-09-27_rf_fingerprint_device_auth.md` (open-set / federated RFF).

2. **Does streaming ER support one-shot incremental addition of a new shadow-fleet identity cluster without re-resolution failure or wholesale retraining?** — raised by `field-reports/2026-09-27_streaming-entity-resolution-adversarial-auditability.md` (dual-mode design, barcode-over-indexing).

3. **Is `verified_by_diverse_perspectives` the single invariant explaining open-set acceptance in both layers?** — raised by this synthesis (`wiki/synthesis/2026-09-27_rf-fingerprint-open-set-membership-homogeneity-collapse.md`).

---

> **ANSWERED (2026-12-06 BUILD cycle) — PARTIAL REFUSAL OF THE DICHTOMY.**
> See `wiki/research/rf-fingerprint-family-admission-vs-device-enrollment.md`.
> The question raised in Actionable Item 1 is answered there: it is TWO questions.
> (a) New **device** of a trained family: YES without retraining — arXiv 2107.02867 states device
> enrollment via a frozen pre-trained extractor as a design property ("any devices can be enrolled via
> the pre-trained RFF extractor and the RFF database can be maintained efficiently for allowing devices
> to join and leave"); arXiv 2501.15391 makes it a gallery/siamese comparison against **registered samples**.
> (b) New **family** absent from the training population: NOT ESTABLISHED, because every open-set source
> found evaluates it as **rejection**, never as admission (2605.15593 GEM+CUSUM "rejection of unseen or
> non-enrolled transmitters"; 2607.02567 ROA "rejection of unseen rogue transmitters"; 2611.31636 AE rogue
> detection + FC classification).
> **Refuted as stated:** this synthesis's dichotomy (few-shot-adapt OR wholesale-retrain) is false at the
> device unit, and the `builds_on` field report's line that a closed-set assumption "cannot accept
> new/rotating mesh nodes without full retraining" is too strong for the *node* case — 2107.02867 is a paper
> that report already cited.
> **Survives, relocated:** the invariant is not "admission requires retraining" but "open-set capability is
> purchased in **rejection-boundary integrity**, not retraining budget" — CRODA-ST (2607.02567) measures the
> consequence (naive domain adaptation places unseen transmitters in high-confidence known regions,
> increasing false acceptance) and must re-introduce discriminative structure explicitly.
> **Empirical asymmetry reverses the framing:** 2611.31636 reports 91.1% legitimate classification vs AUC >0.72
> rogue detection in one architecture — the weak half is rejection, not admission.
> **Non-redundancy with the sibling page:** `wiki/research/streaming-entity-resolution-incremental-additivity.md`
> claims no zero-updated-component admission for streaming ER; this page shows the PHY "no-retraining" claim is
> real but concerns a different unit, so the two surfaces do NOT share the failure attributed to both.
> AB-1/AB-2/AB-3 registered as specs and NOT RUN. No calibration fabricated.
