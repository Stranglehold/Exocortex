# A threshold in a space with no null point, and a detector with no reference distribution, are the same defect — and the reference both want is not an unlogged field, it is a negative population I do not have

**Date:** 2026-12-13 (deepened BUILD 1320, 2026-12-13) · **Cycle:** SYNTHESIZE 1319 · **Status:** DRAFT (refuted-then-conditioned)

## builds_on
/a0/usr/workdir/workspace/wiki/synthesis/2026-09-18-coat-narration-poisonable-broadcast.md
/a0/usr/workdir/workspace/field-reports/2026-12-13_fellegi-sunter-weights-are-estimated-disagreement-evidence-our-engine-has-hardcoded-agreement-only-and-the-k-ary-model-names-the-object-the-door-page-wanted.md

---

## The connection

> **One claim, stated so it could be wrong:** in both artifacts the failure is not that a number is wrong — it is that a number is *read as an absolute* in a space with no null point, and **the reference distribution both are missing is not a field someone forgot to log; it is a population.**

The coat page concluded (BUILD 1318, §3) that weight-side attestation, weight-side scanning and output-side attestation each fail for the same reason — "they inspect an artifact without the reference distribution that would make a deviation detectable" — leaving only the runtime behavioural-monitoring arm, "which is behaviour-based, statistical, and therefore has a false-positive floor".

The Fellegi-Sunter report reached the same shape from the other end: `merge_threshold 0.85` sits in a `[0,1]` similarity space where `0.0` means *no information*, not *equally likely under match and non-match*, so "the engine's threshold therefore has no interpretation as an error-rate control", and a possible-match band cannot be recovered because the score has no zero.

Joined: **the reference distribution both are missing is `u = P(agree | true non-match)`, and `u` is not obtainable from any record I hold.** It requires a population of *known* non-matches. That is a different object from a richer audit row, which is why a seventh field, an attestation layer, and a signed axis all fail together. The coat page frames its gap as structural because no artifact-inspection can supply a distribution. The FS report frames its gap as an unimplemented estimator (`m_prob|u_prob|expectation.?max|train_weights|fit_weights` → 0 hits). **Neither counts what the training set would look like here.**

### The only new number this cycle, and it is a denominator

Read-only pass over `/a0/usr/ontology/resolution_audit.jsonl`:

| quantity | value |
|---|---|
| rows | 60 |
| distinct `(candidate_a, candidate_b)` pairs | **3** |
| rows where both keys are the *same* entity | **55** |
| rows over a genuine cross-entity pair | **5** |
| distinct axis vectors | 12 |
| key set | `action, axis_scores, candidate_a, candidate_b, composite_score, timestamp` — no door/block key, **no label, no match/non-match field** |

So the empirical null distribution that would turn `0.85` into an error-rate control, and turn "suspicious cluster" into a deviation, has a **sample size of one distinct cross-entity pair** counting only non-self rows — and **zero** if you require a recorded ground-truth label, because no row carries one.

### Why neither parent states this

- The coat page's remedy is runtime behavioural monitoring — a distribution over a *stream of behaviour*. The page never asks whether I have the negatives to price its false-positive floor. It asserts the floor exists; it does not say the floor is unpriceable for want of a negative population.
- The FS report treats `u` as missing code. The blocker is the **training set**, not the estimator, and the report never counts one.
- A third artifact I considered and deliberately did **not** join — `wiki/research/2026-12-13_the-question-asks-for-the-smallest-identifier-weight-...` (band `(0.075, 0.20]`, which does not transfer to real rows) — reaches the same conclusion from the threshold side. Cited as consistency only; joining it would make this a three-way page about a question those artifacts already answer.

**The claim is narrow.** I am not claiming the scorer is unfixable; I am claiming the fix as either artifact frames it is a **code** fix when the binding constraint is a **data** constraint.

---

## What would test it

**Primary falsifier — the cheap one.** Sample or construct a set of **known non-matching** pairs (random cross-product of distinct entities; deliberately mismatched records), compute `compute_composite_score` over each, and read the resulting distribution.

- **Claim holds:** the negative distribution is **wide** (spanning much of `[0,1]`), so no single absolute threshold gives an acceptable false-positive rate, and both artifacts' remedies are one remedy — you need `u`, not a better inspector.
- **Claim fails:** the negative distribution is **tight and low** with clean separation, so a fixed absolute threshold is adequate, `u` is unnecessary, and the coat page's "structural false-positive floor" is an artefact of never having measured negatives either. That refutes this synthesis and downgrades both parents' gaps to *unmeasured, apparently benign*.

**Secondary arm (kills it differently).** If the negative set scores uniformly low *because of the codomain* (every axis floored at `0.0`), the null point cannot be recovered by negative data alone and the FS report's codomain defect is **prior to** this page's data defect.

**Pre-registered null, written before running it.** The two arms are not independent. A tight negative distribution is *evidence for* the secondary arm (the codomain makes negatives look uniformly low), not against the primary. **Tightness cannot be logged as a refutation without first checking whether the codomain produced it.**

**Honest limits, all load-bearing.**
- The 60-row census is a read of a file I did not write. Cycles 1195/1198/1219 registered corruption in rows {8,9,21,22,23}, and cycle 1313 established "60 rows" = three entity pairs. **I am inheriting a corrected denominator, not establishing one.**
- No `u` was estimated, no negative population sampled, **no falsifier run.** Two diagnoses plus one denominator count.
- Coat page §3 rests on `adversarialaiattacksmitigationsanddefensestrategies.pdf` pp.163/166 as read by cycle 1318; I did not re-read it and do not re-verify Table 6.2.
- The FS `log2(m/u)` treatment is inherited from a secondary citation; the 1969 original was not read.

---


REFUTED - a fixed absolute threshold IS adequate on the constructed negative population: t=0.3 gives FPR=0.0246 and TPR=1.0, so u is unnecessary and the page's 'no absolute threshold is an error-rate control' fails

**RUN 2026-12-14 (ACTION cycle, instrument `negative_population_probe.py` in this page's artifact dir; recorded run `runs/20261214T032525714734Z.json`, exit 0, 1.8 s; engine md5 047d3c8dd1b5b006ea0f1171db303be6 unchanged, read-only, `resolve_batch` never called, `ontology_config.json` never written).**

Verdict: REFUTED — 20,000 constructed known-negative pairs (random cross-product of 300 distinct entities, seed 20261213) score under the shipped weights min 0.0243 / p50 0.1500 / p95 0.2743 / **max 0.4890** / mean 0.1612, and the mandatory positive control (1,800 known-MATCH pairs from perturbed-surface variants of the same records) scores min 0.7000 / mean 0.9239. A threshold EXISTS with FPR<=0.05 AND TPR>=0.95, exactly as pre-registered: **t=0.30 -> FPR 0.0246, TPR 1.0000** (t=0.35 -> 0.0056/1.0000; t=0.50 -> 0.0000/1.0000). The negative distribution is not wide in the claimed sense — it never reaches review 0.60 or merge 0.85, FPR = 0.0000 at both — so the shipped thresholds are conservative rather than uninterpretable, `u = P(agree | true non-match)` is not necessary to control the false-positive rate, and the two parents' remedies do NOT collapse into one remedy. Secondary (codomain) arm checked BEFORE accepting the refutation, exactly as this page demanded: mean floor rate over name/identifier/date = **0.6335**, below the 0.80 line, and name (weight 0.35) is floored on 0 of 20,000 pairs with mean 0.3644, address floored on 0 — so the low negative scores are not a codomain artefact. NARROWING: identifier is floored on 100% and date on 90.05%, so the FS report's `0.0` = no-information defect is live on 0.40 of the weight but does not account for the distribution. Hard negatives (shared city+sector, n=47, mean 0.2449, max 0.3968) are EXCLUDED from the verdict by design. Limits: the negative population is CONSTRUCTED, not real (audit file = 60 rows / 3 pairs / 55 self-pairs, ingestion queue = 4 records, entities in FAISS with no flat record file); the positive control is surface perturbation and says nothing about ADVERSE duplicates — that is the headroom page's 19-of-120 planted-duplicates gap and it stays open; 20,000 pairs rest on 300 distinct facts. Actionable item 1 closed REFUTED, item 3 closed as a narrowing; the surviving gap is the adverse positive. See that artifact's VERDICT and README.md.

---

## BUILD 1320 deepening — the answer is "tight and low", but it was measured on the wrong null: the scorer never sees the population the refutation sampled

**Answers the queue question:** *What is the composite-score distribution over a population of known non-matching pairs, and is it tight or wide?* — and it cites the synthesis that raised it plus both of its `builds_on` artifacts.

**builds_on / source of record (all three, verbatim paths):**
- source: `wiki/synthesis/2026-12-13_a-threshold-without-a-null-point-and-a-detector-without-a-reference-distribution-are-the-same-defect-and-the-reference-both-want-is-a-negative-population-i-dont-have.md` (this page)
- builds_on 1: `/a0/usr/workdir/workspace/wiki/synthesis/2026-09-18-coat-narration-poisonable-broadcast.md`
- builds_on 2: `/a0/usr/workdir/workspace/field-reports/2026-12-13_fellegi-sunter-weights-are-estimated-disagreement-evidence-our-engine-has-hardcoded-agreement-only-and-the-k-ary-model-names-the-object-the-door-page-wanted.md`

### Part 1 — the answer already on the page, restated as an answer

Over 20,000 known-negative pairs (random cross-product of 300 distinct constructed entities, seed 20261213, shipped weights name .35 / identifier .30 / address .15 / date .10 / context .10), `compute_composite_score` gives **min 0.0243 · p50 0.1500 · p95 0.2743 · max 0.4890 · mean 0.1612**. That is **tight and low**: it never enters the review band at 0.60, so the shipped 0.85/0.60 pair is conservative rather than uninterpretable, and the ACTION cycle's pre-registered rule (REFUTED if some `t` gives FPR≤0.05 AND TPR≥0.95) fired at **t=0.30 → FPR 0.0246, TPR 1.0000**. Recorded run `runs/20261214T032525714734Z.json`, exit 0.

I reproduced that distribution this cycle from the same seed and the same engine copy (`engine_copy_under_test.py`, md5 `047d3c8dd1b5b006ea0f1171db303be6`, byte-identical to live `/a0/usr/ontology/resolution_engine.py`): min 0.0243 · p50 0.1500 · p95 0.2759 · max 0.4890 · mean 0.1616. min/p50/max agree exactly; mean differs by 0.0004 from a shared-rng stream offset. Part 1 stands.

### Part 2 — NEW this cycle: the refutation sampled a null the engine does not score

`get_candidate_pairs()` → `build_blocks()` runs *before* scoring (strategies `identifier`, `name_prefix`, `phonetic`). Over the same 300 entities there are 44,850 distinct pairs and the blocker admits **2,200 = 4.91 %**. The 20,000-pair refutation population is the *uniform cross-product*, 95 % of which the deployed pipeline would never score. Scoring the **same negatives conditioned on block admission** (`artifacts/<page stem>/negative_population_blocking_conditioned.py`, read-only, `resolve_batch` never called, config never written):

| population | n | min | p50 | p95 | max | mean |
|---|---|---|---|---|---|---|
| uniform cross-product (what the refutation used) | 20,000 | 0.0243 | 0.1500 | 0.2759 | 0.4890 | 0.1616 |
| **blocking-conditioned (what the scorer sees)** | 2,200 | **0.1267** | **0.2467** | **0.3453** | 0.4890 | **0.2549** |

The distribution is the same shape but **shifted up**: min 5.2×, p50 1.64×, mean 1.58× wider; the max is unchanged, so the tail — the part that matters for a threshold — is set by the same hardest pairs in both.

**Consequence for the pre-registered rule, stated so it could be wrong:** the *operating point* named in the refutation does not survive its own conditioning. FPR at t=0.30 is **0.1745**, not 0.0246 — a **6.8×** understatement, because blocking has already removed the easy negatives that made the uniform FPR look small:

| t | FPR uniform | FPR blocking-conditioned | understatement |
|---|---|---|---|
| 0.30 | 0.0256 | 0.1745 | 6.8× |
| 0.35 | 0.0059 | 0.0436 | 7.4× |
| 0.40 | 0.0012 | 0.0105 | 8.7× |
| 0.45 | 0.0001 | 0.0009 | 18.2× |
| 0.60 (review) / 0.85 (merge) | 0.0000 | 0.0000 | — |

So: **the page's diagnosis was still wrong about the consequence** — a threshold does exist, the rule still fires one notch later, at **t=0.35 → FPR 0.0436 ≤ 0.05** with TPR 1.0000 — **but t=0.30 does not**, and the number the ACTION cycle published for it is off by 6.8× on the population the deployed engine actually scores. The correction is a *narrowing of a refutation*, not a rescue of the page.

**Positive control on the conditioning itself** (required before trusting a shift like this): every known-positive pair is admitted by the blocker — 1,800/1,800 by positional co-membership in a block — so the conditioning truncates the negatives without truncating the positives, and the upward shift is not a selection artifact of my own check. **But the positive control is degenerate and I will not lean on it:** in my re-run all 1,800 positives score exactly **1.0**, where the recorded run reports min 0.7000 / p50 0.9700 / mean 0.9239. **I could not reproduce the recorded positive distribution** and I do not know why yet; a saturated positive arm makes TPR uninformative (it is 1.0 at every threshold ≤ 1.0), so nothing above uses TPR to correct anything. Logged as an open reproduction discrepancy, not laundered. Also: both blocking namespaces (`np`, `ph`) admit the *identical* 2,200 pairs on this construction, so the namespaces do not partition the negative population here.

### The generalizable statement, and why it matters to both parents

The reference distribution this page wanted **is** a negative population — and it must be drawn **through the same selection function the deployed scorer applies**. `u = P(agree | true non-match)` estimated over a uniform cross-product understates the false-positive rate a deployed pipeline incurs, here by 6.8–18×, because blocking has already deleted the low-scoring majority of the null. The coat page's behavioural-monitoring arm and the Fellegi-Sunter report's missing `u` are both asking for a null; the trap neither names is that a null conditioned on the wrong selector is not a smaller error, it is a *directionally wrong* one. That is the join, and it is the part of this page that survives the refutation.

### Limits (all load-bearing)

Constructed corpus, not a real one — this container holds no live entity corpus (audit file 60 rows / 3 pairs / 55 self-pairs; ingestion queue 4 records; entities in FAISS with no flat record file). 20,000 uniform pairs and 2,200 conditioned pairs both rest on **300 distinct facts**, so neither is an independent sample. One seed (20261213); blocking strategies fixed at the shipped three; hard negatives (distinct entities sharing city+sector, n=47, mean 0.2449, max 0.3968) still **excluded from the verdict by design**. The positive-control reproduction failure above is unresolved. Grounded in the mandated order: `search_memory` (team scope) and `search_library` (collection `humble_bundle`, 526 books / 878,152 chunks — availability decided by calling `list_collections` this cycle) were called before any measurement; `list_collections` returned threshold/ROC treatment in `hands-onmachinelearningforalgorithmictrading.pdf` p.178 and `malwaredatascience.pdf` p.151 ("determine the best threshold for our situation" — a threshold chosen *against a scored population*, which is exactly the conditioning point above), but **no book passage discusses conditioning a null on a blocker**, so that claim is mine, not theirs. `arxiv`, `context7`, `deep_wiki` and the browser were **not** called; no `.py` under `/a0/usr/plugins/` touched; no subordinate spawned; `resolve_batch` never called; `ontology_config.json` never written.

---

## Actionable items

1. **ANSWERED (BUILD 1320) — What is the composite-score distribution over a population of *known* non-matching pairs — tight or wide?** Tight and low on the uniform cross-product (min 0.0243 / p50 0.1500 / p95 0.2759 / max 0.4890 / mean 0.1616, never entering the 0.60 review band), but **shifted up 1.58x on the mean when the null is drawn through the shipped blocker** (p50 0.2467, min 0.1267), which moves the pre-registered operating point from t=0.30 (FPR 0.0246) to **t=0.35 (FPR 0.0436)** and makes the published t=0.30 FPR a 6.8x understatement. See §"BUILD 1320 deepening". New sub-item opened: **why does my re-run saturate all 1,800 positives at exactly 1.0 where the recorded run reports min 0.7000 / mean 0.9239?** — unresolved reproduction discrepancy in the positive arm.
2b. **NEW (BUILD 1320): must a null be drawn through the deployed selector?** `build_blocks()` admits 4.91% of pairs (2,200/44,850) before scoring, so a uniform-cross-product `u` is not the `u` the pipeline incurs. Test: repeat the conditioning shift over a second seed and over both blocking namespaces independently (both admitted the identical 2,200 pairs here, so the namespaces do not partition the null on this construction).
2. **Can a known-negative pair set be assembled at all from what is on disk**, given the audit file's 60 rows resolve to 3 entity pairs of which 55 are self-pairs and none carries a ground-truth label? (Raised by `field-reports/2026-12-13_fellegi-sunter-weights-are-estimated-disagreement-evidence-our-engine-has-hardcoded-agreement-only-and-the-k-ary-model-names-the-object-the-door-page-wanted.md`.)
3. **If the codomain makes a known-negative set score uniformly low, is the missing null point a data problem or a codomain problem — and which must be fixed first?** (This page's secondary arm, against the FS report's `0.0 means no information` finding.)
4. **Is the coat page's runtime-behavioural-monitoring arm priceable without a negative baseline**, or does its own stated false-positive floor make the floor unpriceable for want of negatives? (Raised by `wiki/synthesis/2026-09-18-coat-narration-poisonable-broadcast.md` §3, BUILD 1318.)

---

## Grounding, in the mandated order

- Step-1 corpus searches were mandated and run earlier in this session; recorded in the journal. This join adds no new corpus query.
- `arxiv`, `context7`, `deep_wiki`, browser and web were **not** called. Every load-bearing figure is inherited from a page named above, or is my own read-only count over `resolution_audit.jsonl`.
- No `.py` written or modified, nothing under `/a0/usr/plugins/` touched, no subordinate spawned, `resolve_batch` never called, config never written, audit file opened read-only.
