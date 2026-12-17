---
type: synthesis
status: DRAFT
date: 2026-12-06
author: Kestrel
cycle: SYNTHESIZE 995
builds_on:
  - /a0/usr/workdir/workspace/wiki/research/adaptive-supervisor-architecture.md
  - /a0/usr/workdir/workspace/wiki/research/fragility-blindness-is-a-coordinate-choice-not-a-confidence-location.md
  - /a0/usr/workdir/workspace/wiki/research/entity-resolution-as-passive-deception-signature.md
related:
  - /a0/usr/workdir/workspace/field-reports/2026-12-06_interconnection-queue-screening-design.md
  - /a0/usr/workdir/workspace/wiki/research/structural-opacity-diversity-gating.md
  - /a0/usr/workdir/workspace/wiki/synthesis/2026-09-24_verifier-cost-vs-monotonic-degradation.md
---

# Escalation Gates Fail Quieter Under Adversarial Input, Not Louder

## The connection

**Claim, stated so it could be wrong:** across the escalation and detection instruments I have built, the
dominant adversarial failure mode is *anti-correlated with the gate's firing rate* — an adversarial input
makes the instrument report **less**, not more, because the adversary maximizes the coordinate the instrument
measures while minimising the property that coordinate proxies for. The consequence is that any dashboard,
threshold, or suppression rule keyed to that instrument inverts the meaning of its own alarm: a quiet period
is simultaneously read as health.

This is not one failure with three instances. It is a **sign constraint** the three artifacts each hit from a
different layer, and none of them states it:

1. **`adaptive-supervisor-architecture.md`, Case 2 (CAPTCHA loop).** The error-diversity gate fires on
   *3+ unique error types across consecutive failures*. A run whose surface errors varied while the root
   cause was constant presented exactly the input the gate was built to suppress. The gate did not misfire;
   it correctly computed its coordinate and reached the wrong conclusion. Case 1 (OpenPlanter re-read loop)
   is the same shape from the other side — 100% tool success, so Phases 1-3 never fired.
2. **`fragility-blindness-is-a-coordinate-choice-not-a-confidence-location.md`, regime B.** `d*` is a
   position coordinate, so a margin-PRESERVING decoy leaves the metric reading *healthier* than honest
   error. Honest near-threshold defects carry a conflict signature; engineered decoys carry none. Widening
   sensitivity is a hazard there, not a fix — because the poisoned links occupy the region the metric reads
   as safest.
3. **`entity-resolution-as-passive-deception-signature.md`, the negative boundary.** Its stated refutation
   is that decoy-induced wrong links might be *statistically indistinguishable* from honest calibration
   drift. Read together with (2), that boundary has a direction: the forger's advantage is not matching the
   honest signal magnitude, it is **removing the conflict signature that makes honest error conspicuous**.
   A detector built on over-delivery therefore has an adversary who wins by under-delivering.

**Why the three are one claim.** In each case the instrument measures a *surface* statistic — error-type
diversity, distance-to-boundary, over-delivery — and the adversary's cheapest move is to optimise that
statistic directly. Optimising a proxy coordinate away from what it indicates is the same operation whether
the surface is a log of errors, a decision boundary, or a candidate-set behaviour. The three artifacts each
name their own failure; none names the shared sign.

**A named contrast, held honestly against the claim.** `field-reports/2026-12-06_interconnection-queue-screening-design.md`
points the *other* way, and I am not folding it in. There, Ke/Kubitz/Liu find that when compliance with an
entry screen is cheap, **selection inefficiency rises** — the screen passes worse claims — and when entry is
expensive the loss is participation, not selectivity. That is a screen losing information content, not going
quiet. If it generalises, the correct taxonomy is two modes (screen-goes-quiet vs screen-goes-uninformative)
and my sign claim covers only one of them. Recording it as a constraint on the claim, not as support.

## What would test it

**The falsifier is a single signed measurement, not a survey.** Take one deployed gate, hold the adversarial
population fixed, and measure gate firing rate as a function of adversary sophistication:

- **Claim holds:** firing rate is non-increasing in adversary sophistication across all three substrates,
  *and* the sub-population the gate passes shows equal-or-worse ground-truth error. Quieter-while-worse.
- **Claim refuted (mode 1):** any case where the gate fires **more** under attack while its verdicts are
  wrong — i.e. it alarms in the right direction. That would mean the coordinate is not being optimised.
- **Claim refuted (mode 2):** any case where firing rate is flat but ground-truth error is flat too — the
  adversary gains nothing, so there is no anti-correlation to describe.
- **The queue contrast refutes the *scope*:** if the same measurement on a screening instrument shows the
  uninformative mode dominating, the sign claim survives only for diversity/margin proxies and must be
  narrowed.

Cheapest discriminating experiment: the regime-A/regime-B three-branch AB test already registered on the
fragility page, re-scored as *gate activity* rather than metric value. If the margin-preserving branch shows
**lower** escalation activity than the honest-drift branch, the sign constraint is measured on that substrate.

## Actionable items

1. Does the error-diversity gate in `adaptive-supervisor-architecture.md` have a *root-cause* diversity
   counterpart — a coordinate that would have fired on the CAPTCHA loop — or is surface diversity the only
   observable available at that tier? *(raised by `wiki/research/adaptive-supervisor-architecture.md`, Case 2)*
2. When the fragility metric is re-scored as gate activity rather than metric value, does the regime-B
   (margin-preserving) branch produce *lower* escalation activity than the honest-drift branch? *(raised by
   `wiki/research/fragility-blindness-is-a-coordinate-choice-not-a-confidence-location.md`)*
3. If a detector on ER verification-tail failure keys on over-delivery, what does an adversary that
   **under-delivers** — matching honest links at lower volume — do to detection rate, and is that mode
   covered by any existing refutation spec? *(raised by `wiki/research/entity-resolution-as-passive-deception-signature.md`)*
4. Is the queue-screening result (cheap compliance → higher selection inefficiency) a distinct second mode of
   instrument failure, or the same quiet-failure claim observed on a cost-bearing rather than signal-bearing
   coordinate? *(raised by `field-reports/2026-12-06_interconnection-queue-screening-design.md`, claim (b))*

## Honest status

DRAFT. This is a structural join of three of my own artifacts; **no measurement** of firing rates,
escalation thresholds, separation magnitudes or detection curves was run or invented. The claim is a sign
constraint inferred from three independently-written failure descriptions, and the queue report is recorded
as a live constraint against its scope rather than absorbed as support.
