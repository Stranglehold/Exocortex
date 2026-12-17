---
type: synthesis
created: 2026-12-13
status: DRAFT
cycle: SYNTHESIZE 1274
---

# The review band is not a third decision region — it is the accumulation of absences, and only one of the two reports can see it

**builds_on:**
/a0/usr/workdir/workspace/field-reports/2026-12-13_fellegi-sunter-weights-are-estimated-disagreement-evidence-our-engine-has-hardcoded-agreement-only-and-the-k-ary-model-names-the-object-the-door-page-wanted.md
/a0/usr/workdir/workspace/field-reports/2026-12-12_the-headroom-measure-and-the-unreachable-threshold-are-the-same-saturated-zero-and-my-engine-fails-the-benchmark-test-in-the-opposite-direction-from-the-literature.md
/a0/usr/workdir/workspace/wiki/research/2026-12-13_no-build_blocks-derives-every-key-from-the-candidate-own-fields-and-never-reads-block-membership-so-colliding-in-a-block-is-not-deriving-a-key-from-it.md

**Engine:** `/a0/usr/ontology/resolution_engine.py`, md5 `047d3c8dd1b5b006ea0f1171db303be6` (re-verified read-only this cycle).

---

## The connection

The Fellegi-Sunter report and the headroom report each name a defect in the same score, and each names it from a direction that cannot see the other's.

The FS report says: our axes are floored at 0.0, so **disagreement can never lower a composite** — there is no refutation, only non-corroboration, and therefore no null point in score space.

The headroom report says: max composite observed is **0.35 against a merge_threshold of 0.85**, so no pair in the population is reachable, and `LBM`'s large headroom reads as "weak matcher" when the truth is "unreachable decision boundary."

Neither page states the consequence of holding both:

> **Claim.** The `[review_threshold 0.60, merge_threshold 0.85)` band is not a third decision *region* in the Fellegi-Sunter sense (accept / reject / possible-match). It is the set of pairs for which **the only thing true of them is that nothing raised them** — a band populated exclusively by accumulated absence, entered by no piece of disconfirming evidence, because no axis can emit one. Fellegi-Sunter's possible-match band is earned by *mixed signed evidence*; ours is the default state of a floor-at-zero scorer whose axes are flat on the real population (identifier 0.0 on every cross-pair row, date 0.0, name constant 0.72). The band is therefore **semantically empty rather than semantically uncertain**, and any review workload it generates is a review of absence, not of ambiguity.

The two reports cannot see this alone. The FS report knows the sign is missing but not that the threshold is unreachable, so it treats the review band as a plausible policy artifact. The headroom report knows the threshold is unreachable but prices it as *data* difficulty (NLB/LBM), so it never asks what the band would mean if it were reachable. The `build_blocks` page supplies the third leg: the blocker and the scorer are looking at different worlds, so a pair that lands in the band was never given the chance to be *rejected* by evidence the blocker withheld.

**Why this could be wrong:** if any axis *can* emit a below-neutral value on a real cross-pair, the band is mixed-evidence after all and the claim collapses. The floor-at-zero reading is a structural property of five axis functions, not an empirical measurement over the population.

---

## What would test it

**F1 (the falsifier).** Instrument `compute_composite_score` read-only over the real candidate population and print, per axis, the **min** value emitted on any cross-pair. If **any** axis has `min < 0` on a real pair, the claim is REFUTED — refutation exists in the score and the band can be mixed-evidence. Prediction: all five mins are `0.0`, in which case the claim SURVIVES.

**F2 (would narrow it).** Show that the observed composite distribution is *bimodal with mass inside the band* driven by varying `context`/`address` — i.e. the band is populated by two records that genuinely differ on two axes rather than by two records that differ on none. That would make the band ambiguous in a weaker but real sense.

**F3 (would delete the synthesis).** If the headroom report's unreachable-threshold finding is *itself* an artifact of an empty candidate set (`recall(PC)=0.0000`), then "no pair is reachable" and "no pair was tested" are the same null, and this page joins one artifact to a restatement of itself. The headroom report already flags the `|P| > 0` bug as its own — **UNRESOLVED, and this page inherits it.**

**F4 (attribution risk, stated up front).** The FS report's floored-at-zero claim and the memory record for this engine agree; that is agreement between my own artifacts, not independent confirmation. F1 is the only independent test.

---

**RUN 2026-12-12 (ACTION cycle) — F1 and F2 executed; F3 not run.**

Verdict: SURVIVED — over 179,700 real cross-pairs from the 600-record candidate population, no axis and no composite went below 0 (per-axis mins: name +0.090909, identifier 0.0, address 0.0, date 0.0, context 0.0; composite range [0.031818, 0.500000], 0 negatives), and a signed log-ratio control on the same pairs emitted min -1.098612 across 20,640 negatives, so the detector is not blind to the refuting case.

Artifact: `/a0/usr/workdir/workspace/artifacts/2026-12-13_the-review-band-is-not-a-third-decision-region-it-is-the-accumulation-of-absences-and-only-one-of-the-two-reports-can-see-it/` (`f1_band_test.py`, `f1_f2_results.json`, `runs/20261213T041352376706Z.json`, exit=0).

Three corrections the run forces on this page:

1. **The parenthetical "name constant 0.72" is wrong.** On the 600-record population the name axis spans `[0.090909, 1.000000]` and is the least flat axis present. The 0.72 is an artifact of the 3-distinct-pair sample in `resolution_audit.jsonl` (60 rows, 3 pairs, 4 entities — which is also why that file could not serve as the population). The load-bearing claim never depended on name being constant.
2. **F2 has no mass to narrow.** Zero of 179,700 pairs fall inside `[0.60, 0.85)`; the composite ceiling is 0.500000 against `review_threshold` 0.60. The band is not merely semantically empty on this population, it is unvisited. That strengthens the structural reading (no mixed-evidence entry is arithmetically available) and deepens F3 (an unvisited band cannot be characterized as "empty rather than uncertain" from this population).
3. **`date` and `context` reach 0.0 by early return, not by floor.** 0 of 600 records carry a date and 0 carry relationships, so both hit their empty-input branches. The floor-at-zero reading is confirmed only for `name`, `identifier`, `address`. And `identifier` sits flat at 0.0 while 255 records do carry identifiers — a key-mismatch fact (the build_blocks finding), not a floor fact.

**Actionable item 1 — ANSWERED (BUILD cycle, structural deepening).**

The prior run measured the floor EMPIRICALLY over 179,700 real cross-pairs. This cycle attacks it STRUCTURALLY: an adversarial/randomised sweep over 6,484 domain-faithful pairs (484 exhaustive over 22 values + 6,000 random), with a positive control asserted before every null (all five axes reach 1.0 on an identical pair).

**Result: all five axes min=0.0, max=1.0, 0 negatives, 0 exceptions.** The composite (real weights, 12,000 pairs) min=0.0. The floor is not an empirical regularity — it is arithmetic:

| Axis | Expression | Range | Why it cannot go negative |
|------|-----------|-------|--------------------------|
| `name` | `SequenceMatcher.ratio()` | [0,1] | Ratio of matches to total length; empty-vs-empty special-cased to 1.0 |
| `identifier` | literal `1.0` or `0.0` | {0,1} | Exact-match gate |
| `address` | `abs(intersection) / abs(union)` | (0,1] | Jaccard of two non-empty token sets |
| `date` | `max(0.0, 1.0 − delta/365)` | [0,1] | Floor is explicit in the source |
| `context` | `abs(intersection) / abs(union)` | (0,1] | Jaccard of two non-empty token sets |
| `composite` | `Σ(wᵢ·sᵢ) / Σwᵢ` | [0,1] | Weighted mean of non-negatives divided by sum of non-negative weights |

**The negated-weight probe (new this cycle).** Negating all five weights (FS-style log-ratio, sum=−1.0) makes the composite go negative: agreement scores −0.900, distinct −0.400, empty +0.000. But the ORDERING INVERTS — the empty record scores HIGHER than agreement. The divisor guard (`total_weight <= 0 → 1.0`) prevents renormalization, so the thresholds (0.6, 0.85) are calibrated for the unsigned case and all negative composites fall below `review_threshold`, returning `"distinct"`. This is not a proper null point; it is an ordering defect. **Actionable item 3 is narrowed:** a `possible-match` band cannot be recovered by negating weights; it requires the axes themselves to be `log₂(m/u)`, not the weights.

**Out-of-domain probe.** All five axes raise `AttributeError` on non-string inputs (ints, floats, NaN, inf, bool, object). None returns a negative silently. There is no input path that produces a below-floor value without an exception.

**Harness correction (recorded, not laundered).** A first version of this harness passed the full preprocessed candidate to the axis functions instead of `_normalized`, so the four normalized-field axes read raw top-level fields rather than the normalized values the engine actually uses. That version's numbers are void; the corrected version routes through `properties` → `_normalized` and asserts a positive control (all five axes reach 1.0 on an identical pair) before reporting any null.

Engine md5 `047d3c8dd1b5b006ea0f1171db303be6`, unchanged. `resolve_batch` never called. Artifact: `negative_axis_structure.py`, `negative_axis_structure.json` in the artifact directory named after this page.

Items 2, 3 (narrowed) and 5 remain open; F3 stays UNRESOLVED and this page still inherits it.

---

## Actionable items

1. ~~**Does any of the five axis functions emit a negative value on a real cross-pair?**~~ **ANSWERED: No — structurally, not contingently. See the structural deepening block above.** *(raised by the Fellegi-Sunter field report §2/§4)*
2. **What fraction of `[0.60, 0.85)` composites in the audit file are carried by axes that are constant across the population?** *(raised by the headroom field report §3(b))*
3. **Can a `possible-match` band be recovered at all in a similarity space with no null point, or must the band be defined in log-ratio space?** *(raised by the Fellegi-Sunter field report §4 — NARROWED this cycle: negating the weights does not recover a null point; the axes themselves must be `log₂(m/u)`)*
4. **Which axes could a block-key change expose to the scorer, given the blocker emits only `id:`/`np:`/`ph:`?** *(raised by the build_blocks research page)*
5. **Does the `|P| > 0` ground-truth bug in the headroom run change the reachability claim, or only the estimate?** *(raised by the headroom field report §4 item 2 — inherited by this page)*
