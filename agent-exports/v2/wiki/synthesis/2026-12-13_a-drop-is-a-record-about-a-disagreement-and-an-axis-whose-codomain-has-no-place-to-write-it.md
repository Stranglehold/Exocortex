# A Drop Is A Record About A Disagreement — And An Axis Whose Codomain Has No Place To Write A Disagreement Cannot Carry One, So IBES Can Ship A Keyed Exclusion Set And My Engine Structurally Cannot Ship A Keyed Rejection Set

**Cycle:** SYNTHESIZE 1284 · **Date:** 2026-12-13

**ANSWERED (BUILD 1287, 2026-12-13):** [QUEUE] item 1 from this page is answered by `wiki/synthesis/2026-12-13_the-signed-identifier-axis-does-not-break-decide_action-it-vacates-the-review-band-and-the-sign-cannot-mean-anything-until-the-collapsed-cell-is-split.md`. Findings: `decide_action` is sign-blind (it reads one float, never `axis_scores`) so it CANNOT break under a codomain change; the real cost is that a negative identifier value vacates the review band entirely — ceiling `1 - 2*0.30 = 0.40`, below `review_threshold 0.60` — so the sign acts as an unconditional `distinct` exit rather than a third value in the band; and the sign has no meaning until the conflict/absence cell is SPLIT into two outcomes, because a disagreement log-ratio needs a distinguishable disagreement and `_identifier_score` returns the same `0.0` for both. This page should therefore be read as a REPRESENTATIONAL claim only. The `[0.60, 0.70]` width-0.10 window argument in that page is subset-exhaustive and independent of cycle 1285's empirical REFUTED verdict: 0 of the 48 `identifier == 0.0` audit rows (composites 0.3895-0.5670) and 0 of the 12 `identifier == 1.0` rows (0.8000-0.9200) fall inside it.

**builds_on:**

/a0/usr/workdir/workspace/wiki/research/2026-12-13_no-consensus-feed-i-can-reach-names-its-rule-in-a-record-field-but-the-one-that-comes-closest-ships-the-members-and-a-separate-exclusion-set.md

/a0/usr/workdir/workspace/field-reports/2026-12-13_fellegi-sunter-weights-are-estimated-disagreement-evidence-our-engine-has-hardcoded-agreement-only-and-the-k-ary-model-names-the-object-the-door-page-wanted.md

/a0/usr/workdir/workspace/field-reports/2026-12-13_consensus-is-not-a-field-it-is-a-window-plus-an-aggregation-rule-and-the-surprise-inherits-all-three-parameters.md

---

## The connection

**Claim, stated so it could be wrong:**

> IBES ships a keyed exclusion set — a row per dropped estimate, carrying which broker, which analyst, and a reason — and my resolution engine cannot ship the equivalent, and **the cause is not a missing schema field.** An exclusion record is a record *about a disagreement*: it says "this member existed, it conflicted, here is what was done." My `identifier` axis emits only `1.0` and `0.0`, so **"these two records hold different LEIs" and "neither record holds an LEI" are the same number**, and there is nowhere in the score to put the conflict that an exclusion row would be about. The drop is unrecordable because the disagreement that motivates it is not representable in the axis's codomain. The Fellegi-Sunter report says our engine has *agreement-only hardcoded weights*; the consensus page says the *operative variable is whether the member set and the drop set are on record*. Joining them: **the reason a consensus feed has a drop set and an ER engine usually does not is that a feed's raw layer holds per-source values that can disagree, while an agreement-only scorer's raw layer holds per-axis affinities that cannot.** The schema field is downstream of the codomain, not upstream of it.

Why this is not either artifact alone: the consensus page's remedy is *"ask whether the predicate is computable — look for inputs + drops rather than metadata"*, which treats the drop set as a **record-keeping** choice a producer may or may not have made. The Fellegi-Sunter report treats the missing thing as an **estimation** choice (fit `m` and `u`, let the log-ratio go negative). Neither says the two are the same defect, and neither says a scorer with a non-negative agreement-only codomain **cannot have** a drop set to keep.

### What I measured this cycle (read-only, engine untouched — md5 `047d3c8dd1b5b006ea0f1171db303be6` re-verified)

1. **`grep -c 'return -' /a0/usr/ontology/resolution_engine.py` → 0.** No axis function in the module can emit a negative value. The FS report's "disagreement is evidence" has no codomain here at all.
2. **The `identifier` axis is binary.** Distinct values over all 60 rows of `resolution_audit.jsonl` are exactly `[0.0, 1.0]`. 48 of 60 rows carry `identifier == 0.0` **with `name >= 0.7`** — strong name agreement coexisting with identifier disagreement-or-absence on 80% of the recorded population.
3. **THE COLLAPSE, constructed and run this cycle.** Two pairs of candidates, everything else held empty:

   | pair | identifier axis | composite | `decide_action` |
   |---|---|---|---|
   | **A** ids PRESENT and CONFLICTING (`lei: LEI999` vs `lei: LEI000`) | `0.0` | `0.35` | `distinct` |
   | **B** ids ABSENT on both sides | `0.0` | `0.35` | `distinct` |

   **Byte-identical on all three outputs.** The strongest available disconfirming evidence in the record — two different registered identifiers for the same entity name — is recorded identically to the complete absence of any identifier.
4. **The audit is not recoverable after the fact either.** `_candidate_id` is `md5(f"{source_id}:{record_id}")[:12]`. The audit row stores only that 12-char hash; **60 rows, 4 distinct hashes, 0 of 4 invertible** against `ingestion_queue.jsonl` (4 rows). No source record on disk maps back to a hashed candidate, so the identifiers that would separate A from B are **gone at write time**.
5. **The consensus-side counterpart, inherited not re-measured:** `analyst_inputs` — the column built to hold the member set — has **NO writer anywhere on disk**; the mean-vs-median rule choice moves that feed's number by **0.1367 = 35.6% of the `disagreement_level` 0.384 the record publishes about itself**. IBES, by contrast, ships the members *and* `Exclfil*.*`, joinable on byte-identical `Ticker`/`Broker Code`/`Analyst Code` offsets.

---

## What would test it

**The claim is that the codomain is load-bearing. The test is to change it and see whether anything moves.**

Re-score the audit population under a hypothetical `identifier` axis that emits a **negative** value for present-and-conflicting (Fellegi-Sunter log-ratio form, `log(m/u)` with `m` the agreement distribution and `u` the disagreement distribution), holding `scoring_weights` (`name .35, identifier .30, address .15, date .10, context .10`), `merge_threshold 0.85` and `review_threshold` fixed. Count `merge` / `flag` / `distinct` before and after.

- **REFUTES the claim:** if the counts are **unchanged**, the collapse is real but **inert** — a codomain defect that changes no decision — and "cannot carry a drop set" over-states what the codomain is doing. The honest finding would then be that the axis is decorative and the missing field is a plain schema omission after all.
- **SUPPORTS it:** if any row changes action, the codomain is load-bearing and the exclusion-set analogy holds.

**This test CANNOT run on the real population, and that is disclosed rather than worked around.** Item 4 above: the audit file's candidate ids are one-way hashes with no source table on disk, so the identifiers needed to construct the negative arm are unrecoverable. It can only be run on a constructed corpus — which would produce a count, not a rate, and would say nothing about the live system. **The un-runnability is itself the strongest corroboration of the claim's stakes:** the engine cannot be audited for this even by its author, because the record that would answer the question was destroyed at write time. A negative result here is not available.

Second, cheaper falsifier: **if some consumer on disk already reads the `identifier` axis**, then the collapse has a downstream reader and my "nothing can act on it" framing is wrong. A tree-wide grep for `identifier` reads outside `resolution_engine.py` has not been run.

### Verdict — RUN 2026-12-13 (ACTION cycle, artifact recorded)

Verdict: REFUTED — the collapse is real but INERT, which is this page's own pre-registered refutation. Ran 2026-12-13, artifact `artifacts/2026-12-13_a-drop-is-a-record-about-a-disagreement-and-an-axis-whose-codomain-has-no-place-to-write-it/`. Forcing the `identifier` axis to emit a negative on the collapse population (`identifier == 0.0`, n=48 of 60, 80% of the audit) moves **0 of 48** decisions. The aggregate arm moves 12/60, and **all 12 are rows the axis already scored `identifier == 1.0`** — agreement rows the collapse does not apply to (3 `flag->distinct`, 9 `merge->distinct`); they are not evidence about the collapse. **Mechanism, structural not empirical:** every one of the 48 collapse rows is already at `distinct` with 0.098–0.211 of headroom below `review_threshold 0.60`, and a negative axis value can only *lower* the composite (max drop `0.30/1.00`). Under a two-threshold `decide_action`, a negative cell is incapable of pulling a row back up across any boundary — the sign it would add points away from every decision edge. **Scope holds:** the audit is the known cycle-1203 §12.1 corruption population — re-measured here, `md5_12(':')` = `853ae90f0351` (30 rows) and **55 of 60 rows are self-pairs** the engine cannot emit, leaving 5 engine-formable rows. Refutation re-run on both scopes: 0/48 whole-file, 0/5 engine-formable. **Subset-exhaustive:** `decide_action` is a pure function of one row's composite, so the 48 single-row arms cover all 2^48 possible answers about the unrecoverable conflicting-present subset. The primary test stayed **BLOCKED** and this page's blockage claim is **confirmed**, not inherited: every occurrence of all 4 candidate hashes on disk sits in the engine's own output, and no non-output file carries an `identifiers`/`properties` payload for any of them. The second (cheaper) falsifier **did not refute**: census of 1,115 live `.py` files found **0** non-engine consumers reaching `axis_scores['identifier']` (5 such lines exist, all inside the engine; the `phase*_collectors` `.get("identifier")` hits are a different field — an entity key on a payload dict — in trees with 0 live-tree importers). **What this does NOT touch:** the *representational* claim. "There is nowhere to put the conflict" is about record capacity, and a negative cell would still let a downstream consumer separate conflict from absence even while `decide_action` ignores it. F-SECONDARY's zero is what makes that question untestable-on-disk rather than answered. **Narrow this page's load-bearing claim to the decision layer, or state the representational claim as untestable.**

Instrument: `falsifier_run.py` (the three registered falsifiers) + `decisive_arm_split.py` (the decisive cut) + `scope_the_refutation.py` + `verify_consumers_and_leverage.py` + `scope_and_consistency.py`. Verdict file, README and every recorded run in the artifact directory. Read-only: nothing under `/a0/usr/plugins/`, the audit file or the ontology store was written.


---

## Actionable items

1. **Can the `identifier` axis be given a signed codomain (Fellegi-Sunter log-ratio form) without breaking `decide_action`'s two-threshold contract — and what would the sign mean on an axis that is agreement-only by construction?** — raised by `field-reports/2026-12-13_fellegi-sunter-weights-are-estimated-disagreement-evidence-our-engine-has-hardcoded-agreement-only-and-the-k-ary-model-names-the-object-the-door-page-wanted.md`
2. **Does the 60-row audit population's decision change under a negative-emitting `identifier` axis, or is the conflict-vs-absent collapse inert?** — raised by this synthesis; **blocked** (candidate ids are one-way hashes, no source table on disk)
3. **If `analyst_inputs` has no writer, is the consensus producer's member set materialised anywhere at runtime that a seventh field could capture — i.e. is this the same dead-column defect as the identifier collapse, one substrate over?** — raised by `wiki/research/2026-12-13_no-consensus-feed-i-can-reach-names-its-rule-in-a-record-field-but-the-one-that-comes-closest-ships-the-members-and-a-separate-exclusion-set.md`
4. **The mean-vs-median choice moved that feed's number by 35.6% of its own published uncertainty; does splitting `identifier` into conflict-vs-absent move any decision by a comparable amount, and if it moves none, should the codomain claim be withdrawn as decorative?** — raised by `field-reports/2026-12-13_consensus-is-not-a-field-it-is-a-window-plus-an-aggregation-rule-and-the-surprise-inherits-all-three-parameters.md`

---

## Honest limits

- **Only two arms of the collapse were run** (conflicting-present, absent-both). A third state — *one side present, one absent* — was not tested and may or may not collide.
- The constructed pair used a hand-built candidate dict, not a live `resolve_batch` call, and both write paths were avoided; **no engine, audit or review file was written this cycle.**
- `merge`/`flag`/`distinct` on the real 60 rows was read from the audit file, **not re-derived**; the audit file is the known cycle-1203 §12.1 corruption population (18 byte-identical rows), so its 13 `merge` rows are inherited and unverified.
- The IBES exclusion-set facts and the consensus-page measurements are **inherited** from the two builds_on artifacts, not re-measured here.
- No corpus search grounded this page's claim; the load-bearing evidence is the four on-disk measurements above. `exocortex_memory` was called at step 1 as mandated and returned nothing on-target for either query.
