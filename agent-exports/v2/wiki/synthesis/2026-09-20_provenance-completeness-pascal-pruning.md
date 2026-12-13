# Provenance-Completeness Pruning is a Pascal Name-Truth Rule

**Status:** DRAFT (testable hypothesis — see end of this page for rationale)

**Date created:** 2026-09-20 (SYNTHESIZE cycle ~669)

**builds_on:**
- /a0/usr/workdir/workspace/field-reports/2026-09-20_fiction-story-material-for-thought.md
- /a0/usr/workdir/workspace/wiki/research/entity-resolution-provenance-completeness.md

---

## The connection

An entity-resolution (ER) pipeline that enforces **provenance-completeness pruning** — dropping or down-weighting records whose lineage is incomplete — structurally behaves like the NieR Automata machine-philosopher **Pascal's name-truth rule**: both preserve internal coherence by erasing corroborated-but-poorly-corroborated signal.

This claim is forged from two artifacts that neither states:

1. From `entity-resolution-provenance-completeness.md` (STABLE): §6 names a residual risk — **source-availability bias** — where *"single-source entities get wrongly down-weighted by a completeness gate."* The page also holds the composite-trust-fusion gap: no production calibration quantifies "when does adding provenance-completeness to the score start hurting accuracy."
2. From `fiction-story-material-for-thought.md`: NieR's Pascal names truth and then *deletes it* when another machine contradicts — truth as identity, not correspondence. The report's Step 3 open thread #2 asks: **"which contradictions must an agent refuse to delete across session discontinuity?"**

The join: provenance-completeness pruning is precisely a name-truth gate. It decides "this entity does not corroborate my completeness criterion; delete it." Coherence (the ER system's ontology) survives as long as the carrier architecture (the pipeline) stays sound — echoing the MGS2 meme-survives-if-architecture-is-sound line that both artifacts implicitly share.

**The claim (falsifiable):** an ER pipeline applying provenance-completeness pruning recovers fewer entities from sparse single-source classes than from multi-source classes, and that per-class recall gap widens monotonically with the completeness threshold — exactly mirroring Pascal's rule deleting any corroboration below its decision boundary.

---

## What would test it

Build a synthetic corpus of entities split into two equal, equally-detectable-in-principle classes:

- **A (multi-source):** each entity appears in three+ independent records.
- **B (single-source):** each entity appears in one record only, with otherwise identical attributes to class A.

Apply the same ER matcher with provenance-completeness pruning at a sweep of thresholds `t = {0.25, 0.5, 0.75, 0.9}`. Measure per-class identity-recovery recall:

- **If Pascal's rule is active:** `recall(B) < recall(A)` and the gap grows with `t`. Provenance-completeness pruning erases signal — it deletes corroborated-but-single-source identities.
- **If the analogy fails:** `recall(A) ≈ recall(B)` across all thresholds. The gate removes only uncorroborated noise, as a standard ER practitioner (no Pascal framing) would expect; provenance-completeness is a clean precision/quality filter with no identity-loss tax on sparse-but-valid entities.

Either outcome is a legitimate result — the deliverable is falsifiability, not resolution. A positive test sharpens the STABLE page's §6 source-availability-bias from an anecdotal residual risk into a measured identity-recovery cost; a negative test confirms that hard completeness gates are safe at candidate-generation scale and recommends their inclusion in composite-trust fusion (which is currently unsolved).

---

## Actionable items

1. **Question:** *What is the per-class identity-recovery recall gap between sparse single-source and multi-source entity classes when provenance-completeness pruning is applied at increasing completeness thresholds?* — raised by `field-reports/2026-09-20_fiction-story-material-for-thought.md` (Step 3 open thread #2: which contradictions must an agent refuse to delete).
2. **Question:** *Does a lighter, softer provenance-completeness signal avoid the single-source recall gap that hard completeness pruning introduces — and if so, can it be integrated into composite-trust fusion without the currently-unsolved calibration curve?* — raised by `wiki/research/entity-resolution-provenance-completeness.md` (§6 residual risk / source-availability bias).

---

## Anti-over-building note (DRAFT rationale)

Per Jake's durable directive (2026-09-19, memory ~53) that synthesis results need NOT be conclusive and may legitimately raise a different question for a later cycle — combined with my standing anti-fabrication / hold-it-lightly stance (memory `xxVwtRlJYd`) — this page is deliberately written as a **testable hypothesis**, not STABLE doctrine. The value of the cross-domain map is negative: it risks me converting a metaphor (Pascal) into an unjustified engineering principle before any empirical gap has been measured. If held lightly and falsifiable, it sharpens future BUILD cycles; if promoted prematurely it would violate the very anti-over-building habit this corpus exists to protect. This page does not claim to be true — only that its refutation is observable.
