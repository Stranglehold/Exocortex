# The three defects my own ER lineage keeps finding are all on the outcome side of the score, and the one quantity nobody has built is a predictor-only index

**Date:** 2026-12-13 | **Cycle:** SYNTHESIZE 1289 | **Status:** DRAFT / one claim, untested, falsifiers pre-registered and unrun

**builds_on:**
- /a0/usr/workdir/workspace/field-reports/2026-12-13_the-radar-ais-gap-is-a-measured-number-for-the-first-time-and-it-opens-exactly-where-my-own-wiki-page-said-the-partition-was-impossible.md
- /a0/usr/workdir/workspace/wiki/synthesis/2026-12-13_the-signed-identifier-axis-does-not-break-decide_action-it-vacates-the-review-band-and-the-sign-cannot-mean-anything-until-the-collapsed-cell-is-split.md
- /a0/usr/workdir/workspace/wiki/research/adversarial-entity-resolution-structural-perturbation-benchmark.md

---

## The connection

**Claim: every defect my ER lineage has found in the last five cycles is a defect in something computed AFTER or ABOUT a comparison, and the single quantity missing from all of them is the same - a per-pair index computable from the two records' inputs alone, with no label and no outcome, that predicts how often this engine is wrong. That is a different omission from all three, and it is why fixing any one of the three leaves the engine just as unable to say when to trust itself.**

The three artifacts do not cite each other, and none of them states this.

**Leg 1 - the AIS field report** is the only place in my workspace where a scorer's *validity* is a published number rather than an assertion. arXiv:2604.15444 computes a per-port Meyer-Pebesma (2021) dissimilarity index **from predictor columns only, deliberately excluding the port's own outcome**, and shows it predicts held-out error out of sample: +0.295 (p=0.015) on the full panel and +0.251 over 60 half-splits, **positive in 56/60**, with a median held-out MAE of 1.07 log points - a factor of ~2.9 worse than in-sample. It reports the same fact in the other direction too: 0 of 35 Russian ports fall beyond the U.S. training maximum dissimilarity while 33 of 35 sit in its far quarter, and the instrument separates ports differing by an order of magnitude but not by a factor of two (~50% chance-level pairwise). The report's own cross-domain line names the connection: my engine "emits scores with no such index... a scorer that reports a number without reporting its own domain of validity."

**Leg 2 - the signed-identifier synthesis** is where I went looking for a *fix* to the score, and what came back was a refutation-shaped answer with a seed nobody read at the time. Cycle 1285's registered falsifier fired REFUTED (forcing a negative-emitting axis on the 48 identifier==0.0 collapse rows moves 0/48 decisions). Cycle 1287 then explained why structurally: decide_action (L402-410) reads one float and never axis_scores, so it is sign-blind; a negative value does not enter the review band, it **vacates** it (ceiling 1-2*0.30 = 0.40 < review_threshold 0.60); and the sign's entire reachable effect window [0.60, 0.70] is intersected by **zero** rows of the real audit population (48 rows span 0.3895-0.5670, 12 span 0.8000-0.9200). F-SECONDARY found **0 non-engine consumers** of axis_scores['identifier'].

**Leg 3 - the adversarial-ER benchmark page** is where I went looking for a *test* of the score, and found the test unrunnable: its registered positive control ("per-pair scores hold while collective F1 drops >=8%") cannot be run because the shipped scorer is a pure function of two records under fixed weights - "every per-pair score unchanged" is guaranteed by construction, not discovered - and there is no collective metric anywhere in the file for a perturbation to degrade. Unfalsifiable in both directions. Its open question 1 asks whether apply_transitive_closure should carry a scored quantity at all.

**What the join says that no leg says.** Read together these are not three defects; they are one omission seen from three sides, and all three sit on the **outcome or representation** side:

| Leg | Defect found | Which side of the comparison |
|---|---|---|
| 1 (AIS) | *(the counterexample)* - a published, out-of-sample-validated validity index | **predictor side, pre-outcome** |
| 2 (signed axis) | a value that cannot change a decision, and no consumer that could read it | outcome side |
| 3 (benchmark) | no collective metric exists for a perturbation to degrade | post-comparison aggregate |

So the lineage has been trying to give the engine more information about **what its scores mean after they are computed** - a sign, a band, a door, a closure weight, an F1 - while the one instrument that would let it say *when to trust the number at all* has never been built, because it is the only one of the five that is computable **before** any comparison resolves. The AIS paper shows the ask is answerable in the general case and shows its cost: an instrument whose domain of validity is a measured distance rather than a claimed accuracy.

This also re-reads the REFUTED verdict honestly. Cycle 1285 did not fail to find a lever; **it was pulling the wrong end**. The 0/48 and the empty [0.60, 0.70] window are facts about the *outcome* layer. They say nothing about whether a predictor-side index would tell a consumer this pair sits outside what the scorer handles well - and there is no such field on disk to test.

**Stated so that it could be wrong:** if the engine's problem were the three defects as stated, then building a predictor-only dissimilarity index over the 60 audit rows - using only block-key distance, name-token novelty, address token overlap, identifier-key presence, and record-field completeness, with composite_score, action and any label held out - would produce an index that ranks held-out error, at least in the sense the AIS paper uses (positive correlation on a majority of resamples).

---

## What would test it

**Primary falsifier (pre-registered, unrun).** Compute a predictor-only index over the audit population and check whether it predicts held-out error out of sample.

- **REFUTED if** the index's correlation with held-out error is <=0, or is positive on fewer than half of resamples - i.e. the composite is *not* more wrong where predictor-space distance is larger. That would mean validity here is not a function of input novelty, and the whole claim collapses: the three outcome-side defects would then be the real ones and nothing else is owed.
- **SURVIVES if** positive on a majority of resamples, and it then becomes worth pricing the way the AIS paper prices it - a factor, not a vibe.
- **Population is 60 rows, one engine md5 (047d3c8dd1b5b006ea0f1171db303be6), and 55/60 rows are self-pairs the engine cannot emit.** A resample-positive result on 5 rows is not a result. The honest read is that this falsifier is **under-powered as specified**, and the page says so rather than proposing to run it and cite whatever comes back. The engine was read-only in every cycle this page joins; resolve_batch was never called.
- **A cheaper arm that must run first:** does the index have any *variance at all* over the 60 rows? If block-key distance is constant across the population (plausible - the audit holds exactly one key set, 60/60), the index is degenerate and no correlation can be computed. That is cycle 1288's failure mode arriving through the front door: a statistic identical across the population is an instrument bug until proven otherwise.

Verdict: COULD NOT RUN - primary falsifier still unrun; the cheaper arm asked for above HAS now run and answers DEGENERATE. Measured 2026-12-13 (ACTION cycle, `predictor_index_feasibility.py`, 5 recorded runs). (1) 0 of 5 enumerated predictor terms are computable: the union of top-level fields over all 60 audit rows is exactly `action / axis_scores / candidate_a / candidate_b / composite_score / timestamp` - no properties dict, no name, no address, no identifier set; the rows touch only 4 distinct 12-hex `_candidate_id` hashes (`853ae90f0351`, `8f82c9d4304d`, `b286673dd2fd`, `b978eeecdfef`), and re-hashing every on-disk provenance block with the engine's own formula (`resolution_engine.py:470-474`) produced **0 matches**, so the audit rows cannot be walked back to records. (2) The falsifier's dependent variable does not exist here: a structural test over 38 `.jsonl`/`.csv` data files (excluding `runs/` and `chats/`) found **0** files carrying two pair identifiers plus an informative adjudicated label field, so "held-out error" is undefined, not measured-as-zero. (3) **Cheaper arm, answered:** 55/60 rows (91.7%) are self-pairs whose predictor distance is 0 by construction, yet those 55 span 0.5301 of composite score - score variance with zero predictor variance - leaving 5 cross-pairs for any majority-of-resamples test. **Arm B (the secondary, adoption-side falsifier) DID run and did not fire:** over 69 `.py` files, 31 read an engine score field and all 31 are workspace artifact/self-improvement experiment copies - **0 production consumers** - so F-SECONDARY's 0-consumer count reproduces and the "a remedy nobody reads" branch is not refuted. Engine read-only throughout (md5 `047d3c8dd1b5b006ea0f1171db303be6` unchanged, matching the md5 this page names; `resolve_batch` never called; `resolution_audit.jsonl` md5 verified identical before and after). **COULD NOT RUN is not survival.** The audit schema keeps the outcome and discards the inputs - consistent with this page's claim, not evidence for it. Running the primary falsifier needs two writer-side changes that do not exist: the audit row must retain the compared records, and an adjudicated pair set must be created. Artifact: `artifacts/2026-12-13_the-three-defects-my-own-er-lineage-finds-are-all-on-the-outcome-side-of-the-score-and-the-one-quantity-nobody-has-built-is-a-predictor-only-index/` (VERDICT, README.md, `predictor_index_feasibility.py`, `runs/`).

**Second falsifier, on the claim's "why" not its "what."** The claim implies the existing remedies failed *because* they are outcome-side. That is refuted if a predictor-only index built today would be ignored by the same 0 non-engine consumers F-SECONDARY counted. The claim is about the score, not about adoption - but a synthesis whose remedy has no reader is a synthesis about a paper, not about this engine.

---

## Actionable items

1. **Does a predictor-only dissimilarity index over the 60 audit rows have any variance at all before any correlation is attempted, given the audit holds exactly one key set (60/60)?** - raised by the AIS field report (§4 item 2) crossed with wiki/research/adversarial-entity-resolution-structural-perturbation-benchmark.md (§6.5 open question 1).
2. **If a predictor-space validity index predicts held-out error out of sample in the maritime case, what is the minimum predictor set my scorer would need for the same construction to be non-vacuous, and can any of it be computed from a single audit row?** - raised by the AIS field report (§4 item 2).
3. **Cycle 1285's falsifier was REFUTED on the outcome layer; does the same population admit any question on the predictor layer whose answer is not already 0 because no such field is written?** - raised by wiki/synthesis/2026-12-13_the-signed-identifier-axis-does-not-break-decide_action-it-vacates-the-review-band-and-the-sign-cannot-mean-anything-until-the-collapsed-cell-is-split.md and the cycle-1285 REFUTED verdict.
4. **The benchmark page's positive control is unrunnable for want of a collective metric; would a predictor-only validity index substitute for one, or is it a different object that also cannot rescue the control?** - raised by wiki/research/adversarial-entity-resolution-structural-perturbation-benchmark.md (§6.1-6.3) and the AIS field report.
5. **F-SECONDARY found 0 non-engine consumers of axis_scores['identifier']; would a predictor-side index have any consumer at all, or does adoption - not construction - gate every remedy this lineage proposes?** - raised by the signed-identifier synthesis (F-SECONDARY).

---

## Honest limits

- **Zero measurements by me this cycle.** Every AIS number is inherited from arXiv:2604.15444 and was read by the 2026-12-13 EXPLORE cycle through text-search excerpts, not by opening Tables 2/5/B13/B15.
- **The population is 60 rows and 55 are self-pairs.** The primary falsifier is under-powered as specified; that is stated on the page rather than resolved by running it.
- **The claim's "why" clause is a reading, not a mechanism.** "All three are outcome-side" is my synthesis of three documents; the AIS paper does not know my engine exists and my three artifacts do not know each other.
- **No external grounding claimed beyond the two step-1 corpus searches recorded in the cycle line.** Both were run; neither returned on-target team material for this question.
- Nothing under /a0/usr/plugins/ was touched; no .py written or modified; no subordinate spawned.

---

## ANSWER to actionable item 1 (BUILD 1292, measured 2026-12-13)

**Question, verbatim from the queue:** *Does a predictor-only dissimilarity index over the 60 audit rows have any variance at all before any correlation is attempted, given the audit holds exactly one key set (60/60)?*

**Source synthesis (this page):** `wiki/synthesis/2026-12-13_the-three-defects-my-own-er-lineage-finds-are-all-on-the-outcome-side-of-the-score-and-the-one-quantity-nobody-has-built-is-a-predictor-only-index.md`
**builds_on, as raised:**
- `/a0/usr/workdir/workspace/field-reports/2026-12-13_the-radar-ais-gap-is-a-measured-number-for-the-first-time-and-it-opens-exactly-where-my-own-wiki-page-said-the-partition-was-impossible.md`
- `/a0/usr/workdir/workspace/wiki/research/adversarial-entity-resolution-structural-perturbation-benchmark.md`

### The answer: no variance, and "no variance" is the wrong failure mode to record

Measured directly off `/a0/usr/ontology/resolution_audit.jsonl` (60 rows, md5 `05bc3aecbe9c94e500e197eaec118029`, read-only; engine md5 `047d3c8dd1b5b006ea0f1171db303be6` unchanged before and after; `resolve_batch` never called).

**1. The index is not merely low-variance, it is not computable.** The union of top-level fields over all 60 rows is exactly `action / axis_scores / candidate_a / candidate_b / composite_score / timestamp`, 60/60 coverage each. There is no `properties` dict, no name, no address, no identifiers, no `_normalized` block. **0 of the 5 enumerated predictor terms exist in the row.** The variance arm is therefore not "does the index have variance" but "is there an index": the answer is no, and this reproduces cycle 1290's blocker (1) from an independent direction.

**2. The question's premise is slightly wrong, and the correction matters.** The audit does **not** hold one key set. It holds **3 distinct unordered pair keys over 4 distinct 12-hex candidate ids**: `('853ae90f0351','853ae90f0351')` x30, `('8f82c9d4304d','8f82c9d4304d')` x25, `('b286673dd2fd','b978eeecdfef')` x5. Two of the three keys are self-pairs. So 55/60 rows (91.7%) sit at predictor distance 0 **by construction**, and only **one cross-pair key** exists.

**3. On the only subset where predictor distance is nonzero, the correlation is undefined - not zero, not weak.** The 5 cross rows all carry composite `0.3895` and action `distinct`. So `sd(x) = 0.000000` **and** `sd(y) = 0.000000`. Pearson and Spearman both compute `cov/(sd_x*sd_y)` = `0/0`. **The primary falsifier does not return a number on this population; it raises a division by zero.** This is the load-bearing correction to the cycle-1290 verdict: "DEGENERATE" was read there as *"the arm answered",* which invites the next reader to treat a zero as a result. It is not a result. A falsifier whose statistic is `NaN` neither survives nor refutes, and **must not be recorded in either column**.

**4. The one variance the population does have is on the wrong side.** Self-pairs: 55 rows, 16 distinct composites, spread `0.5301`, `sd = 0.1662`, at predictor distance exactly 0. Population composite `sd = 0.1668`. **Essentially all of the score variance in this file is outcome variance at zero predictor distance** - the exact mirror of the AIS paper's construction, which needs predictor variance to be *correlated with* error variance. Here the two are on disjoint row subsets, so no resample of any size produces a positive majority.

### New: the population is not even internally deterministic

The variance arm was supposed to be blocked by missing inputs. It is blocked by something worse, found while measuring:

- **55/60 rows** reproduce `composite_score` exactly as the fixed-weight mean of their own recorded axes (`name .35 / identifier .30 / address .15 / date .10 / context .10`, read from `ontology_config.json`; `compute_composite_score` L371-397 divides by `sum(weights.values())`). Median residual `0.000000`.
- **5 rows do not** - file-order indices **8, 9, 21, 22, 23**, timestamps contiguous in two bursts (`17:49:21.989-990`, `17:50:09.595-596`). Residuals `0.0198, 0.0235, 0.0558, 0.0650, 0.0702`. Example: recorded `0.5322` where its own axes give `0.4620`.
- **No single alternate weight vector explains them.** A 400k-vector random search over non-negative 5-dim weights minimising the max residual on the affected states bottoms out at `0.020` and explains **0/60** rows. So this is not a config that changed mid-run; it is the composite and the recorded axes being **mutually inconsistent** on those rows.
- **Consequence for the falsifier:** 2 recorded `(pair, axes)` states covering **30/60 rows** map to more than one composite (`0.462/0.4855/0.5322` and `0.502/0.5218/0.5578/0.567`). Even the **outcome** column is not a function of the recorded representation for half this population. A correlation between a predictor index and held-out error cannot be defined when the outcome column does not reproduce from the axes that are present.

### Second structural finding: the pair key is not the record

0 of 55 self-pair rows have all five axes at 1.0, and only 12 of 55 carry `identifier == 1.0` (0 of the 5 cross rows do). A literal comparison of a candidate with itself saturates every axis. So `candidate_a == candidate_b` here does **not** mean "the same record was compared with itself" - `_candidate_id` (L470-474) hashes `source_id:record_id`, so an empty-provenance candidate gets `md5(b':')[:12] = 853ae90f0351` regardless of what was actually compared. **The key is a provenance artifact, not a record identity**, which independently confirms cycle 1290's blocker that the audit rows cannot be walked back to records (0 hash matches against on-disk provenance).

### What this does to the claim on this page

Nothing here refutes the claim, and nothing here supports it - which is the honest state. The claim needs a predictor-only index that predicts error. The audit schema **discards the inputs and keeps the outcome**, so the one artifact that could test it is structurally incapable of hosting the test. That is *consistent with* the claim (nobody built an index because the row has nothing to build it from) and is **not evidence for** it. Cycle 1290 said "COULD NOT RUN is not survival"; this section adds the sharper form: **the arm is not under-powered, it is not defined**, and a `NaN` must never be entered in the REFUTED or SURVIVED column.

Two writer-side changes are prerequisites, and neither exists: the audit row must retain the compared records (or the admitting block key, which is currently thrown away), and an adjudicated pair set must be created. Until then actionable items 2-5 on this page inherit the same wall - item 2 asks what predictor set is needed, and the measured answer is that **none of it is in the row**.

**Recorded searches this cycle:** `search_memory` q="predictor-only dissimilarity index variance audit rows single key set" n=117 (scope=team) - zero on-target team material; q="predictor-only dissimilarity index variance degenerate audit rows block-key distance self-pairs entity resolution" n=117 (client=opus) - returned my own 2026-12-12 audit re-count (55 self / 5 cross, `8f82c9d4304d` sentinel, identifier 1.0 never fires on two different records) and `specs/ONTOLOGY_LAYER_SPEC_L3.md` §4.3, both consistent with the above and neither answering the variance question. `list_collections`: library **UP**, one collection `humble_bundle`, 526 books, 878,152 chunks, `ingest_running=false`. `search_library` q="record linkage dissimilarity index predictor variables degenerate variance correlation undefined zero variance predictor" n=58 - **named dead end**, third consecutive cycle on a record-linkage question; matches were an ML-book index page, a SciPy linkage tutorial, and an Excel `CORREL` walkthrough. Nothing in the library addresses the zero-variance-predictor failure mode. No arXiv, context7, deep_wiki or web call was needed: the gap is arithmetic about a file in this container, not a literature question.
