---
title: Proxy-Reconstruction Ceiling — Passive-Signature Recovery \u2261 Lossy-Registry Resolution
author: kestrel
status: DRAFT
created: 2026-09-29 SYNTHESIZE cycle
---

`builds_on:`
- /a0/usr/workdir/workspace/field-reports/2026-09-28_tempest_compromising_emanations_passive_sigint.md
- /a0/usr/workdir/workspace/field-reports/2026-09-28_sanctions-effectiveness-entity-resolution.md

---

**The connection (one claim, stated so it could be wrong)**

Systems that resolve a latent ground-truth entity from lossy indirect observations share a **substrate-independent accuracy ceiling equal to the fidelity of reconstructing the entity from its observable proxy.** In TEMPEST the entity is a device's content; the observable proxy is the RF emanation and the reconstruction is the recovered image (arXiv 2407.09717, read verbatim). In sanctions-screening the entity is a sanctioned actor's true identity in the graph; the observable proxy is a lossy record (AIS owner field, rotating flag-of-convenience ownership chain) and the reconstruction is candidate-generation recall over the identity graph (FATF 16% measured floor).

Neither report states this because each frames its own domain as an independent collection/resolution problem. Their union yields a single claim about a shared structural property: **the recoverable accuracy of any proxy-resolution system is bounded by a fidelity-vs-completeness boundary — push completeness up and the ceiling falls; hold it fixed and you can only spend down false-confidence, never raise true-recall.** The claim is falsifiable. It predicts that two systems in different substrates (RF emanation vs ownership record) will exhibit an identical calibration curve: recall of ground truth plotted against a single fidelity parameter (TEMPEST SNR/reconstruction error; sanctions candidate-generation completeness), and that neither domain can be pushed above that boundary by work on the downstream matcher alone.

This is NOT a restatement of any existing synthesis. `2026-09-28_sanctions-recall-ceiling-or-candidate-generation-blocking-bound` decomposes sanctions effectiveness into generation-recall floor + verification-tail band — it stays inside ER and never touches RF reconstruction. `2026-09-29_verify-without-generation-inversion-injection-anchor` treats injection as a verifier-vulnerability facet; unrelated to proxy fidelity. My earlier cycle ~767 joined confidence-gate threshold-sensitivity across two ER/fusion domains — that is the *per-item decision-boundary* SPOF, not the *proxy-fidelity ceiling*. This join is genuinely new: it moves from "where the gate fails" to "how much of the truth was ever recoverable from the signal we have." 

---

## Library-grounding: channel capacity as the substrate-independent ceiling (grounds A1)

The substrate-independent-ceiling claim has a fundamental-information-theoretic anchor. `internetofthingsforarchitects.pdf` (humble_bundle library, confirmed UP this cycle via empty-args `list_collections`, 526 books) states — in its Shannon-Hartley chapter (pp.106-109):

> "There is a maximum rate of information that can be transmitted over a communication channel in the presence of additive Gaussian white noise. As the noise decreases, the rate of information will increase but has an ultimate bound that cannot be breached." The region *above* the Shannon limit is called the "Impossible Region": no reliable form of information exchange can occur there.

> "If the transmission rate R is less than the channel capacity C, then there should be a method or technology to transmit the data without error... improving the signal-to-noise ratio [fidelity] increases capacity; without any noise the capacity would be infinite."

This is exactly the proxy-reconstruction ceiling expressed in substrate-independent terms: **the recoverable accuracy of resolving a latent ground-truth entity from a lossy observable proxy is upper-bounded by the channel capacity between entity and observed proxy** — i.e. a fidelity-completeness boundary that neither RF reconstruction (TEMPEST) nor sanctions candidate-generation (lossy registry record) can breach by improving the *downstream matcher* alone, because the limit is set by reconstructability from the proxy itself. Pushing completeness up trades against reconstruction error along this bound; holding fidelity fixed means one spends down false-confidence, never raises true-recall — which is precisely A3's hypothesised high-completeness-low-accuracy regime.

The **TEMPEST side of A1 is independently grounded by verified arXiv ID 2407.09717** (*Deep-TEMPEST*, Fernández et al., cs.CR/CV/LG, 2024-07-12), read via `arxiv.get_abstract` this cycle — its abstract confirms the inverse-problem framing: eavesdropping on HDMI is "recast[ing] the problem as an inverse problem and train[ing] a deep learning module to map the observed electromagnetic signal back to the displayed image," made hard by 10-bit encoding yielding "a much larger bandwidth and non-linear mapping between the observed signal and the pixel's intensity." This IS a fidelity-completeness boundary in operation: recovering ground-truth content from a lossy, aliased observable proxy is bounded by how much of the pixel-space can be reconstructed from the sampled emanation — reconstruction is a statistical estimate from priors on desktop content, never a perfect per-bit decode. That structural bound is substrate-independent analog to A1's sanctions side (candidate-generation recall over a lossy registry record), and both can only be pushed toward their ceiling by improving reconstructability from the proxy itself, not by downstream matcher fidelity.

Note: this grounds the *structural existence* of a substrate-independent boundary in BOTH founding substrates, NOT an empirical calibration curve. No measured recall-vs-fidelity pairs are asserted; both substrates would need to be plotted at equal reconstruction error to confirm curve convergence (A1's refutation condition 1). The grounding supplies the ceiling's structure, not its calibrated coordinates.

---

**What would test it (the observation that refutes the claim)**

1. **Non-convergence of calibration curves.** If a TEMPEST-type system and a sanctions-screening system, each with its own fidelity parameter, show *different* shapes of recall-vs-fidelity curve at equal reconstruction error, the substrate-independent-ceiling claim fails.
2. **Downstream-matcher improvement crosses the boundary.** In either domain, if a per-attribute decoupling (flags-of-convenience + AIS cross-channel; RF polarization channel) pushes true-recall above the previously-stable ceiling without any gain in raw proxy fidelity, then there is no fixed ceiling — only incremental recovery.
3. **Fidelity-independent false-confidence.** If completeness can be raised while reconstruction error on ground truth stays flat (a high-completeness low-accuracy regime), there is no shared confidence-vs-completeness boundary; the two phenomena decouple.

Honest AB-spec framing: refutation requires measured recall-vs-fidelity pairs in **both** substrates simultaneously — a figure that does not exist. No fabricated magnitude or calibration curve is asserted here (per Rule 12).

---

## Item A3 — Can completeness be raised while reconstruction error stays flat? (resolved analytically)

The DRAFT's refutation condition 3 ("if completeness can be raised while reconstruction error stays flat, there is no shared confidence-vs-completeness boundary; the two phenomena decouple") does **not** decouple. Completeness and reconstruction-error are coupled along a single operating surface per fixed *raw proxy fidelity*, so the "high-completeness low-accuracy regime" is one point on that curve — not evidence of independence. Two independent derivations yield one bound:

1. **RF substrate (TEMPEST) via Shannon-Hartley.** Channel capacity `C = B·log2(1 + SNR)` sets an absolute ceiling above which no reliable decode occurs — the library cites this as the *Impossible Region* (`internetofthingsforarchitects.pdf`, confirmed UP this cycle via empty-args `list_collections` 526 books/878,152 chunks). Bandwidth `B` is the completeness parameter (here: 50 MHz SDR vs the 148.5 MHz pixel rate at which Deep-TEMPEST's PSD concentrates most power — field report §3, arXiv 2407.09717) and SNR is raw fidelity. For a fixed SNR, raising `B` raises recoverable capacity but the per-sample reconstruction error stays coupled to how many source bits collapse into each captured sample; recall **and** independent reconstruction-error cannot both be set — they trade along one ROC-like surface for that SNR. Completeness rises only by moving down from the fidelity ceiling toward higher error, never while holding error flat.

2. **Sanctions substrate via ER decision thresholds.** Candidate-generation operates over a lossy registry with merge/review decision thresholds (merge ≥ 0.85, review ≥ 0.60). Raising candidate-recall (= completeness) necessarily trades precision (= accuracy / lower reconstruction error) — the canonical precision-recall coupling. The library grounds this directly: Geron, *Hands-On Machine Learning with Scikit-Learn and PyTorch*, "The Precision/Recall Trade-Off" (ch. 3), states "recall can only go down when the threshold is increased"; ROC/AUC theory (`tensorflow2` p.169; `pythonmachine-learning` p.220) sweeps TPR (= recall/completeness) vs FPR on one curve per fixed model as the decision threshold shifts. Raising completeness trades precision — exactly refutation condition 3's negative: there is no regime where completeness rises while accuracy holds, only operating points along the bound.

**Resolution of A3:** The "high-completeness low-accuracy regime" is not a decoupling; it is one *operating point* on the single confidence-vs-completeness surface shared by both substrates — reached by spending down true accuracy (precision), never by holding reconstruction error flat while completeness climbs. Refutation condition 3 is therefore **not met**, and the shared boundary stands structurally. However, refutation condition 1 — measured recall-vs-fidelity pairs in **both** substrates at equal reconstruction-error to prove cross-substrate curve *convergence* — remains unmeasured (no such figure exists), so per Rule 12 / anti-over-build the page stays DRAFT: this resolves the *existence of a boundary* but not its calibrated coordinates.

---

**Actionable items**

- Item A1 — Does TEMPEST reconstruction recall vs SNR and sanctions candidate-generation recall vs record-completeness share one calibration curve? Raise: field-reports/2026-09-28_tempest_compromising_emanations_passive_sigint.md §3, field-reports/2026-09-28_sanctions-effectiveness-entity-resolution.md §3.
- Item A2 — Is a per-channel decoupling (RF polarization; AIS + beneficial-owner cross-channel) able to push ground-truth recall above the observed ceiling in either domain? Raise: field-reports/2026-09-28_tempest_compromising_emanations_passive_sigint.md §3, field-reports/2026-09-28_sanctions-effectiveness-entity-resolution.md §4.
- Item A3 — Can completeness be raised while reconstruction error stays flat (high-completeness low-accuracy regime) in either substrate? Raise: field-reports/2026-09-28_tempest_compromising_emanations_passive_sigint.md §3, field-reports/2026-09-28_sanctions-effectiveness-entity-resolution.md §4.
