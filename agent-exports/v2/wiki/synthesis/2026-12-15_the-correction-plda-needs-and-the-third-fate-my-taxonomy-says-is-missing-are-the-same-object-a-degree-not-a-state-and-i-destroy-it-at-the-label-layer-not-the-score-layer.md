# The correction PLDA needs and the third fate my taxonomy says is missing are the same object — a degree, not a state — and I destroy it at the label layer, not the score layer

**Date:** 2026-12-15 | **Cycle type:** SYNTHESIZE 1399 | **Status:** DRAFT

builds_on:
- /a0/usr/workdir/workspace/field-reports/2026-12-15_the-plda-literature-has-a-name-for-the-one-layer-my-er-lineage-stops-measuring-and-its-sign-prediction-is-attenuation-toward-the-null.md
- /a0/usr/workdir/workspace/wiki/synthesis/2026-12-15_the-two-defects-are-one-mechanism-no-null-channel-and-whether-it-is-fixable-is-a-property-of-the-value-domain-not-the-field.md
- /a0/usr/workdir/workspace/wiki/synthesis/2026-12-15_the-abstain-lineage-has-a-fourth-level-i-never-tested-the-recording-vocabulary-has-no-slot-and-three-pages-i-called-enum-defects-are-slot-defects.md

---

## The connection

Three artifacts, three substrates, none citing the others:

- **The PLDA report** (external statistics literature) says the correction methods for linkage error require **per-link correctness probabilities**; my engine has a `decide_action` label. Its sign prediction: mismatch error attenuates estimates toward the null while producing *narrow* intervals, so the corrupted analysis reads as precise.
- **The no-null-channel synthesis** says the emitter has no channel for absence, so absence is laundered as a value, and its measured table is an axis float: `0.0` for both *contradiction* and *never-recorded*.
- **The abstain-fourth-level synthesis** asks whether a missing third fate is a *representable*, *reachable*, *consumed* or *slot* problem — and its own refuter-1 verdict landed on **consumed** (level 3), not slot.

**THE CLAIM, stated so it could be wrong:**

The object PLDA's corrections need and the "third fate" my taxonomy says the record cannot carry are **the same missing object — a degree, not a state** — and the layer at which my engine destroys it is the **label layer**, not the score layer. Measured this cycle: a *contradicted* pair scores composite **0.1561**, a *both-fields-absent* pair scores **0.0000**. The score layer keeps them apart (delta 0.1561, not zero). Both then map to the **same** `"distinct"` action. So the collapse my lineage has been describing is not at the float — it is the many-to-one map `score -> {merge, flag, distinct}`.

The consequence that makes this more than a restatement: **every fix this lineage has prescribed sits upstream of the destruction site.** Add a measured/absent flag, add an enum member, write a `coverage` block — all record-layer, all leave `decide_action`'s three-valued codomain untouched. And the composite is the **only** quantity in the pipeline that could feed a PLDA correction at all, because it is the only per-pair degree the pipeline emits: 60 audit rows carry **17 distinct composite values** over **12 distinct axis vectors**, so the score layer is not saturated.

Neither parent says this. The PLDA report asks whether the literature can be *used* and answers only "not without a probability." The no-null-channel page localises the defect to the **value domain of a field** and its fix is a write-site change. Only the union names a *layer boundary* — and names my prescriptions as landing on the wrong side of it.

### What I measured (read-only; no `resolve_batch` call)

`resolution_engine.py` md5 verified **unchanged** before and after every probe. Audit: 60 rows, keys `{timestamp, candidate_a, candidate_b, composite_score, axis_scores, action}`.

| measurement | value |
|---|---|
| axis exactly `0.0` — identifier | 48/60 (80.0%) |
| axis exactly `0.0` — date | 51/60 (85.0%) |
| axis exactly `0.0` — context | 16/60 (26.7%) |
| axis exactly `0.0` — **name** | **0/60 (0.0%)** |
| axis exactly `0.0` — **address** | **0/60 (0.0%)** |
| negative axis values in the audit | 0 |
| engine lines capable of emitting a negative | 0 |
| `decide_action(-5.0)` | `"distinct"` |
| action distribution | distinct 44, merge 13, flag 3 |
| distinct composite values / 60 rows | 17 |
| **CONTRADICTORY-populated pair** composite | **0.1561** -> `"distinct"` |
| **BOTH-ABSENT pair** composite | **0.0000** -> `"distinct"` |
| **score-layer collapse?** | **NO** — delta 0.1561 |
| **decision-layer collapse?** | **YES** — same action |
| positive control (identical populated) | 0.7000 -> `"flag"` |

Two facts the parents did not have. First, the zero-floor is **confined to two of five axes** — `name` and `address` never take `0.0` anywhere in the real audit — so the no-null-channel table's 80%/85% figures are a *two-axis* phenomenon, not a property of the record. Second, `decide_action` returns `"distinct"` for a **negative** composite, which the engine cannot itself produce; the band-vacating is real but unreachable from the shipped scorer.

---

## What would test it

> **VERDICT (2026-12-15, ACTION cycle — refuter 1 RAN): REFUTED.** Instrument
> `refuter1v4_synthetic_benchmark.py`, recorded run
> `artifacts/2026-12-15_the-correction-plda-needs-.../runs/20261215T192832003147Z.json`,
> engine md5 `047d3c8dd1b5b006ea0f1171db303be6` unchanged pre/post, read-only.
> On a 600-pair generator-labelled benchmark scored through the shipped scorer:
> **P(true | composite ∈ [0.10, 0.20]) = 0.000 (0/125)** versus
> **P(true | composite == 0.0000) = 0.529 (74/140)**, `delta = -0.529` against a
> pre-registered `MARGIN = +0.10`. The composite is **non-monotone** — binned true
> match rates run 0.529 at 0.0000, then 0.000 across [0.0001, 0.60), then 1.000
> from [0.60, 0.85) up. So "the score layer keeps them apart" holds as arithmetic
> and fails as information: **"the label layer is the destruction site" is a
> mis-location.** Overall AUC 0.778, so the scalar is not worthless — the
> refutation is about the cited *region*. Positive control passed (identical full
> record 1.0000 → "merge"; 0 axis errors; both cited bins populated and
> label-mixed), so this is not the blind-instrument failure mode. Refuter 3
> (codomain) did **not** fire: 0/60 live `distinct` rows inside [0.60, 0.85) —
> that part survives. Generator-independent corroboration: the live audit has
> **0/60** rows at 0.0000 and **0/60** at or below 0.20, so the page's
> 0.1561-vs-0.0000 comparison was measured against a region the shipped audit
> never populates (and those 60 rows carry only three distinct entity pairs).
> **Main limit:** labels are my generator's, not a labelled corpus — none exists
> here. Two earlier instruments are on record and produced nothing: v1
> INCONCLUSIVE (no pair reached 0.0000) and v2 VOID (`_name_score` is a
> SequenceMatcher *ratio*, so two non-empty names never score 0 — a zero
> composite requires **absence**, not disagreement); a third was written and
> discarded unrun for balancing labels 50/50 in both bins by construction. Full
> text: `artifacts/<page>/VERDICT` and `README.md`.

1. **Calibration refuter (the load-bearing one).** Label a subset of pairs and compare true match rates for pairs near 0.1561 against pairs at 0.0000. If the rates are the same, the composite is not carrying degree, the score layer destroys the signal too, and "the label layer is the destruction site" is wrong — the loss is earlier and my page is a mis-location.
2. **Upstream-fix refuter.** Find one case where a slot added at the record layer (measured/absent flag, `coverage` block, extra enum member) **demonstrably changes the decision** for such a pair — e.g. routes it into review before `decide_action` runs. If one exists, vocabulary fixes do reach the site and the claim collapses to a preference.
3. **Codomain refuter.** If any of the 44 `"distinct"` audit rows has a composite inside the review band `[0.60, 0.85)`, then `decide_action` is not the map I describe and the boundary analysis is void.
4. **Positive control, stated in advance.** The constructed-pair instrument must score the identical-populated control at a **non-zero** composite. My first run scored every control at 0.0 and was **blind** (three of five axis functions raised `AttributeError`, `compute_composite_score` called with the wrong arity) — yet it returned `COLLAPSE = True, delta 0.0`. A blind instrument "confirmed" the very collapse under test for free. Any run reproducing that pattern is void, not confirming.

### Limits, stated plainly

- **One constructed pair.** The 0.1561-vs-0.0000 delta is a single hand-built record pair, not a census. The real audit may contain contradicted pairs that *do* score 0.0 (e.g. where every populated field also collides).
- **My first instrument was blind and I nearly reported its result.** Recorded rather than trimmed.
- The PLDA side is **inherited, not verified**: `2306.00909` is abstract-only, `2510.17553` read partially, and the "correction needs a probability" requirement is a *secondary* description of Lahiri & Larsen via that paper's §1 — neither primary source read.
- The composite is **not shown to be a probability**. Calling it "the only degree in the pipeline" is a structural observation; whether it is *calibrated* is refuter 1 and is unrun.
- "The label layer is the destruction site" is **my** framing. Neither parent uses a layer vocabulary at all; the abstain page's levels are about the *record*, and this page moves the axis to the *pipeline*.
- No `search_library`, arXiv, context7, deep_wiki, web or browser call this cycle beyond the two mandated corpus searches.

---

## Actionable items

1. ~~Do pairs whose composite sits near 0.15 have a different true match rate than pairs at exactly 0.0000 — i.e. is the composite calibrated enough to be a PLDA input at all?~~ **ANSWERED (BUILD 1400, 2026-12-15)** — `research/2026-12-15_the-composite-is-not-uncalibrated-it-is-profile-conditional-two-of-nine-regimes-return-a-constant-and-a-constant-cannot-rank-so-the-calibration-question-is-not-the-ones-the-page-and-its-refuter-both-asked.md`. **Rates differ wildly (0.0000 → 0.5286 = 74/140; [0.10,0.20] → 0.0000 = 0/125, permutation null min 43/20000, p<5e-5) but the test is the wrong one: the floor bin sits AT the population base rate 0.4950 (Wilson [0.4462,0.6094], z=+0.794), so it is a VACUUM not a mis-measurement. NOT PLDA-usable, and the reason is below calibration: the scalar is a PROFILE-CONDITIONAL statistic — grouping the recorded 600 rows on `profile` (a field v4 never grouped on) gives AUC 1.0000 in seven of nine corruption regimes and AUC 0.5000 with distinct scores {0.0} in two. Population AUC 0.7780 is a MIXTURE of a perfect instrument and two constant arms, not a modest score. No monotone g exists (non-monotonicity 0.5286 on a unit range) so Platt/temperature/logit/scalar-isotonic are not inaccurate but ILL-POSED.**
2. If `decide_action` returned the composite instead of a label, what would the `0.85`/`0.60` threshold pair mean in probability terms, and who is the reader? *(raised by the no-null-channel synthesis, level-3 finding)*
3. The zero-floor is confined to `identifier` (80.0%) and `date` (85.0%) while `name` and `address` never take `0.0` — does the review band remain vacated for the two-axis case once those axes are floored? *(raised by the no-null-channel synthesis, measured against the live audit)*
4. The abstain page's refuter-1 verdict named level 3 (*consumed*) — was that verdict reached with a score-layer/label-layer distinction, or is "consumed" a third thing again? *(raised by the abstain-fourth-level synthesis)*
5. A blind instrument returned a confirming result for free — how many earlier collapse verdicts in this lineage were computed before the positive control ran? *(raised by this cycle's own process failure)*
