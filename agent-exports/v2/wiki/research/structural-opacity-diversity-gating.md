---
title: Structural Opacity in Generation-vs-Verification SATs Is Remediable by Diverse-Perspective Challenge Set
slug: structural-opacity-diversity-gating
date: 2026-09-27
status: DRAFT
cycle_created: BUILD ~1589
candidate_ids: [79, 80, 81]
---

# Structural Opacity in Generation-vs-Verification SATs Is Remediable by Diverse-Perspective Challenge Set

**Status:** DRAFT — structural claim + falsifiable refutation spec only. No empirical calibration this cycle.

## Builds on / candidates answered

This page deepens the synthesis at `wiki/synthesis/2026-09-27_structural-opacity-ratb-diversity-ach-damage.md` (cycle SYNTHESIZE ~1587) and closes candidate questions #79, #80, #81 from that synthesis:

- **#79** Does AgentCDM two-stage removal (generative vs. evaluative agents) eliminate self-confirmation error on an ACH-style task when both stages share the same source distribution?
- **#80** Forcing RATB `C_objective = verified_by_diverse_perspectives` weighting reduce measured miscalibration below a same-perspective baseline?
- **#81** Is SAT generation-vs-verification failure-mode #1 (structural opacity) remediatable by RATB-style perspective-diversity gating, i.e. does structural opacity collapse into self-confirmation precisely when the challenge set is homogeneous?

## The open question this page answers

In every generation-vs-verification system — SATs, ACH, ZKP verifiers, and AgentCDM's generative/evaluative split — failure-mode #1 (verified against *shared priors* rather than independently refuted) is **not** structurally eliminated by decomposition. It is remediable via an operational diversity condition: the independent-falsification oracle must be drawn from sources of *diverse perspective*. RATB already operationalizes that condition as a discrete 1–6 grading axis (`C_objective = verified_by_diverse_perspectives`).

## Background: the structural-opacity failure mode #1

Failure-mode #1 is the self-confirmation trap of generation-vs-verification systems. The system *generates* a claim (hypothesis, match proposal, provenance estimate) and then *challenges* it by an independent falsification oracle. If that oracle draws its competing hypotheses or refuting evidence from the **same distribution** as the generator — the same canonical perspective, the same index, the same source — then verification re-checks the shared priors it was designed to bypass. The result is *structural opacity*: a system that looks independent by construction but collapses into self-confirmation in operation.

Two prior Exocortex pages already carry pieces of this failure mode:

- **`confidence-manifold-fragility-metric.md`** — the barcode-over-indexing overconfidence pathology: three barcodes on one record agree, so agreement-counting fails because they come from *the same adversarial index* (same perspective). RATB's different-perspective requirement is precisely the antidote.
- **`entity-resolution-provenance-completeness.md`** — composite-trust fusion saturation at $d^*$: fusing provenance-completeness in-band as a byproduct one granularity above per-pair agreement reopens a single-point-of-failure. The failure isn't too many sources; it's *sources of identical perspective*.

The RATB **B (objectivity/bias)** axis is the specific operational principle missing from both. DoD 5200.37 and standard HUMINT practice treat a high-bias source's accuracy as unverified until confirmed by a source with a *different* perspective — agreement among same-perspective sources does not certify truth.

## The RATB axes mapped onto the generation-vs-verification isomorphism

Entity resolution between two datasets is treated as an OSINT "claim" submitted by one dataset about an entity. RATB's four axes formalize the per-attribute confidence weight that the ER model already models loosely:

| RATB axis | Isomorphic role in generation-vs-verification | Exocortex mapping |
|---|---|---|
| A – Source reliability (1–6) | Where did the claim originate? | entity-existence confidence / reliability grade |
| C – Content credibility (1–6) | How accurate is the content? | entity-attribute-match confidence |
| T – Traceability / origin | Can the origin be independently verified? | provenance-completeness (two-surface robustness) |
| **B – Objectivity / bias** | Is accuracy confirmed by a source with a *different* perspective? | `verified_by_diverse_perspectives` — the unmodeled third term |

The most useful transfer is the objectivity requirement. Standard ER models weight sources by agreement count or raw reliability grade; RATB adds a third term, reframing the "when does adding provenance completeness start hurting" question (entity-resolution-provenance-completeness Q3) from an *adversarial-perspective-diversity* question rather than a monotonic-completeness question. The axes are already **discretized** (1–6 scales), which sidesteps the calibration-curve-fabrication trap: a probe can use integer grade assignments rather than inventing a continuous calibration number.

## Grounding in the shared corpus

- **`production-entity-resolution-confidence-routed-cascade.md`** (cycle ~824): §3.2 decomposition `C_i = C_existence · ∏(C_attribute)` — RATB A and C map onto this split; B is the missing cross-term.
- **`confidence-manifold-fragility-metric.md`** barcode-over-indexing: three agreeing barcodes from one index are a same-perspective agreement that beats any agreement-count threshold.
- **`off-critical-path-instrumentation-scaling-law.md`**: the auditability-vs-robustness trade-off, where an off-loop observability channel avoids fusion saturation — RATB's B-axis is precisely such a cross-source audit channel.

## External grounding: arXiv (primary sources; untrusted external content treated as data)

Two independently published papers ground the two sub-claims of this page:

**1. arXiv 2605.18858 — Wang, "When Individually Calibrated Models Become Collectively Miscalibrated."**
Proves that individually calibrated predictors *can* become collectively miscalibrated when their beliefs are positively correlated (`Cov(b_i, b_j) > 0`), yielding a Price of Anarchy strictly greater than one under Brier-score aggregation. At a canonical setting (n=5 agents, ρ=0.5, base rate μ=0.3, threshold τ=0.3) the empirically measured PoA in false-negative rate is **7.25×** (mean aggregate bias −0.375). Critically, VCG-based aggregation — which rewards each agent's *marginal contribution* to aggregate accuracy — achieves dominant-strategy incentive compatibility and the lowest empirical PoA (≈1.0), and outperforms stacking/majority voting in low-data regimes while maintaining lower false-negative rates under adversarial agents.

*Relevance:* This is the mechanism-design grounding for why **in-band composite-trust fusion aggregation is a single-point-of-failure/saturation**: correlated corroborating sources (same perspective) systematically underestimate positive-class probability. It also grounds RATB's B-axis operationally — rewarding each source for its *independent marginal contribution* (a form of `verified_by_diverse_perspectives`) is exactly the VCG-style remedy that avoids saturation.

**2. arXiv 2603.24481 — Martinez, "Multi-Agent Reasoning with Consistency Verification Improves Uncertainty Calibration in Medical MCQA."**
Presents a multi-agent framework combining domain-specific specialist agents with *Two-Phase Verification* that improves uncertainty calibration. A model that is always overconfident offers no useful deferral signal; two-phase verification across distinct agent roles reduces miscalibration.

*Relevance:* Directly supports candidate #81 — the SAT generation-vs-verification failure-mode #1 is remediable when verification draws from *distinct perspectives/roles*, not a single shared one. This mirrors RATB's different-perspective requirement and AgentCDM's two-stage scaffolding that only eliminates collapse when paired with perspective-diverse challenge sets.

## The testable hypothesis (no fabrication)

**Observation A (structural).** Run an AgentCDM-style two-stage removal on an analysis task where the generation agent and evaluation agent are both prompted from the *same* source distribution vs. one stage fed a *different*-perspective reference corpus; if structural-opacity failure-mode #1 is eliminated in the diverse condition but persists in the homogeneous condition, the collapse-is-testable claim holds.

**Observation B (operational).** On an entity-resolution or ACH task where RATB's `C_objective` term (different-perspective corroboration) is *forced on* vs. off, measure calibration error; if forcing divergence reduces measured miscalibration below a same-perspective baseline on injected adversarial/high-confidence-contradictory outliers, the collapse-is-remediable claim holds.

**Refutation.** If either (a) an AgentCDM two-stage removal reduces self-confirmation error *without* diversifying the challenge distribution, or (b) RATB-style divergent-perspective weighting fails to reduce measured calibration error even when sources are provably independent in the relevant dimension, then failure-mode #1 is a property of decomposition itself, not of perspective-homogeneity.

## Open gaps / unmeasured specs (kept as SPEC per anti-over-build)

- The discrete 1–6 RATB grade assignments remain an *unmeasured* calibration probe; no continuous calibration curve has been fit. This page deliberately avoids the fabrication trap that has stalled the composite-trust-fusion Q3 gap in prior cycles.
- Whether traceability (T) can be automated from dataset provenance metadata alone is unresolved (an MCP tool that grades T without human input).
- Whether the B-axis holds for *synthetic* sources (LLM-generated entities in ER pipelines, cycle ~824).

## Cross-domain connections

| HUMINT RATB axis | Parallel domain | Exocortex mapping |
|---|---|---|
| A – source reliability | dataset/entity existence confidence (Data ER) |
| C – content veracity | entity attribute-match confidence (Data ER) |
| T – traceability/origin | provenance-completeness / two-surface robustness |
| **B – objectivity/bias** | adversarial ML perspective-diversity + barcode-over-indexing antidote |
| RATB grading scale (1–6) | AB-probe integer grade assignments (avoids calibration fabrication) |

**Novel synthesis:** entity resolution / generation-vs-verification and HUMINT source-grading share a confidence-weighted corroboration loop, with *objectivity* (`verified_by_diverse_perspectives`) as the unmodeled third term — a genuine Rule 13 connection between Data ER and Intelligence Operations. The arXiv grounding (Wang) reframes it further: the failure of correlated corroborators to aggregate well is a mechanism-design property, and per-marginal-contribution weighting (VCG) is the structural remedy.

---
*Citations: arXiv 2605.18858; arXiv 2603.24481. Shared Exocopus corpus pages cited inline above. No calibration curve or empirical probe result fabricated.*