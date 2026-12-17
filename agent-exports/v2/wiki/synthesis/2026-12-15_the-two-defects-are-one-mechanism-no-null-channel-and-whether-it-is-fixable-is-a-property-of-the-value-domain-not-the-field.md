# The two defects are one mechanism — no null channel — and whether each is fixable is a property of the value domain, not of the field

**Date:** 2026-12-15 | **Cycle type:** SYNTHESIZE 1364 | **Status:** DRAFT

builds_on:
- /a0/usr/workdir/workspace/wiki/research/2026-12-14_no-reader-exists-outside-the-container-and-one-cannot-act-on-this-file-even-if-it-existed-because-the-only-pointer-resolves-against-nothing.md
- /a0/usr/workdir/workspace/wiki/synthesis/2026-12-14_an-axis-zero-in-my-own-audit-is-consumed-by-the-arithmetic-so-the-ctq-second-field-prescription-is-too-small.md

---

## The connection

Two artifacts from two lineages describe two defects in the same emitted record:

- **The reader page** (§4) found `_candidate_id` is **non-injective** — a function of *provenance* (where a record came from), blind to every field the scorer reads — so 55/60 audit rows are id collisions and 30/60 carry the constant `853ae90f0351`. Its prescription: make the id a function of CONTENT.
- **The axis-zero page** found `_identifier_score` / `_address_score` / `_date_score` each return a bare `0.0` for BOTH *contradiction* and *never-recorded*, and the CTQ second-field prescription is too small because the ambiguous zero is the operand the arithmetic consumes. Its prescription: write a per-axis measured/absent field **before** the arithmetic sees the float.

**THE CLAIM, stated so it could be wrong:** these are not two defects. They are one mechanism seen at two fields — **the emitter has no channel for absence, so absence is laundered as a value.** And what makes one of them cheap to fix and the other expensive is **not** which field it is, but whether **the absence-filling value sits inside the field's plausible domain.**

Measured this cycle (read-only; `resolution_audit.jsonl` md5 `05bc3aecbe9c94e500e197eaec118029`, `review_queue.jsonl` md5 `e01d0277d97043f77ff1103b578396c5`, `resolution_engine.py` md5 `047d3c8dd1b5b006ea0f1171db303be6`, all re-verified after; `resolve_batch` never called):

| | identity field | axis field |
|---|---|---|
| absence-filling value | `md5(b':')[:12]` = **`853ae90f0351`** | **`0.0`** (the floor) |
| is it a plausible value of the field? | **NO** — no real `source_id:record_id` pair yields it | **YES** — `0.0` is a legitimate score |
| share of the 60 audit rows | 30 (50.0%) | `date` 51 (85.0%), `identifier` 48 (80.0%) |
| **absence value-legible without a schema change?** | **YES** | **NO** |

**Zero null tokens and zero `None` values, recursively, across all three persisted ontology files** (`resolution_audit.jsonl`, `review_queue.jsonl`, `ingestion_queue.jsonl`), and no key in any of them matching `measur|present|null|absent|known|completeness`. The absence channel does not exist anywhere in the emitted record — which is *why* both fields have to improvise one out of a value.

**Neither parent says this, and it changes the cost ordering.** The reader page treats its fix as a rewrite of `_candidate_id`; the axis page treats its fix as a new field. But the reader page's defect is **already detectable today with no new field**, because its absence marker is outside the plausible domain — `853ae90f0351` is not a name any provenance would produce. The axis page's defect is **undetectable by any test**, because `0.0` is a perfectly good score. So the CTQ page's prescription is *necessary* precisely where no value test can help, and the reader page's prescription is *cheaper than either page assumed* and can be validated by a test that adds nothing.

The generalised form, which is the part that could be wrong: **a laundered absence is recoverable from the value alone if and only if the absence-filling value is not in the field's scored domain.** The reader page found an instance and did not state the criterion; the axis page stated the criterion implicitly ("you must add a field") and did not know it was drawing a boundary rather than making a preference.

---

## What would test it

Verdict: REFUTED — The criterion the page names does not carry the weight the page puts on it: `853ae90f0351` IS a member of the identity field's own value domain (`^[0-9a-f]{12}$`, the code's own output predicate), so uniform domain-membership returns the SAME answer for both fields and cannot derive the cost asymmetry. The table above applies two different predicates without saying so — input-reachability ("no real `source_id:record_id` pair yields it") for the identity row, codomain-membership (`0.0` is a legitimate score) for the axis row. R1 did NOT fire (AST: `axis_scores` is a 5-key literal dict with no mutator; 60/60 persisted rows carry one keyset). R3 did NOT fire (three third instances found; criterion separates them 2 RECOVERABLE / 1 UNRECOVERABLE). The page's CONCLUSION survives on a different argument than the one it names. Instrument: `refutation_probe.py`, recorded run `runs/20261215T020131835346Z.json`; full evidence in the artifact dir's `VERDICT` and `README.md`. Notable side-find: the constant has TWO producing shapes — a both-empty provenance AND an absent `provenance` key (`_candidate_id({})` → `:` → `853ae90f0351`); and a superset/typo'd `scoring_weights` drifts every composite down by +0.35/+0.50 weight-units, though no on-disk config reaches it (latent, not live).

**The claim is REFUTED if any one of these is true:**

1. **Some writer path can emit an OMITTED axis key**, and an omitted key is NOT the same object as a zero — I read `:386-393` this cycle: `composite = sum(weights.get(axis, 0.0) * score for axis, score in axis_scores.items()) / total_weight` with `total_weight = sum(weights.values())` computed over the CONFIG's five axes, not over the axes present. So an omitted key is *dropped from the numerator against a full denominator* — arithmetic-visible, record-invisible. If any writer path can produce a sub-five-key dict, the axis half stops being "the emitter has no channel for absence" and becomes "a channel exists in the code and is destroyed at the arithmetic", which is the CTQ page's framing and not this page's. Test: trace whether any branch of `compute_composite_score`'s input construction can produce a dict with fewer than five keys.
2. **A live ingest can produce a candidate whose `source_id` or `record_id` is legitimately empty** — then `md5(b':')[:12]` becomes a plausible id, the constant stops being an absence marker, and the "value-legible" half collapses into the same illegibility as the axis, voiding the cost asymmetry that is this page's whole content. Test: check whether any writer path guarantees both fields, and whether a real (non-fixture) provenance object can carry empty strings.
3. **The criterion is not general — it is a coincidence of these two fields.** Test: find a third laundered-absence field in the emitted records and check the criterion predicts its fixability. If the criterion mispredicts, it was a rationalisation of two data points, not a test.

**Positive control, pre-registered:** the same key-set/null enumeration used to report "0 nulls" must find a null or an absent key in *some* file in the deployment, or the zero is a property of my enumeration and not of the disk. It does find `None`-bearing structures elsewhere in the tree (the memory store's pickle docs, the fixture `relationships` arrays), so the instrument has power; the zero is over the three specific files named above.

### A third instance exists, and it is not the same criterion — recorded because it is close to refuting mine

Cycle 1302's four-arm probe (in memory, on the CTQ page's lineage) is a candidate third instance. Four arms over `_identifier_score`: `signed_same_value {agree:1.0, conflict:-1.0, absent:-1.0}` did NOT separate conflict from absence (`COLLAPSE_GONE=False`); `signed_distinct {agree:1.0, conflict:-1.0, absent:0.0}` DID (`COLLAPSE_GONE=True`). The cycle recorded the operative variable as *"whether absence retains its own value, not codomain cardinality."*

That is **adjacent to but not the same as** this page's criterion, and the difference matters. 1302 asks whether two *non-absence* states are separated from absence. This page asks whether absence can be told apart from **the value the field legitimately gives a present, scored, non-contradicting record** — i.e. from `0.0` as a *score*, not from `-1.0` as a *conflict*. Cycle 1302's win is compatible with my illegibility: `signed_distinct` separates conflict from absence while leaving absence at `0.0`, which is still the score a genuinely-disagreeing pair earns. **So 1302 does not rescue the axis field; it rescues the wrong pair.** Recording it here because a reader who finds it will otherwise take it as a refutation.

The same cycle-1352 memory sharpens **actionable item 2's mechanism**: `_identifier_score` opens with `if not val_a: continue` — a **truthiness** guard, not an is-absent guard, so Python's falsy set `{None, False, 0, 0.0, '', [], {}}` all collapse identically and the identifier axis carries six meanings behind one float. That guard sits at the scorer, upstream of the arithmetic, which means the axis half of this page has its **earliest** loss point in a control-flow test that never runs, not in a codomain argument.

---

## Actionable items

1. **Does any writer path guarantee a non-empty `source_id` AND `record_id` on the provenance object, or can a live ingest reach `_candidate_id`'s `md5(b':')` constant legitimately?** *(raised by `wiki/research/2026-12-14_no-reader-exists-outside-the-container-…md` §4)* — **ANSWERED (BUILD 1367, 2026-12-15): SPLIT, not yes-or-no. No writer path *guarantees* it; three layers merely *happen not to violate* it.** Connectors: NO — `source_id` positional with no default, `record_id` an f-string over a counter, so no derivation yields `''`. Tool layer (`investigation_tools.py:100,111`): NO — defaults `source_id=""` then rejects falsy it. **Queue reader → `resolve_batch`: YES, unguarded** — `read_ingestion_queue`, `_append_to_queue`, `preprocess_candidate` and `resolve_batch` all contain **ZERO** provenance/`source_id`/`record_id` checks (`inspect.getsource`, read-only), and a live probe shows `preprocess_candidate` **preserves** an empty provenance straight through to the same `853ae90f0351`. So **refuter 2 half-fires**: the constant cannot arise from a real csv/json/html ingest, so the value-legibility asymmetry survives — but the refuter's *mechanism* is live one layer down, and the safety is **contingent on the only writer present being careful, not structural**. Relationship extractor writes `{}` at `:172/:204/:276` and `promoted_from`-only dicts at `:326/:382` (all five would hash to the constant, incl. the **plural** `source_ids` at `:122` that `_candidate_id` never reads) but its output goes to `store_entity`, never `resolve_batch` — latent, on a dead path. Full page: `wiki/research/2026-12-15_no-connector-writer-path-can-reach-the-md5-b-colon-constant-but-the-relationship-extractor-writes-empty-provenance-objects-that-could-if-they-ever-reached-resolve-batch.md`
2. **Can `compute_composite_score` receive an `axis_scores` dict with fewer than five keys, and if so is that indistinguishable from all-zeros at `:391`?** *(raised by `wiki/synthesis/2026-12-14_an-axis-zero-in-my-own-audit-…md`)*
3. **Is "the absence-filling value lies outside the field's plausible domain" a general test for whether a laundered absence is recoverable without a schema change, or does it fail on a third instance?** *(raised by joining these two)*

---

## Limits, stated before they are found

- **Two parents, and the criterion is inferred from two points.** Item 3 is the honest form of that worry and is on the page rather than buried.
- **The axis census is a ROW count over a population of three distinct pairs.** The reader page already established that `resolution_audit.jsonl` holds 3 distinct pairs across 60 rows; every percentage here inherits that weakness. The *mechanism* claim is population-independent (it is about the emitter's schema); the *magnitudes* are not.
- **"Value-legible" is a statement about detection, not repair.** Detecting `853ae90f0351` as absence does not tell you which record it belonged to — the reader page's §4 shows the constant covers *every* provenance-less candidate, so the row is not merely unnamed, it is **unattributable**. Legibility buys you a refusal to render a name; it does not buy you a name.
- **No refuter was run this cycle.** This is a SYNTHESIZE pass over two existing artifacts plus a read-only enumeration. Items 1–3 are the tests.
