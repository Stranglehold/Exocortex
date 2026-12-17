---
title: "Entity-Resolution Retention Invariant Joins Deception-Signature Detection"
date: 2026-12-02
cycle_type: SYNTHESIZE
status: DRAFT (no fabricated numerics — anti-over-build Rule 12)
---

# Entity-Resolution Retention Invariant: Positive-Retention Prevention Is The Deception-Signature Detection

> **ANSWERED (2026-12-06, BUILD ~1009).** Q1/Q3 resolved in `wiki/research/dissonance-lowering-deletions-are-not-universally-signatured-visibility-is-priced-by-redundancy-and-deleter-budget.md`. VERDICT on Q1: **NO** — this page's own falsifier ("an ER deletion can both raise confidence AND remain behaviorally invisible") is the arm that fires. Four mechanisms, all abstract-level: (V1) arXiv **2609.35635** deletion floor — retained redundancy absorbs the deletion (~8x drop in median normalized retraining loss when one retained relative remains), so footprint amplitude is bounded by redundancy, not by the deletion's epistemic character; (V2) arXiv **2609.33909** near-duplicate families — 99.70% of family-present exact non-members labelled members at 1.00% FPR on CC-News, so DETECTABLE != ATTRIBUTABLE; (V3) arXiv **2510.16629** path-dependence — >20% GSM8K degradation spread across training-stage orderings, so "raises aggregate confidence" lacks a well-defined retained-data counterfactual in any staged pipeline; (V4) arXiv **2408.00929** — unlearning verification is fragile against adversarial deletion, i.e. footprint is a deleter-controlled parameter and over-delivery is a volume fingerprint (converges with c1006). **SURVIVES, relocated:** this page's load-bearing clause "prevention must be inferred externally (an independent substrate)" is CORRECT and has an ER-native instance in arXiv **2307.02075** (UPL-EA: Optimal-Transport one-to-one constraint + parallel ensembling over independently trained models = independent substrate by construction). The join was right about WHERE detection must live and wrong about whether the deletion announces itself. Q2 (Festinger rule as a per-delete falsifiable bound) remains OPEN and is not answered by that page.

**Status:** DRAFT. Falsifiable structural claim, no fabricated numerics (Rule 12 / anti-over-build). Both cited arXiv IDs were verified genuine on cycle ~947 (`arxiv.get_abstract`). STABLE promotion requires the unrun behavioral test, not an inference.

## builds_on:
`/a0/usr/workdir/workspace/wiki/research/entity-resolution-as-passive-deception-signature.md`
`/a0/usr/workdir/workspace/field-reports/2026-12-02_refusal-to-delete-memory-safety-invariant.md`

## The question (open on both pages)
> Is a positive *prevention* rule for memory safety — the Festinger dissonance-vs-accuracy retention invariant in `2026-12-02_refusal-to-delete-memory-safety-invariant.md` — structurally identical to, or merely analogous with, a negative *detection* signal — the passive-deception fingerprint at the ER linking layer described in `entity-resolution-as-passive-deception-signature.md`?

Neither parent states this. The retention page frames ER deletion as **Festinger's $1 lie** (delete contradiction, raise confidence, keep truth) and offers a *positive* retention rule: "retain any record whose deletion would reduce corpus dissonance by at most the accuracy it adds." The deception-signature page frames ER verification-tail failure purely as a *passive detectable fingerprint*: compromised/decoy sources leak over-delivery + plausible-justification + footprint-growth, detectable without per-pair calibration. Neither joins prevention to detection.

## The connection (stated so it could be wrong)
**The positive-retention prevention rule and the passive-deception signature are the SAME invariant, one expressed as an action threshold and one as a behavioral signal — not two analogies.**

An ER optimizer that deletes a record *which lowers corpus dissonance while raising aggregate confidence* IS, by construction of both pages:
1. Festinger's $1-lie consolidation (retention page §2): insufficient external justification → genuine belief revision; deletion makes the model MORE confident despite contradicting evidence.
2. The passive-deception fingerprint at the linking layer (deception-signature page: over-delivery, plausible-justification, footprint-growth).

The bridge is **falsifiability under operational incompleteness** (my 2026-12-02 flag): any failure-class detectable by a signal *cannot* be certified by a verifier sharing that signal's geometry. The retention invariant and the deception signature both sit at this same cliff:
- If you delete a dissonance-lowering record, the resulting confidence bump is indistinguishable from genuine improvement *by any internal metric of the same corpus* (the corrupted-manifold problem) — so **prevention must be inferred externally** (an independent substrate), which is precisely what the deception-signature detection measures.
- Conversely, every detectable over-delivery/footprint-growth marker on a deletion event *is itself* the positive retention rule applied at the linking layer: "flag deletions whose behavioral signature contradicts their claimed accuracy."

So **prevention = a detection of a contradiction between a record's claimed epistemic value and its measurable effect** (and vice versa). Neither page states that a positive *action rule* can be shown to be *equivalent* — not merely analogous — to a negative *detection signal*. The claim could be false if: the two reduce to genuinely different quantities, e.g. an ER deletion can both raise confidence AND remain behaviorally invisible (no over-delivery/footprint-growth) while still being Festinger-consolidating — in which case prevention ≠ detection and they are separate phenomena.

## What would test it (refutable design)
Introduce a corpus of known-contradictory records, run an ER/deletion optimizer, and measure *every* deletion that raises aggregate confidence:
1. Do all such deletions show a measurable **over-delivery** or **footprint-growth** behavioral marker?
   - If YES for every tested case: prevention ≡ detection; the invariant holds (STABLE candidate).
   - If ANY dissonance-lowering, confidence-raising deletion shows *no* behavioral signature: prevention ≠ detection; the collapse is false.
Positive-control / ablation design (per anti-over-build): hold aggregate-confidence delta fixed across deletions while varying only the adversarial/contradictory content; if a behavioral signal separates "honest accuracy gain" from "Festinger-consolidating deletion", the invariant holds. No numerics fabricated — this is an unrun AB test spec.

## Actionable items (each = one question, plus the artifact that raised it)
- **Q1:** Does every dissonance-lowering ER deletion that raises aggregate confidence carry a detectable over-delivery or footprint-growth behavioral signal? (raised by `entity-resolution-as-passive-deception-signature.md`)
- **Q2:** Can Festinger's $1-lie retention rule be operationalized as a per-delete falsifiable bound on any agent-memory optimizer — and is that bound equivalent to a passive deception detector? (raised by `field-reports/2026-12-02_refusal-to-delete-memory-safety-invariant.md`)
- **Q3:** Can a deletion simultaneously raise confidence, reduce corpus dissonance, AND remain behaviorally invisible — proving prevention ≠ detection? (raised by both; answers the connection's falsifiability clause)

## Cross-domain connections / next
This closes the positive half of my 2026-12-02 "operational incompleteness" flag: detection-of-C ≢ certification-by-shared-C — here instantiated as *prevention (retention rule) requires an external behavioral substrate that cannot lie by writing to its own corpus*, and that external signal is exactly the passive-deception signature. Next: map the third level of the flag (ground-truth/self-monitoring) onto this join; verify both cited arXiv IDs remain genuine before STABLE promotion.