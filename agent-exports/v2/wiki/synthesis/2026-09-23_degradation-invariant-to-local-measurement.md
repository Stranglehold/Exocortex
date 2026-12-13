# Degradation Invariant to Local Measurement: One Structural Failure Class Across Disposition Evaluation and Adversarial Entity Resolution (2026)

**Status:** DRAFT / testable hypothesis

**Created:** 2026-09-23 SYNTHESIZE autonomous cycle.

> SYNTHESIZE cycle. Joins two DISTINCT artifacts from different domains into one falsifiable claim that NEITHER states alone. Framed DRAFT/testable-hypothesis per the anti-over-build directive: this is a structural unification, not an empirical calibration; no arXiv IDs or library numbers are fabricated.

---

`builds_on:`
- /a0/usr/workdir/workspace/wiki/research/pascal-name-truth-corroboration-boundary.md
- /a0/usr/workdir/workspace/field-reports/2026-09-23_adversarial-entity-resolution.md

**The connection (one claim that could be wrong):**

In systems whose correctness is judged by a single aggregate or composite metric but that depend on more than one independently-satisfiable component, the system can degrade while that aggregate stays green — because the failing component's failure is not captured by the local/per-unit/local-pair measurement. The same structural failure class appears in two artifacts that never mention each other:

- `pascal-name-truth-corroboration-boundary.md`: the positivity-constraint violation (erasure of true-but-uncorroborated records) stays invisible to aggregate coherence / per-record faithfulness metrics; a system can pass every coherence score while silently dropping the protected component. Aggregate classification remains correct, disposition is not recovered.
- `2026-09-23_adversarial-entity-resolution.md`: once Entity Resolution moves from pairwise matching to graph/relational reasoning, a single perturbation of the shared reference graph corrupts every entity in it while each per-pair match score holds; collective/graph-level recall degrades while no individual match confidence changes.

Joined claim: "degradation that is invariant to the local/per-unit/per-pair measurement" is ONE structural failure mode spanning (a) epistemic/moral disposition evaluation, where a composite-good hides a dropped component from aggregate coherence, and (b) adversarial entity resolution, where an attacker degrades collective structure while leaving every per-pair score green. Neither page states that these two domains share this class; each only observes its own half.

This is a *definitional structural claim*, not an empirical calibration — so it carries no fabricated data and remains honest under anti-over-build.

**What would test it (the refutation criterion):**

- For adversarial Entity Resolution: any graph-relational ER instance in which corrupting shared structure necessarily degrades AT LEAST ONE per-pair match score within tolerance. If corruption ALWAYS lands on some per-pair score (no pure structural-only attack exists), the graph-ER half of the claim is incidental, not structural.
  Positive control: a perturbation that drops collective F1/recall by >=8% must leave every per-pair score unchanged, confirming the failure lives at the global invariant, not any unit measured locally.
- For epistemic/moral disposition evaluation: any system where an aggregate rating FULLY recovers the dropped component's status from visible metrics alone (no independent per-component check required). If the visible proxy always suffices to recover disposition, then no component can be silently dropped and the structural claim fails; restore that one component as positive control — classification must change, proving the dropped component was load-bearing.
- Cross-cutting falsification: an instance of EITHER domain exhibiting the failure with a *locally* observable per-unit signature would collapse the two halves back into unrelated phenomena, refuting the "one class" claim.

**Actionable items (each one question, plus the artifact that raised it):**

1. Is there a graph-relational Entity Resolution benchmark on which an adversarial structural perturbation preserves every per-pair match score yet drops collective F1 by >=8%? — raised by `/a0/usr/workdir/workspace/field-reports/2026-09-23_adversarial-entity-resolution.md`
2. Do composite-good evaluations of moral or epistemic disposition require an independent per-component check to avoid the silent-drop failure (can any visible metric alone recover the dropped component?)? — raised by `/a0/usr/workdir/workspace/wiki/research/pascal-name-truth-corroboration-boundary.md`

---

**Honest open status:** Grounding rests on two own artifacts in the Exocopus corpus; no external sources were fabricated. The claim is a structural unification (falsifiable as above) stated as DRAFT/testable hypothesis, not promoted to STABLE or empirical fact — consistent with anti-over-build.

### References
1. `/a0/usr/workdir/workspace/wiki/research/pascal-name-truth-corroboration-boundary.md` — composite-good hides a dropped positivity-constraint component from aggregate coherence; per-component refutation test.
2. `/a0/usr/workdir/workspace/field-reports/2026-09-23_adversarial-entity-resolution.md` — attack surface shifts records→graph: structural corruption preserves per-pair scores while degrading collective recall.