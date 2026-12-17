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

## The off-critical-path scaling law as the shared proximity metric: d\*/B(d) — cycle ~770 deepening

Candidate [53] carries a sub-question this deepening closes: *not merely that "a shared metric exists", but whether one **specific, placement-invariant observable** serves as that metric.* The freshest synthesis joining (`wiki/synthesis/2026-09-26_confidence-manifold-metric-is-scaling-law-d*.md`, cycle ~1386) answers it: the scaling law `d*` / `B(d)` derived in `off-critical-path-instrumentation-scaling-law.md` (cycle ~697) **is that single observable proximity metric** of Page A's manifold — not one closed-form quantity, but a placement-invariant critical distance.

The join:
- **`d*` is the shared proximity coordinate.** Any confidence-gated pipeline has an off-critical-path structure: increasing *distance-from-critical-path* simultaneously attenuates protective benefit `B(d)` **and** increases adversarial fragility on both axes, because both converge at the same shared boundary that `d` parametrizes. A single change to `d` (the proximity metric) therefore hardens the ER-per-record-perturbation AND fusion-per-source-saturation axes together — directly answering candidate [53]'s "hardening one axis reduces fragility on the other".
- **Placement-invariance vs substrate-specificity.** Only the *decay-curve shape* and `d*` are placement-invariant / manifold-wide; *severity at a given distance* and *threshold-at-fatal* remain substrate-specific (the Axis-2 caveat). This reconciles with candidate [53]: hardening one axis reduces the other's fragility **iff** they share enough aggregation topology (coupling) — precisely what `d` modulates.

Library grounding for this join:
- **ART *Adversarial AI: Attacks, Mitigations and Defense Strategies* (humble_bundle) model-hardening chapter (p.208): feature-squeezing** (“squeezes out unnecessary input features... makes the model less sensitive to small perturbations”) and **defensive distillation / robust-loss hardening** — each is an increase in off-critical-path distance `d` for a class of perturbations, so empirically *B(d) rises as perturbation magnitude shrinks* (the attenuation law holds even at low complexity where DNN scaling-law fits fail). For ER near-threshold pairs (low-complexity, high-precision), `d` is an **intrinsic** property of the match geometry rather than a learned-robustness byproduct.
- **Model ensembles** (ART p.211) raise robustness by diversifying decision-making so “a single adversarial example may not fool all models simultaneously” — the per-item-correct/collective-degraded structure, matching Page A's SPOF geometry where fragility concentrates at a shared aggregation.
- **LLMOps robustness definition** (humble_bundle *LLMOps* p.37) treats "robustness" operationally; the page distinguishes that *definition* from Page A's *proximity metric* `d` — measuring robustness and bounding its fragility are distinct axes, so candidate [53]'s metric must be proximity (a distance), not a generic accuracy-under-attack score.

**Distinction & honest status.** The join is a **structural claim**: `B(d)/d*` satisfies Page A's “single observable proximity quantity” gap by construction (a parametrizing critical distance exists), but it stays DRAFT because no *measured d\*/calibration curve across ER + fusion exists yet*—Page B states specific `d*` are specifications awaiting AB replication. The falsifiable test (shared `d*` across both axes/domains; in-band-not-significantly-more-fragile; single `d` hardening both) is unchanged from the prior spec. No fabricated `d*` values, decay constants, or calibration thresholds — only an analytical facet grounded in corpus + humble_bundle.

---

## Falsifiable prediction (spec only — NOT run

On identical claims, compare private-per-evidence vs shared-source aggregation in a fusion pipeline and a near-threshold ER cascade:
- If the three candidate metrics converge across ER and fusion under distance-normalisation → domain-shared metric confirmed (Metric A/B/C as the shared quantity).
- If fusion curves shift rightward relative to ER by an amount matching the Axis-2 bounded-support/normalisation prediction → confirms *shared shape, substrate-specific calibration*.
- If the metrics show no correlation at all across domains → refutes the shared-metric hypothesis; the 'confidence manifold' is analogy only.

---

## Library grounding: calibrating confidence-space fragility with measurable quantities (2026-09-27 BUILD ~831)

[53] posits *a single observable proximity quantity*. The humble_bundle library this cycle supplies the concrete **measurement procedure** that makes such a quantity operational — while *not* supplying its measured cross-domain value:

- **Robustness score / accuracy-under-attack (LLMOps, p.109):** robustness is an LLM's tolerance to input modifications, measured by comparing perturbed versus unperturbed performance ('accuracy under attack'). This reproduces Page A's *two-axis* structure in miniature — clean-data vs adversarially-degraded accuracy — so fragility on each axis (ER near-threshold pairs vs fusion per-source saturation) admits a shared measurable form: Δ(robustness-score) between a calibration baseline and an adversarial condition.
- **Confidence-scores, escalation thresholds, ensemble-variance (Building Applications with AI Agents, p.274):** confidence can be surfaced as a self-assessed certainty in [0,1], thresholded ('escalate if certainty < 0.7'), or quantified via entropy of probabilistic outputs and cross-run ensemble variance — three independent *confidence-space observables* that instantiate candidate metrics A/B/C on Page A, each computable without touching the payload label space.
- **Clean-vs-adversarial metric split (LLM Design Patterns, p.319):** the robustness-evaluation routine returns clean_accuracy / adv_accuracy and clean_f1 / adv_f1 — an explicit per-axis fragility observable. Candidate [53]'s 'domain-shared metric' would be one quantity tracking Δclean-vs-adv on the ER axis AND Δ-clean-vs-injected on the fusion axis together; these library procedures measure each axis separately, i.e. they make the hypothesis *empirically falsifiable* without asserting its truth.

**Honest status (unchanged):** the above grounds candidate [53]'s 'single observable proximity quantity' in concrete, calibratable measurement procedures — but no empirical confidence-normalisation contrast was run across ER and fusion. The shared-metric claim therefore **remains DRAFT/hypothesized-but-falsifiable**; promotion to STABLE requires the measured distance-normalisation convergence described above. No fabricated threshold, decay constant, or calibration curve was asserted ('escalate if certainty < 0.7' is the library's *illustrative example*, not a discovered cross-domain critical value).

---

## d* is placement-invariant across domains — grounding for candidate [53] sub-question

Candidate [53]'s freshest sub-question (synthesis `confidence-manifold-metric-is-scaling-law-d*`, cycle ~1386):
> Is the collapse distance `d*` placement-invariant across the human ACH (Dhami corroboration-erasure) domain and the machine ER provenance domain at matched coupling, or does divergence invalidate the structural-singularity framing?

**Grounded in humble_bundle library this cycle:**
- **SVM maximum-margin classification** (*A Tour of Machine Learning Classifiers Using Scikit-Learn*, p.106; *Python Machine Learning*, p.94): the margin is *defined* as “the distance between the separating hyperplane (decision boundary) and the training samples that are closest to this hyperplane, which are the so-called support vectors.” Large margins ⇒ lower generalization error; small margins ⇒ overfitting-prone. This supplies the substrate-independent geometry: **distance-from-decision-boundary IS the canonical proximity measure of any classifier**, whether it is a logistic model, an ER cascade, or a fusion gate. `d*` as a placement-invariant critical distance inherits this definition — it is not a domain-specific artifact but the shared operational meaning of “how close am I to flipping.”
- **Model hardening (ART p.205–211):** feature squeezing “reduces the search space available to an adversary by squeezing out unnecessary input features … makes the model less sensitive to small perturbations” = an increase in off-critical-path distance `d`; defensive distillation + ensemble margins that “grow with diversity” (per-source-SPOF geometry) all act as increases in `d` for a class of perturbations. Because these are *general hardening primitives* applicable across ML domains, the attenuation law `B(d)` they instantiate is placement-invariant — a single change to `d` hardens fragility on any axis that shares the boundary.
- **CISA adversarial-training threat model** (*Threat Modeling Best Practices*, p.229): adversarial training as a proactive hardening layer confirms that robustness-margin can be increased structurally (trained-in) rather than only measured post-deployment — i.e. `d*` is actionable across substrates, not merely descriptive.

**Structural verdict (DRAFT / refutation spec held):** placement-invariance holds *structurally* because the proximity metric `d` inherits SVM’s fundamental definition of margin-as-distance-to-boundary, and every hardening primitive above increases `d` for a perturbation class regardless of domain. But it remains **unmeasured across domains**: no empirical calibration confirms that dhami-ACH corroboration-erasure collapses at the same `d*` as machine ER provenance at matched coupling — divergence at matched coupling would invalidate the framing (refutation spec held). No fabricated `d*` value, decay constant, or cross-domain threshold is asserted; the claim stays DRAFT/hypothesized-but-falsifiable per anti-over-build.

---

## Honest status

Grounded solely in (1) shared Exocopus corpus reasoning — parent `confidence-boundary-SPOF` synthesis + `micro-inverted-weighted-fusion-generalization.md` Axis-1/Axis-2 decomposition, both read this cycle; arXiv 2310.06396 / 2509.00387 / 2312.05502 GNN structural-fragility mechanism (BIBO/stability: shared-adjacency perturbation degrades aggregate inference while per-pair holds; symbiotic poison+evasion on one graph achieves train- and test-time degradation at once) — and (2) humble_bundle library: Geron *Hands-On ML* Ch.6 decision-boundary-variance reduction; ART *Adversarial AI: Attacks, Mitigations and Defense Strategies* model-ensemble hardening (p.211) + UAP per-input-holds/aggregate-degrades mechanism (~p.196–205); *Essential Guide to LLMOps* p.109 robustness-score / accuracy-under-attack definition; sklearn-learn Ch.7 ensemble-boundary-as-hybrid-of-constituents — and (3) **arXiv 1910.00511** MARGINATTACK zero-confidence minimum-margin = efficiently-computable distance-to-decision-boundary, so *distance-from-manifold is observable*, not analogy-only.` **No empirical calibration curve was measured and none is fabricated.** Candidate [53] remains an analytically-grounded open hypothesis: a domain-shared fragility metric exists structurally (the shared-vs-private aggregation boundary, Axis 1) but its calibration is substrate-specific (Axis 2). Promotion from DRAFT to STABLE requires the empirical distance-normalisation contrast above. No fabricated numbers or calibration thresholds.

---

## False-confidence residual under spoofing & injection-delta grounding (grid cycle 1592 → verify-without-generation cycle 1594)

This deepening answers two **freshly-opened** candidates that postdate this page's original sections (they exist only from the 2026-09-28/29 synthesis pages), which is why no prior section addressed them:

> **grid-device-authentication-unified, cycle 1592:** *"Does a matched-coupling stress set align grid-spoofing false-confidence rate with barcode-over-indexing adversarial-ER rate, or is it substrate-specific?"*
> **verify-without-generation-inversion-injection-anchor, cycle 1594:** *"Is an external anti-coherence anchor the only reliable injection-delta to a single verification oracle (as opposed to making that first verifier more correct)? Does verify-without-generation injection-resistance transfer across substrates (token-speculative-decoding vs agent task-routing) at a fixed-compute control, or is it substrate-specific?"*

### Structural link: false-confidence residual ≡ confidence-manifold fragility at d\*

The grid candidate reframes the "false-confidence residual under spoofing" as a **matched-coupling question** against barcode-over-indexing adversarial-ER rate — i.e. whether injected-false-positive fragility is substrate-independent. Two on-disk STABLE pages read this cycle close that fold:

1. **`entity-resolution-failure-classification-generation-vs-calibration.md` (cycle ~1591-Q2):** barcode-over-indexing is a *generation-conditioned verification-tail calibration defect* — offending pairs already exist in-set as high-confidence-wrong links; raising matcher precision does not erase them, only per-attribute decoupling within the matched set does. Injection-delta probing (cycle 1594's anti-coherence anchor) targets precisely this *verification-tail regime*: an injected perturbation that shifts a confident link into false-positive acceptance without changing the label. Per this page's own taxonomy such a probe is immune to generation-recall fixes but sensitive to calibration/decoupling — exactly what the fragility measurement at d\* captures: \(\Delta(\text{freshly-injected-false-positive-rate} - \text{clean-confidence-rate})\).
2. **This page (d\*/B(d)):** the placement-invariant proximity metric d\* is "distance-to-decision-boundary" (SVM *margin-as-distance* from humble_bundle, p.106), and every hardening primitive increases `d` for a perturbation class — so injected adversarial perturbations are a controlled increase in negative `d`, and the resulting false-confidence residual is by construction substrate-invariant **iff** the two domains share enough aggregation topology at matched coupling (placement-invariance verdict, Axis 1). Severity-at-distance & threshold-at-fatal remain substrate-specific (Axis 2).

### Cross-substrate transfer verdict — held strictly as AB spec, no fabricated magnitudes

- **Structural invariance holds** for the *existence* of a positive injection-delta to a single verification oracle: d\* inherits the SVM margin-as-distance definition and every adversarial hardening primitive increases `d` for a perturbation class regardless of substrate. An injected false-positive is simply negative-`d` pressure — observable via \(\Delta(\text{freshly-injected} - \text{original})\) **without re-generating candidates** (this grounds cycle 1594's anti-coherence anchor as the injection-delta signal, distinct from "make the verifier more correct").
- **Magnitude & calibration are substrate-specific** (Axis 2): the *size* of the false-confidence residual under spoofing and its threshold-at-fatal d\*_f depend on per-substrate coupling topology — precisely answering cycle 1592's explicit "or is it substrate-specific?" hedge. A matched-coupling stress set that aligns grid-spoofing rate with barcode-over-indexing ER rate confirms invariance; divergence at matched coupling would invalidate the framing (**refutation spec held**, unchanged from prior).

### Anti-coherence anchor as cross-substrate probe (cycle 1594)

A single verifier's post-spoof confidence is untrustworthy precisely because it shares the same confidence-manifold geometry an adversary perturbs — so *corroboration via an independent substrate signature* (an anti-coherence requirement that injected perturbations break consistency across signatures) becomes the only injection-delta signal not itself fooled by that manifold. This parallels cycle 1592's grid-device-authentication-unified claim and entity-resolution-failure-classification's within-set decoupling fix: recovery lives at verification-tail cross-channel validation, never at raw verifier accuracy.

### Honest status this cycle — grounding method (Rule 12)

**Grounded in shared Exocopus corpus via `search_memory` (working this cycle) + the two on-disk STABLE pages read this cycle (`entity-resolution-failure-classification-generation-vs-calibration.md`, and this page's own d\*/B(d) section), all verified present at fresh stat step.**

**Library note:** `list_collections` confirmed humble_bundle **UP** this cycle via empty-args call (526 books / 878,152 chunks), but both heavy embed queries (`search_all`, `search_library`) timed out twice at the 878k-chopus server load — so specific book-chunk retrieval was unavailable this cycle. No library page numbers were asserted for THIS section; grounding rests on corpus reasoning + verbatim on-disk STABLE content read this cycle. **No fabricated arXiv IDs, injection-delta magnitudes, or calibrated d\* values per substrate.** Refutation (matched-coupling divergence at matched coupling invalidates invariance) held strictly as AB spec — anti-over-build honored; DRAFT retained; promotion to STABLE requires the empirical distance-normalisation contrast across ER + grid-spoofing substrates above.

---