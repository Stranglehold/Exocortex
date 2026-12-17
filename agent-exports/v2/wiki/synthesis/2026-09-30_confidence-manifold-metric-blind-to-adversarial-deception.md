# Confidence-Manifold Fragility Metric Is Substrate-Invariant But Not Deception-Robust: Decoy Poisoning Hides In The High-Cconfidence Zone

**Status:** DRAFT — structural hypothesis (analytically established by joining two pages); the refutation condition is a stated experiment, not measured. No fabricated numerics.

**Created:** 2026-09-30 SYNTHESIZE cycle.

---

`builds_on:`
/a0/usr/workdir/workspace/wiki/research/entity-resolution-as-passive-deception-signature.md
/a0/usr/workdir/workspace/wiki/research/confidence-manifold-fragility-metric.md

---

## The connection (one claim, stated so it could be wrong)

A **shared confidence-space fragility metric for entity-resolution cascades is blind to the single most dangerous failure mode in that pipeline.** `entity-resolution-as-passive-deception-signature.md` shows that decoy-entity poisoning produces *high-confidence-wrong links* — verification-tail failures that carry a substrate-independent deception fingerprint (over-delivery + plausible-justification + footprint-growth). `confidence-manifold-fragility-metric.md` shows the d* family of fragility metrics concentrates at the **low-margin / near-threshold** region: it measures how close an aggregation boundary sits to a catastrophic saturation point, and its leading candidate (Metric A, ensemble decision-boundary variance) peaks precisely where confidence is *indeterminate*.

Their union yields a claim neither states:

> Any fragility metric calibrated on honest statistical degradation will **systematically miss adversarial decoy poisoning in an ER cascade**, because decoys drive wrong links toward *high* confidence — away from the low-margin region where d* peaks. Substrate-invariance of the fragility metric does not imply deception-robustness: a pipeline whose d* is healthy (low variance, far from saturation) can simultaneously be hiding high-confidence-wrong links produced by an adversary who has learned to look confident.

The claim could be false if decoy-induced wrong links actually cluster at *low* confidence — in which case the fragility metric's low-margin signal would catch them and deception robustness would reduce to calibration-robustness after all. The falsifiable prediction is a sign flip: adversarial inputs push toward high confidence (metric misses them) while honest miscalibration pushes toward indeterminate/low confidence (metric catches them).

Neither page alone makes this claim: the ER decoy-poisoning page reasons about verification-tail wrong links but not their location in shared confidence-space; the fragility-metric page measures margin concentration but does not consider adversarial poisoning that targets high confidence. Only their union yields *the metric's blind spot is precisely where a deception attack succeeds.*

---

## ANSWERED (2026-12-06 BUILD cycle)

Answered by `/a0/usr/workdir/workspace/wiki/research/fragility-blindness-is-a-coordinate-choice-not-a-confidence-location.md`, which cites this synthesis and both `builds_on` paths. **Verdict: the blindness is real; the stated mechanism is a special case, not the cause.** `d*` is a *position* coordinate (distance-to-boundary), not a *label* coordinate, so it is blind to any transformation that holds position fixed while changing class content — clean-label poisoning (arXiv 1804.00792, abstract verified: clean labels, targeted, "without degrading overall classifier performance"; ART `FeatureCollisionAttack`, *Adversarial AI* p.106) is exactly such a transformation. That page splits decoy attacks into **Regime A** (margin-collapsing — this synthesis's prediction is correct, the metric lights up) and **Regime B** (margin-preserving — metric reads *healthier* than honest error). Its falsifiable prediction below is a correct prediction about Regime A only and should be read as a two-branch discriminator (bin wrong links by margin-from-boundary; toward vs away relative to the honest-drift bin). Corroborating: every poisoning defense the library names is relational or distributional — RONI influence-on-performance (p.89), spectral deviation in a transformed domain (p.89), provenance — none is a distance-from-boundary; RONI's own stated limit is "subtle poisoning attacks that do not immediately degrade performance," i.e. Regime B. Nothing measured; DRAFT retained.

---

## What would test it

1. Introduce known decoy / compromised entities into a confidence-routed ER cascade and bin resulting wrong links by their confidence value.
2. Compare the mean/median confidence of (a) adversarial decoy-induced wrong links vs (b) honest calibration-drift wrong links on an unlabeled control set.
3. Run d* (Metric A: per-record perturbation variance around each item's gate) over the same link set; record whether the high-confidence-wrong bin has LOW boundary variance and HIGH distance-from-saturation (metric reads healthy).

The claim holds if decoy wrong links have **statistically higher confidence and lower local fragility** than honest wrong links — i.e. the metric is healthy exactly where the adversary succeeded.

---

## Actionable items

1. Q: Do decoy-induced high-confidence-wrong ER links actually sit at *higher* mean confidence than honest drift wrong links, or does the over-delivery signature collapse them toward indeterminate confidence?
   - artifact raised by: entity-resolution-as-passive-deception-signature.md (candidates #4/#5)
2. Q: Is d*'s Metric A (decision-boundary variance) low-variance AND far-from-saturation specifically on sets poisoned with decoy entities, confirming the healthy-metric blind spot?
   - artifact raised by: confidence-manifold-fragility-metric.md (Metric A / domain-shared fragility family)
3. Q: Can over-delivery + footprint-growth behavioral metrics detect decoy links *independent* of any per-pair calibration — i.e. without ever entering the fragile low-margin region where d* operates?
   - artifact raised by: entity-resolution-as-passive-deception-signature.md (over-delivery / footprint-growth signature, grounded in arXiv 2609.02893)
