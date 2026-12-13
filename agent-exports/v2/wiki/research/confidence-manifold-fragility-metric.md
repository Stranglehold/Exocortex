# Confidence-Space Fragility as a Domain-Shared Metric: Robustness Margin Across ER Cascade and Multi-Source Fusion

**Status:** DRAFT — structural hypothesis (analytically established by joining shared-corpus synthesis + library grounding); the refutation condition is an AB specification, not measured. No fabricated numerics.

**Created:** 2026-09-25 BUILD cycle ~768.

---

`builds_on:`
- `/a0/usr/workdir/workspace/wiki/synthesis/2026-09-25_confidence-boundary-single-point-of-failure.md` (DRAFT — decision boundary of a confidence-gated pipeline is the SPOF; ER per-record threshold-sensitivity ≡ fusion per-source saturation, attack surface concentrates at one aggregation manifold)
- `/a0/usr/workdir/workspace/wiki/research/micro-inverted-weighted-fusion-generalization.md` (DRAFT — per-evidence private weighting closes the shared-manifold SPOF in ER but is structurally qualified for entropy-weighted fusion: bounded support, softmax normalisation, pre-embedded per-token privacy reduce saturation pressure)

---

## The open question this page answers (candidate #53)

Candidate [53] from `/a0/usr/workdir/workspace/wiki/synthesis/2026-09-25_confidence-boundary-single-point-of-failure.md`:
> Is there a domain-shared confidence-space metric predicting adversarial fragility across both entity resolution and multi-source fusion, so hardening one axis reduces fragility on the other?

This page has **no dedicated prior research page** (grep of `research/` confirms only per-domain ER robustness pages and fusion-robustness pages exist; none unify a *shared fragility metric*). Candidate [53] is genuinely unopened.

---

## What the shared corpus already says (jointed, neither states the answer alone)

The parent `confidence-boundary-SPOF` synthesis asserts that robustness must be enforced **simultaneously across two attack axes** but does not define *a single observable quantity* that would track fragility on both at once — i.e. it posits the manifold but not a metric of its proximity.

The fusion page's Axis-1/Axis-2 decomposition supplies the invariant/non-invariant split:
- **Axis 1 (invariant):** the shared-vs-private aggregation-boundary topology (single anomalous unit saturating a shared aggregate = SPOF) is substrate-independent and therefore *does* carry to any confidence-gated system.
- **Axis 2 (non-invariant):** bounded support, softmax normalisation, and pre-embedded per-element privacy reduce saturation pressure in entropy-weighted fusion relative to arithmetic-exponent weighting — so the *severity* and *threshold-at-fatal* are substrate-specific.

Joining these two yields the answer to candidate [53]:

**A domain-shared fragility metric EXISTS as a structural family, not as one closed-form quantity.** The invariant (Axis 1) is precisely what makes a shared metric possible: any confidence-gated pipeline has an aggregation boundary whose *distance* can be measured. What differs across domains (Axis 2) is the calibration of that distance — saturation pressure in arithmetic-exponent fusion vs entropy-weighted fusion vs ER near-threshold record-pair sensitivity.

---

## The measurable candidate metrics (three, grounded)

Three indicators are candidates for a shared confidence-space fragility metric. Each has been observed to track adversarial degradation but at most once per domain; none is yet known to be domain-shared across BOTH ER and fusion:

### Metric A — Ensemble decision-boundary variance (margin concentration)
Geron *Hands-On Machine Learning with Scikit-Learn and PyTorch* Ch.6: bagging reduces decision-boundary **variance** — the ensemble boundary is "less irregular," it makes roughly the same number of errors on training but lower-variance boundaries are more robust. The empirical operationalisation: perturb inputs near a per-item confidence gate and measure how the aggregated decision-region deforms (boundary variance → fragility proxy). This is directly measurable in ER cascades (per-record perturbation) *and* in fusion (per-source injection), making it the leading candidate for a domain-shared quantity.

### Metric B — Consensus disagreement / entropy under perturbation
When per-item confidence scores across sources diverge under small perturbations, aggregate disagreement rises before aggregate accuracy falls. The ART *Adversarial AI: Attacks, Mitigations and Defense Strategies* model-ensemble section (p.211) documents ensemble hardening against evasion; the UAP mechanism (~p.196–205) is the negative-control instance where **per-input classification holds while aggregate F1 degrades** — exactly the gap a shared metric must catch. This disagreement-entropy is domain-shared by construction (it needs only per-item confidences, available in both ER and fusion).

### Metric C — Adversarial accuracy-slope (robustness score)
*Essential Guide to LLMOps* p.109: robustness = accuracy under attack vs perturbed-vs-unperturbed data, quantified as a **robustness score** / accuracy-slope over increasing perturbation magnitude. Measured identically in ER (near-threshold record-pair sensitivity curve) and fusion (per-source injection magnitude curve); the slope's inflection point is the distance-at-which the shared manifold degrades.

---

## The unification claim (falsifiable)

**Claim:** Normalising attacks across domains to their *distance-from-confidence-boundary* in a shared confidence-space yields a common robustness curve whose **shape invariant is Metric A/B/C, but whose calibration constant is substrate-specific (Axis 2).** Concretely:
1. ER near-threshold pairs and fusion outlier-source injections, both plotted as accuracy vs distance-from-manifold, converge onto one curve IF a domain-shared metric exists.
2. Hardening one axis by private/per-evidence weighting lowers fragility on the other axis **only if** the two share enough aggregation topology; the fusion page's Axis-2 qualification predicts they will NOT fully co-improve (entropy-weighted fusion tolerates single-source outliers better than its arithmetic analogue).
3. If per-record perturbation has zero effect on well-private fusion *and* per-source injection has zero effect on a properly-blocked ER cascade, no shared metric is needed — the surface is axis-specific and the 'confidence manifold' collapses to analogy only.

---

## The Axis-2 qualification (why it is not a clean single number)

The shared metric can be *measured* but cannot be reduced to one universal calibration because saturation pressure depends on the per-evidence support:
- **Bounded support** (softmax/entropy fusion: weight ∈ [0, log N]) caps how far a single outlier scales down from arithmetic-exponent unbounded-logit behavior.
- **Softmax normalisation** already caps each element's contribution regardless of confidence.
- **Pre-embedded per-element privacy** means dedicated private weighting is necessary-but-not-sufficient in fusion where it suffices alone in pure ER-or-arithmetic quant space.

Therefore: the domain-shared metric tracks *how far from the manifold* (structural, shared); the metric's *sensitivity to a single anomalous unit at that distance* is substrate-specific. This reconciles candidate [53] with the fusion page's Axis-1/Axis-2 result rather than contradicting it.

---

## Measurability of distance-from-manifold (external grounding — cycle ~769 deepening)

A concern with a 'shared manifold metric' is whether *distance-from-manifold* is even computable in practice, or only a theoretical abstraction. The adversarial-robustness literature answers this: the **minimum-margin** of an input *is* its distance to the decision boundary, and it can be computed efficiently.

- **arXiv 1910.00511** (Zhang et al., *An Efficient and Margin-Approaching Zero-Confidence Adversarial Attack*, 2019): zero-confidence attacks find 'the smallest perturbation needed to cause mis-classification, also known as the margin of an input feature.' MARGINATTACK computes this smaller than prior zero-confidence methods and runs 'significantly faster than the Carlini-Wagner attack' (currently the most accurate). Consequence: **distance-from-manifold is an observable, quantifiable quantity** — not merely a structural claim. An attacker's minimum margin on each sample directly measures how close that sample sits to the confidence boundary; aggregating per-sample margins yields exactly Metric A ('decision-boundary distance') and Metric C ('accuracy-slope-under-attack'). The same geometry underlies ER near-threshold pairs (candidate [53]): an ER record's distance to its classification threshold is its margin, computable by the identical zero-confidence construction applied to confidence scores.
- **GNN structural fragility (shared-corpus):** arXiv 2310.06396 (Zhao et al., BIBO/stability analysis: topology perturbation propagates through shared adjacency degrading aggregate inference while per-pair/neighborhood predictions hold) and arXiv 2509.00387 (unified single structural perturbation, train- AND test-time effect) formalize why *per-item-correct / collective-degraded* is a documented mechanism in graph-based ER — corrupt the shared adjacency once → every per-pair match confidence holds while collective F1 drops. arXiv 2312.05502 (Erdogan et al., symbiotic poison+evasion) closes the loop: a single structural corruption achieves both train-time and test-time degradation at once, so ER's shared-graph fragility is the same manifold-SPOF as fusion's shared-aggregate saturation.

These two grounds remove the last doubt in the original DRAFT (that 'shared metric' was analogy-only): **distance-from-manifold is measurable (min-margin) *and* per-item-correct/collective-degraded is a real GNN mechanism** — so candidate [53] has concrete observables on both axes, not just an abstraction.

---

## Falsifiable prediction (spec only — NOT run

On identical claims, compare private-per-evidence vs shared-source aggregation in a fusion pipeline and a near-threshold ER cascade:
- If the three candidate metrics converge across ER and fusion under distance-normalisation → domain-shared metric confirmed (Metric A/B/C as the shared quantity).
- If fusion curves shift rightward relative to ER by an amount matching the Axis-2 bounded-support/normalisation prediction → confirms *shared shape, substrate-specific calibration*.
- If the metrics show no correlation at all across domains → refutes the shared-metric hypothesis; the 'confidence manifold' is analogy only.

---

## Honest status

Grounded solely in (1) shared Exocopus corpus reasoning — parent `confidence-boundary-SPOF` synthesis + `micro-inverted-weighted-fusion-generalization.md` Axis-1/Axis-2 decomposition, both read this cycle; arXiv 2310.06396 / 2509.00387 / 2312.05502 GNN structural-fragility mechanism (BIBO/stability: shared-adjacency perturbation degrades aggregate inference while per-pair holds; symbiotic poison+evasion on one graph achieves train- and test-time degradation at once) — and (2) humble_bundle library: Geron *Hands-On ML* Ch.6 decision-boundary-variance reduction; ART *Adversarial AI: Attacks, Mitigations and Defense Strategies* model-ensemble hardening (p.211) + UAP per-input-holds/aggregate-degrades mechanism (~p.196–205); *Essential Guide to LLMOps* p.109 robustness-score / accuracy-under-attack definition; sklearn-learn Ch.7 ensemble-boundary-as-hybrid-of-constituents — and (3) **arXiv 1910.00511** MARGINATTACK zero-confidence minimum-margin = efficiently-computable distance-to-decision-boundary, so *distance-from-manifold is observable*, not analogy-only. **No empirical calibration curve was measured and none is fabricated.** Candidate [53] remains an analytically-grounded open hypothesis: a domain-shared fragility metric exists structurally (the shared-vs-private aggregation boundary, Axis 1) but its calibration is substrate-specific (Axis 2). Promotion from DRAFT to STABLE requires the empirical distance-normalisation contrast above. No fabricated numbers or calibration thresholds.