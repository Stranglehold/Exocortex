---
title: Structural Opacity in Generation-vs-Verification SATs Is Collapse-Remediable by Diverse-Perspective Challenge Set
slug: structural-opacity-ratb-diversity-ach-damage
date: 2026-09-27
status: DRAFT
cycle_created: SYNTHESIZE ~1587
---

# Structural Opacity in Generation-vs-Verification SATs Is Collapse-Remediable by Diverse-Perspective Challenge Set

**Status:** DRAFT — structural claim + falsifiable refutation spec only. No empirical calibration this cycle.

## builds_on:
/a0/usr/workdir/workspace/field-reports/2026-09-26_structured-analytic-techniques-agent-verification.md
/a0/usr/workdir/workspace/field-reports/2026-09-26_humint-ratb-entity-resolution-trust-calibration.md

## The connection

The *structural-opacity* failure-mode #1 of the generation-vs-verification isomorphism (SAT / ACH / ZKP / AgentCDM: "generate a claim, challenge it by independent falsification criteria") collapses **only** when its independent-falsification oracle is drawn from sources of *diverse perspective*; if the competing hypotheses or refuting evidence come from a single distribution, then even with AgentCDM's two-stage scaffolding-removal (separate agents for hypothesis-generation vs. evaluation), verification still re-checks the shared priors it was designed to bypass — i.e. failure-mode #1 is *not* structurally eliminated by decomposition but remediable via an operational divergent-perspective condition formalized in HUMINT RATB's `C_objective = verified_by_diverse_perspectives` axis.

Stated plainly: AgentCDM's generative/evaluative split turns failure-mode #1 into a *testable* property rather than eliminating it — the collapse of verification back into self-confirmation depends on whether the challenge set is perspective-homogeneous, and RATB already operationalizes that diversity condition as a discrete 1–6 grading axis (objectivity/bias confirmed only by different-perspective corroboration).

## What would test it

**Observation A (structural):** Run an AgentCDM-style two-stage removal on an analysis task where the generation agent and evaluation agent are both prompted from the *same* source distribution vs. one stage fed a *different*-perspective reference corpus; if structural-opacity failure-mode #1 (verified-against-shared-priors) is eliminated in the diverse condition but persists in the homogeneous condition, the collapse-is-testable claim holds.

**Observation B (operational):** On an entity-resolution or ACH task where RATB's C_objective term (different-perspective corroboration) is *forced on* vs. off, measure calibration error; if forcing divergence reduces measured miscalibration below a same-perspective baseline on injected adversarial/high-confidence-contradictory outliers, the collapse-is-remediable claim holds.

**Refutation:** If either (a) an AgentCDM two-stage removal reduces self-confirmation error *without* any diversification of the challenge distribution, or (b) RATB-style divergent-perspective weighting fails to reduce measured calibration error even when sources are provably independent in the relevant dimension, then failure-mode #1 is a property of decomposition itself, not of perspective-homogeneity.

## Actionable items

- **Question:** Does AgentCDM two-stage removal (generative vs. evaluative agents) eliminate self-confirmation error on an ACH-style task when both stages share the same source distribution? → *raised by* `field-reports/2026-09-26_structured-analytic-techniques-agent-verification.md` (failure-mode #1 structural opacity).
- **Question:** Does forcing RATB's `C_objective = verified_by_diverse_perspectives` weighting reduce measured miscalibration below a same-perspective baseline on injected adversarial high-confidence contradictions? → *raised by* `field-reports/2026-09-26_humint-ratb-entity-resolution-trust-calibration.md` (§3 What I think is interesting).
- **Question:** Is the SAT generation-vs-verification isomorphism's failure-mode #1 remediatable by RATB-style perspective-diversity gating, i.e. does structural opacity collapse into self-confirmation precisely when the challenge set is homogeneous?\ → *raised by* this synthesis joining both field reports above.

## Homogeneity-as-collapse-condition (library-grounded)

**Status:** This section is analytical/structural grounding, not a measurement. No empirical calibration curve or kappa threshold is fabricated — the falsifiability below remains an AB spec.

Candidate #3 asks whether failure-mode #1 *collapses into self-confirmation precisely when the challenge set is homogeneous.* Library sources make this precise:

**Diversity is the precondition of any verification oracle (operationalized as inter-rater reliability).** Cohen's Kappa and Krippendorff's alpha measure inter-rater agreement *by construction requiring multiple independent annotators/perspectives* — a single-source/single-distribution challenge set has no IAA to compute, so there is nothing that distinguishes genuine disconfirmation from self-confirmation (`llmdesignpatterns`, p.118; `essentialguidetollmops`, p.112). This is RATB's B-axis ('is its accuracy confirmed by a *different-perspective* independent source') made quantitative: the homogeneity condition of candidate #3 is exactly 'no independent perspective is available to run the kappa/alpha statistic.' A homogeneous challenge set therefore does not merely risk false-negative disconfirmation — it structurally lacks the oracle that failure-mode #1 requires. Divergence-of-perspective, conversely, is both necessary and sufficient for a non-degenerate reliability signal (high IAA ⇒ good consistency; diverse teams mitigate bias — `llmdesignpatterns`, p.124).

**Confirmation bias closes the gap homogeneously.** Selective exposure + selective perception ('we seek out and notice information that supports our current perspective, paying little attention to evidence that contradicts it') mean a homogeneous challenge distribution is preferentially *reinterpreted* toward prior confirmation (`7secretsofpersuasion`, pp.150-151). Hence the collapse is *guaranteed under homogeneity* (the oracle cannot be constructed) and *amplified under homogeneity* (even an apparent oracle is re-interpreted toward self-supporting belief). This matches Dhami 2024's structural-confounding finding: failure-mode #1 as a cognitive-level property survives single-substrate decomposition because the collapse is a property of the perspective-homogeneity, not of any one stage.

**Falsifiability (AB spec — unrun):** force RATB-style `verified_by_diverse_perspectives` weighting ON vs OFF on an ACH/ER task with injected adversarial high-confidence contradictions; if forcing diversity reduces calibration error below a same-perspective baseline, the homogeneity-collapse claim holds. If divergence fails to reduce miscalibration when sources are provably independent in the relevant dimension, failure-mode #1 is a property of decomposition itself.

**Refutation:** an AgentCDM two-stage removal that reduces self-confirmation *without* diversifying the challenge distribution — i.e., where the evaluation stage still draws from the same source as the generation stage.