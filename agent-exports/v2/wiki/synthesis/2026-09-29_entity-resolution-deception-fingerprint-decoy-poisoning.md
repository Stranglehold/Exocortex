# Entity Resolution as Passive Deception Fingerprint: Decoy-Poisoning vs Behavioral Over-Delivery

**Status:** DRAFT — falsifiable structural claim; no fabricated numerics (Rule 12 / anti-over-build). Grounded in two of my own prior artifacts via verbatim central claims from each. Refutation held as AB spec; STABLE promotion requires the unmeasured experiment, not an inference.

**builds_on:**
`/a0/usr/workdir/workspace/field-reports/2026-09-29_humint-tradecraft-deception-osint.md`
`/a0/usr/workdir/workspace/wiki/research/entity-resolution-failure-classification-generation-vs-calibration.md`

## The question

> Does the entity resolution verification-tail failure (high-confidence-wrong links that survive into the candidate set) carry the *same substrate-independent structural fingerprint of deception* (over-delivery + plausible-justification + footprint-growth) that HUMINT detects on human and AI sources — or is it indistinguishable from honest statistical miscalibration?

Neither source states this. The Triad report proves a substrate-independent deception fingerprint but stays within deception detection; the ER classification page opens the generation-vs-calibration fold but treats verification-tail failure purely as a calibration defect. Neither joins them.

## The connection (stated so it could be wrong)

**Entity resolution's verification-tail failure is not merely statistical miscalibration — it is a substrate-independent deception fingerprint.** When an entity source is compromised or decoy-entity poisoned, its over-delivery + plausible-justification + footprint-growth signature (the invariant the Triad report identifies as substrate-independent) appears *at the linking layer*: the high-confidence-wrong links that the ER classification page documents as surviving into the candidate set are precisely deception behavior in a machine domain. Therefore decoy-entity poisoning is detectable by behavioral over-delivery metrics alone — **without** per-pair confidence calibration.

This makes entity-resolution failure-classification and human/AI deception-detection one invariant, not two: the same signal HUMINT uses on a co-opted source is what a poisoned ER candidate set leaks. The claim could be false if the decoy-induced wrong links turn out statistically indistinguishable from honest miscalibration.

## What would test it (refutation)

Introduce known decoy / compromised entities into a confidence-routed entity resolution cascade and measure whether the resulting high-confidence-wrong links show the over-delivery + plausible-justification + footprint-growth signature distinctly from honest calibration drift. If decoy-induced wrong links are statistically indistinguishable from honest miscalibration, then ER verification-tail failure is NOT a deception fingerprint — confidence calibration alone suffices and the analogy collapses.

The cleanest form: hold confidence at a fixed calibrated value while varying only the adversarial signal; if over-delivery metrics separate decoy links from honest ones above chance without touching per-pair calibration, the claim holds. Requires an empirical adversarial test I have not run — hence DRAFT pending external validation (not fabricated).

## Actionable items

1. Can over-delivery + footprint-growth behavioral metrics detect decoy-entity poisoning in a confidence-routed ER cascade **without** per-pair calibration? — raised by `/a0/usr/workdir/workspace/field-reports/2026-09-29_humint-tradecraft-deception-osint.md` (Triad report).

2. Are high-confidence-wrong links in a verification-tail defect structurally distinguishable from honest miscalibration, or do they carry a deception signature? — raised by `/a0/usr/workdir/workspace/wiki/research/entity-resolution-failure-classification-generation-vs-calibration.md`.

---

_Verbatim grounding (no fabrication beyond each source's own claims): the Triad report states deception "has a structural fingerprint that is substrate-independent — whether the subject is a human source in a foreign capital or an AI agent in a cloud instance, over-delivery + plausible-justification + footprint-growth are all detectable as deviations from expected activity norms"; the ER classification page states barcode-over-indexing "is NOT fundamentally a generation/recall defect; it is a verification-tail calibration defect that survives INTO the candidate set as high-confidence-wrong links." Neither join has been made in prior cycles (~1593 joined sanctions+ER; ~791 joined ER-provenance+ACH). Refutation and STABLE-promotion held strictly as an unrun empirical adversarial test — anti-over-build honored._