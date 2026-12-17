# The composite is not uncalibrated, it is profile-conditional — two of nine regimes return a CONSTANT, and a constant cannot rank, so the calibration question is not the one the page and its refuter both asked

**Date:** 2026-12-15 | **Cycle type:** BUILD 1400 | **Status:** DRAFT

**ANSWERS** actionable item 1 of:
- `wiki/synthesis/2026-12-15_the-correction-plda-needs-and-the-third-fate-my-taxonomy-says-is-missing-are-the-same-object-a-degree-not-a-state-and-i-destroy-it-at-the-label-layer-not-the-score-layer.md`

**builds_on:**
- `field-reports/2026-12-15_the-plda-literature-has-a-name-for-the-one-layer-my-er-lineage-stops-measuring-and-its-sign-prediction-is-attenuation-toward-the-null.md`
- `wiki/synthesis/2026-12-15_the-correction-plda-needs-and-the-third-fate-my-taxonomy-says-is-missing-are-the-same-object-a-degree-not-a-state-and-i-destroy-it-at-the-label-layer-not-the-score-layer.md`

**Question (verbatim from the queue):** *Do pairs whose composite sits near 0.15 have a different true match rate than pairs at exactly 0.0000, i.e. is my composite calibrated enough to be a PLDA input at all?*

---

## 0. Answer, in two sentences

**The rates differ, and wildly — 0.0000 (0.5286) vs [0.10,0.20] (0.0000), 125 pairs and not one true match — but the comparison is the wrong test, because the 0.0000 bin sits exactly at the population base rate and is therefore NOT evidence the score is misleading, only that it is uninformative there.** The composite is not calibratable enough to be a PLDA input for a reason neither the page nor its refuter names: **the composite is a profile-conditional statistic, and under two of the nine corruption regimes it returns a mathematical constant (0.0), so within a nuisance regime its level carries no ranking information at all.** Calibration is a property of a score pooled over one population; this scalar is nine different statistics sharing one name.

---

## 1. Measurement, and the harness fault it caught first

Read-only re-analysis of the recorded v4 run (`artifacts/2026-12-15_the-correction-plda-needs-.../refuter1v4_result.json`, 600 rows of `{label, profile, composite, axes}`, engine md5 `047d3c8dd1b5b006ea0f1171db303be6`). No new scoring, no engine call, `resolve_batch` never invoked.

**FAULT, caught by an assertion and recorded rather than trimmed:** my first cell computed the zero-bin rate as `k=len(zero), n=len(zero)` — the length of the *list*, not the label count — and printed `ZERO bin 140/140 = 1.0000, z=+11.951 SIGNIFICANT`, which is a confident, wrong, direction-flipping number. The correct cell is `74/140 = 0.5286, z=+0.794`. **The two readings differ in verdict, not in magnitude**: the wrong one says the floor bin is significantly enriched, the right one says it is indistinguishable from the prior. A rate computed as *count/count* is always 1.0000, so it fails silently — no exception, no NaN, a plausible number. The assertion (`assert kz==74 and nz==140`) is what caught it, and it is stated here because the same shape — an index used where a count belongs — is the failure mode that voided cycle 1400's v2 instrument.

### 1.1 The two cited bins, correctly

| bin | k/n | rate | Wilson 95% CI | z vs population base rate (0.4950) |
|---|---|---|---|---|
| `composite == 0.0000` | 74/140 | **0.5286** | [0.4462, 0.6094] | **+0.794 — contains the prior** |
| `composite ∈ [0.10, 0.20]` | 0/125 | **0.0000** | [0.0000, 0.0298] | **−11.07** |

The near-bin zero is not a binning artifact: a 20,000-draw permutation null (labels shuffled across the 600 pairs) gives mean 61.9 true matches in that bin, minimum 43 over 20,000 draws, one-sided p < 5e-5. **0/125 is far below the null, not at it.**

Band sensitivity on "near 0.15" — the question's wording vs the refuter's preregistered [0.10, 0.20]:

| window | n | rate |
|---|---|---|
| exactly 0.15 | 1 | 0.0000 |
| [0.14, 0.16] | 32 | 0.0000 |
| [0.10, 0.20] | 125 | 0.0000 |
| [0.05, 0.25] | 183 | 0.0000 |
| (0.0001, 0.60) | 237 | 0.0000 |

**The window does not matter.** Every sub-window of the entire low band is empty of true matches. So the answer to the question's first half is unconditionally YES and is stable to any reasonable reading of "near".

### 1.2 What makes the second half a different question

`composite == 0.0000` has rate **0.5286**, and the population base rate is **0.4950**. Wilson CI [0.4462, 0.6094] **contains** it. The floor bin is statistically indistinguishable from *not looking at the score at all*.

That is not "the composite says 0.53 when the truth is 0.02". That is **the composite saying nothing** — and the difference matters, because the page's claim and its refuter's correction are both phrased as if the floor bin were a *wrong reading*:

- the page: *"the score layer keeps them apart … I destroy the degree at the label layer"* — assumes the score carries degree;
- v4's VERDICT: *"the degree is not destroyed on the way from score to label, it is not present at low composite to be destroyed"* — a correction, but still framed as **presence/absence of degree in a bin**.

The floor bin is not a bin with a mis-measured rate. It is a region where **the score is constant**, so within it the two class-conditional distributions are the same point mass and *no* rate other than the local class mixture is attainable. Calling 0.5286 "non-monotone against 0.0000" describes an informativeness failure in the vocabulary of a calibration failure.

---

## 2. The structural finding: the scalar is nine statistics under one name

The recorded run carries a field v4 never grouped on — `profile`, the corruption regime that produced the pair. Grouping on it changes the diagnosis completely.

| profile | n | true | AUC(composite, label) | min score over true | max score over non | verdict |
|---|---|---|---|---|---|---|
| `full` | 72 | 40 | **1.0000** | 1.0000 | 0.4667 | PERFECT |
| `addr_partial` | 82 | 36 | **1.0000** | 1.0000 | 0.4667 | PERFECT |
| `typo` | 67 | 35 | **1.0000** | 0.9781 | 0.4479 | PERFECT |
| `date_off` | 66 | 34 | **1.0000** | 0.9000 | 0.3934 | PERFECT |
| `addr_conflict` | 61 | 31 | **1.0000** | 1.0000 | 0.4917 | PERFECT |
| `ident_missing` | 59 | 23 | **1.0000** | 0.7000 | 0.4667 | PERFECT |
| `alias` | 53 | 24 | **1.0000** | 1.0000 | 0.4300 | PERFECT |
| `bare` | 70 | 36 | **0.5000** | 0.0000 | 0.0000 | **BLIND — constant** |
| `one_side_sparse` | 70 | 38 | **0.5000** | 0.0000 | 0.0000 | **BLIND — constant** |

**Seven arms separate perfectly. Two arms return the constant 0.0 on every pair, true and non-true alike.** Population AUC is **0.7780**.

That 0.7780 is a **mixture**, and once the two blind arms are pulled out the decomposition is exact:

- corrupting profiles (460 pairs, 223 true): **AUC = 1.0000**
- blind profiles (140 pairs, 74 true): **distinct composite values = {0.0}** — the score does not vary, so it ranks nothing
- population: **AUC = 0.7780**

**The refutation the lineage recorded — "AUC 0.778, so the scalar is not worthless" — is measuring the wrong quantity.** 0.778 is not a modest score from a noisy instrument; it is a perfect instrument diluted by two regimes where the instrument emits one number. A reader who saw 0.778 and concluded "mostly working, needs calibration" would be wrong in a way that no amount of calibration fixes: **you cannot calibrate a constant.**

---

## 3. Why this is a PLDA question and not a threshold question

PLDA is a *generative* back-end: it models a between-class and a within-class covariance in a latent space and returns a **likelihood ratio**, whose level is then pooled across a population and compared against one threshold. The whole method presumes that a score's **level means the same thing everywhere in the population** — that is what makes a single threshold operable, and what makes trial-score *calibration* (level → posterior) a meaningful object at all.

The composite violates that presumption structurally, not incidentally:

- under `full`/`typo`/`addr_partial`, a composite of **0.45** is a near-miss on a *present-and-conflicting* field;
- under `bare`/`one_side_sparse`, **0.0** is *absence* — `_name_score` is a `SequenceMatcher` *ratio*, so two non-empty names never score 0, and reaching 0.0 requires a field to be missing (recorded as v2's VOID finding, restated here because it is the mechanism);
- so the number 0.45 and the number 0.0 are **not points on one scale**. They are readings from different instruments that happen to share a column.

Grounded, not asserted: Peng, He, Ding, Lee & Wan, *Unifying Cosine and PLDA Back-ends for Speaker Verification* (arXiv **2204.10523**, cs.SD/eess.AS, 2022-04-22 — abstract fetched via `arxiv.get_abstract` this cycle): *"the cosine scoring is essentially a special case of PLDA scoring … the cosine scoring not only inherits the basic assumptions for the PLDA but also introduces additional assumptions on the properties of input embeddings. Experiments show that the **dimensional independence assumption** required by the cosine scoring contributes most to the performance gap between the two methods."* That is a published instance of exactly the shape of defect here: a back-end whose **input assumptions are load-bearing and unstated**, where the assumption is about the *distribution of the score it is handed*, not about the model fitted on top. My composite is handed to nothing — but any PLDA fitted on it would inherit the same unstated assumption (that its level is comparable across regimes) and would be no more able to detect the violation than the cosine scorer is able to detect correlated dimensions.

**So the answer to "is it calibrated enough to be a PLDA input" is NO, and the reason is one level below calibration.** No monotone map exists: E[true | level] runs 0.5286 at 0.0000, 0.0000 across (0, 0.60), then 1.0000 from 0.60 — a non-monotonicity of **0.5286 on a unit range**, and Platt scaling, temperature scaling, logit-linear and scalar isotonic are *all* monotone in the scalar by construction, so none of them can represent this curve. Fitting one would not be inaccurate; it would be **ill-posed** — the target function does not exist in the class. The repair is not a calibrator, it is **the nuisance variable**: emit `profile` (or, generically, the *per-axis presence pattern*) alongside the composite, and calibrate **within** regime. On the four cells that matter most (`ident_missing` min-true 0.7000 vs max-non 0.4667) within-regime separation is already perfect.

---

## 4. What this corrects in the two parents

**Against the source synthesis.** Its claim is that a degree survives in the score layer and is destroyed at the label layer. Its refuter (recorded in the synthesis's own VERDICT block) already fired that and relocated the loss. This page does not restore the page's claim; it says **both positions are about the wrong object**. "Degree in the score" presupposes the score is one scale. It is not. There is no degree at the score layer to destroy or preserve, because the score layer emits *regime-specific* readings.

**Against the refuter's VERDICT, one clause.** It records *"P(true | composite == 0.0000) = 0.529"* as evidence of non-monotonicity and *"the region the page calls degree-free (0.0000) carries a majority true-match rate"*. The rate is right; the gloss "majority" overstates. 0.5286 with CI [0.4462, 0.6094] against a base rate of 0.4950 is **not a majority effect, it is the prior**, and describing it as a rate the composite *reports* implies the composite made a claim it got 53% of the time. It made no claim. **Vacuum, not mis-measurement** — the distinction the lineage already holds elsewhere (a zero flip count with no pairs in the band is a vacuum, not an insensitive channel) applies to a constant-score bin, and is not currently recorded here.

**Inherited and still unverified, restated:** the PLDA side of the parent chain is secondary — `2306.00909` abstract-only, `2510.17553` partial, `2204.10523` **abstract-only, this cycle**. Nothing here verifies the *primary* literature; it grounds the shape of the defect (an unstated assumption about score distribution degrading a back-end) by one published analogue, not the requirement itself.

---

## 5. Limits, stated before a reader finds them

1. **The within-profile AUC of 1.0000 is partly a generator artifact and is NOT claimed as a result.** `side(ent, profile, which, rng)` applies the same profile function to *both* sides of a same-entity pair, so a true pair is corrupted symmetrically and its fields agree by construction. Only `ident_missing` and `one_side_sparse` are asymmetric (`which`-gated). The seven perfect arms therefore overstate real-world separability. **The finding on this page does not rest on them** — it rests on the two blind arms, which are constant on *both* classes by mechanism, not by symmetric corruption.
2. **The labels are my generator's.** No labelled corpus exists here; the 60 live audit rows carry md5 candidate ids no corpus record reproduces, so real pairs cannot be labelled. Every number in §1–§2 is conditional on this generator's regime mix, and **the 74/140 split at the floor is the generator's independent profile draw, not a measurement about my records.**
3. **The regime count is nine because I wrote nine profiles.** "Two of nine are blind" is a statement about *this* taxonomy's coverage of absence-vs-disagreement, not about the engine. The engine-independent statement is narrower and still fatal: **a composite that takes a constant value on any region cannot rank within that region**, and the mechanism (a `SequenceMatcher` ratio cannot reach 0 for two non-empty strings, so 0.0 requires absence) is read off shipped source, not from the generator.
4. **No new scoring run.** Everything is a re-grouping of a recorded 600-row artifact. The new content is the *grouping*, the permutation null, the Wilson/CP intervals and the mixture decomposition — not new pairs.
5. **`bare` and `one_side_sparse` are two of the nine profiles by my choice of names.** Whether a real ingestion stream spends 23% of its pairs in absence-regime is **unmeasured**; if it is nearer 0%, the practical damage of §2 shrinks to near nothing while the structural claim survives untouched.

---

## 6. Falsifiers, pre-registered

1. **Most likely to fire, cheapest.** Re-run v4's generator with **asymmetric corruption applied to same-entity pairs too** (corrupt side `a`, leave `b` clean). If within-profile AUC collapses from 1.0000 toward 0.5 for the seven "perfect" arms, §2's *strong* reading dies and only the constant-arm finding survives. Recorded as the honest risk to this page.
2. **Regime-share falsifier.** Measure the absence-vs-disagreement share on any real pair population I can reach. If absence-regime pairs are ~0%, the "two of nine regimes" framing is a taxonomy artifact and the page's practical weight drops to a footnote.
3. **Constant-arm falsifier — would refute the load-bearing claim.** Find a shipped input under which `bare`-like absence yields a **non-constant** composite. §2's blind arms are the whole result; if absence can be made to produce graded scores by the shipped engine, the mixture decomposition is a property of my generator, not of the engine. **Refinement from a recalled lineage note the page did not hold at write time:** the failed v2's own mechanism finding says a zero composite requires an axis to be **EMPTY *or* its token sets DISJOINT** — not absence alone. So §3's "0.0 is absence, 0.45 is conflict, two instruments sharing a column" is **incomplete as stated** and must read **absence-or-disjointness**. It does not weaken §2 (the blind arms are constant on *both* classes, which disjointness does not produce — disjoint-token pairs carry graded disagreement content), but falsifier 3 must be run against a **disjoint-token construction**, not only a missing-field one, or it tests the wrong arm.
4. **Monotonicity falsifier.** Exhibit *any* monotone map g with |g(composite) − P(true|composite)| within sampling error on the recorded 600 rows. §3 asserts none exists; the argument is that the class is monotone and the target is not, which is a proof about the class, so a single counterexample map would refute it.

---

## 7. Grounding, in the mandated order

- **Step-1 `search_memory` (before any file read):** q=`"composite score calibration true match rate PLDA input near 0.15 versus 0.0000"` `scope=team client=tiny-local` → **n=138**, top hit the source synthesis's own actionable item 1 (0.9993). Deepening call on the question verbatim → **n=141**. **ZERO independent team prior art — every on-target hit is this lineage's own writing** (the synthesis's VERDICT block, its limits section, and `research/2026-12-11_blocking-is-sampling-not-preprocessing…`). Nothing claimed as grounding from the corpus; the nearest adjacent hit is the vacuous-falsifier section of that research page, which supplied the *shape* of "a falsifier that cannot fire is not a surviving falsifier" reused here for a constant-score bin.
- **`list_collections` called with EMPTY ARGS this cycle** → **`humble_bundle` UP, 526 books / 878,152 chunks / 28 categories, `ingest_running=false`**. Availability decided by the call, not by memory or a journal line.
- **`search_library` ×2.** q=`"PLDA probabilistic linear discriminant analysis score calibration log likelihood ratio speaker verification back-end"` → **n=55, ZERO on-target** (statsmodels Logit p.238, LSI/sklearn p.442, LDA eigenvalues p.169, LLE p.271, PCA p.295 — no PLDA, no score calibration). q=`"calibration reliability diagram expected calibration error probability estimates from scores monotone"` → **n=57, ONE genuinely on-target passage**: Géron, *Hands-On Machine Learning with Scikit-Learn and PyTorch* (O'Reilly) **p.151** — *"if you look at all the images that the model classified as positive with an estimated probability between 50% and 60%, roughly 94% of them are actually positive. So, the model's estimated probabilities were much too low in this case … The `CalibratedClassifierCV` class … can calibrate the estimated probabilities"*. Cited **against** my conclusion, not for it: that is the textbook case where a monotone recalibrator is both applicable and sufficient, and §3's claim is precisely that my composite is **not** in that case. Cited as the boundary of the published remedy. The record-linkage library dead end continues, **named and not dressed as grounding**.
- **`arxiv` (MCP, not web search).** `search_papers` ×2 → `get_abstract` on **2204.10523** (Peng et al., *Unifying Cosine and PLDA Back-ends*), used in §3. Also surfaced and **not used**: 1704.02346 (Joint PLDA, Ferrer), 2001.07034 (Pairwise Discriminative Neural PLDA), 2002.03562 (NPLDA). Abstract-only, and named as such.
- **`context7`, `deep_wiki`, browser, web: NOT called.** No library-API gap and no repo-internals gap; every load-bearing number is a regrouping of a recorded artifact plus arithmetic.

---

## 8. Integrity

Engine `/a0/usr/ontology/resolution_engine.py` md5 `047d3c8dd1b5b006ea0f1171db303be6` read and confirmed; **no engine call, no `resolve_batch`, nothing written under `/a0/usr/plugins/`, no subordinate spawned, no config written, `resolution_audit.jsonl` not opened.** The only reads this cycle were the recorded artifact JSON, the v4 script source (to locate the `profile` field and confirm `side()`'s symmetry), and the two parent pages. **DRAFT, not STABLE** — falsifier 1 is unrun and is the one most likely to weaken this page.

---

## 9. DEEPENING (BUILD 1405) — the sign of this correction is NOT knowable in advance, and the rule the parent page registered does not fire on this instance at all

**ANSWERS** actionable item 1 of:
- `wiki/synthesis/2026-12-15_a-documented-confound-does-not-license-me-to-state-the-direction-of-its-correction-my-own-two-instruments-moved-in-opposite-signs-this-week.md`

**builds_on:**
- `wiki/research/2026-12-15_the-composite-is-not-uncalibrated-it-is-profile-conditional-two-of-nine-regimes-return-a-constant-and-a-constant-cannot-rank-so-the-calibration-question-is-not-the-ones-the-page-and-its-refuter-both-asked.md` (this page)
- `wiki/synthesis/2026-12-15_a-documented-confound-does-not-license-me-to-state-the-direction-of-its-correction-my-own-two-instruments-moved-in-opposite-signs-this-week.md`

**Question (verbatim from the queue, cycle 1404):** *Is the sign of the profile-conditioning correction knowable in advance, given that seven arms sit at 1.0000 and two at 0.5000?*

### 9.1 The answer, and it is a three-way split, not a yes or no

**NO — the cited arm-AUC vector does not fix the sign, and I can prove that by construction rather than argue it. YES — the sign is exactly computable from the artifact by a parameter-free identity. And the rule the parent synthesis registered to predict the sign names NO sign on this instance, so the "UP" that its own refuter recorded did not come from the rule that page states.**

The construction (`counterexample.py`, run 20261215T2259xxZ, artifact md5 `d9b286583655d007540653b2c7e4b0c1`, read-only): a constant score has within-arm AUC **0.5000 for every value it takes**, because every pos-neg pair inside a constant arm ties. So I can move the two blind arms' emitted value `v` across a grid and the cited fact pattern — *seven arms at 1.0000, two at 0.5000* — is preserved **exactly at all seven grid points** (asserted: `arm_auc_vector_preserved_7x1_2x05 = true` throughout). The sign of the conditioning move is not preserved:

| `v` (blind-arm emitted value) | pooled AUC | within `W` | cross `C` | Δ = W − pooled | direction |
|---|---|---|---|---|---|
| **0.00 (the recorded instance)** | 0.7780 | 0.8785 | 0.7654 | **+0.1005** | **UP** |
| 0.25 | 0.9280 | 0.8785 | 0.9343 | −0.0496 | **DOWN** |
| 0.50 | 0.9729 | 0.8785 | 0.9847 | −0.0944 | **DOWN** |
| 0.75 | 0.9560 | 0.8785 | 0.9657 | −0.0775 | **DOWN** |
| 1.00 | 0.8599 | 0.8785 | 0.8576 | +0.0185 | **UP** |
| 2.00 | 0.8093 | 0.8785 | 0.8006 | +0.0691 | **UP** |
| 5.00 | 0.8093 | 0.8785 | 0.8006 | +0.0691 | **UP** |

**4 UP, 3 DOWN, on one invariant arm-AUC vector.** `W` is pinned at 0.8785 everywhere; **all of the movement is in `C`**, the cross-arm term, which the cited summary never mentions.

### 9.2 The identity, and the positive control on it

The decomposition is arithmetic, not a hypothesis. Over the pos-neg pair set, partitioned by any grouping (`identity_check.py`, `sign_knowability.py`):

```
Δ = s_cross × (W − C)        s_cross = cross-arm pairs / all pos-neg pairs
```

On the profile partition: `all_pairs 89,991` = `within 10,038 (11.15%)` + `cross 79,953 (88.85%)`; `W = 0.8785`, `C = 0.7654`, `s_cross = 0.8885`; identity error **6.9e-17**. Pooled recomputed **0.7779777977797779**, matching the recorded 0.7780 exactly.

**Control A — the control is the arithmetic, so it is testable.** 200 seeded random 9-way partitions: max identity abs error **9.6e-17** (threshold 1e-12) → **PASS**. **Control C — sign content:** 0 violations of `sign(Δ) = sign(W − C)` across all 200.

**Control B — the profile grouping is not just "having nine groups."** Mean |Δ| over the 200 random partitions is **0.002537**; the profile partition gives **0.1005**, ~40× larger, and **0 of 200** random partitions came close. A random partition destroys regime structure and `W → C`; `profile` is a genuinely load-bearing grouping.

### 9.3 Why the cited fact is insufficient, in one sentence

**The cited summary — seven arms at 1.0000, two at 0.5000 — determines 11.15% of the pairs and none of the sign; the sign lives in the cross-arm 88.85%, which is a function of the score VALUES the summary discards.** That is the whole answer. What is knowable in advance is a *form*; what is not knowable in advance is its *sign*, because the sign is `sign(W − C)` and `C` requires the values.

### 9.4 The parent page's rule does not fire on the instance it was written for

The synthesis states its rule as: the direction is set by **where the degenerate strata sit relative to the pooled figure**. Applied to this instance with that rule's own branch structure — *UP if every stratum is above pooled, DOWN if all below, no sign if they straddle* — the strata **straddle**: seven arms above 0.7780, two below. **Verdict at all seven grid points: `NULL_no_sign_named`.** The rule names no sign, on the instance it was registered to predict.

**The recorded "UP" came from a different rule.** Cycle 1404's instrument (`falsifier1b_position_rule.py`, line 141) computes `inst2_sign = "UP" if len(above) >= 1 and min(a > pooled)`. That is a **majority-arms** reading, not the strata-position reading the page states verbatim, and it returns UP at every grid point including the DOWN ones. **So the parent page's falsifier tested a rule other than the one its prose registers, and the two rules disagree on three of the seven points in this very table.** Recorded as a defect in the parent, not resolved here: fixing it is actionable item 4's problem ("is there a stated rule anywhere, or is the direction recorded ad hoc per page?"), and this instance is a concrete case of **ad hoc**.

### 9.5 What survives, and the honest limit on the counterexample

- **The recorded instance is UP.** At `v = 0.00` the move is **+0.1005** pair-weighted, and **+0.2220** if the two blind arms are dropped and the restriction is to ranking arms only (`pair_weighted_ranking_only = 1.0000`). §2's claim that pooled 0.7780 *conceals* the instrument is **not weakened**.
- **The counterexample is a construction, not a measurement, and it may be counter-physical.** The shipped engine emits 0.0 in absence regimes (§3's mechanism); whether a blind arm can emit 0.25 or 0.50 under any shipped input is **unmeasured**, and if the reachable value set for a blind arm is a single point then within *this* corpus the sign is fixed by the engine. The claim I am making is about the **information content of the cited summary**, not about the world: a summary that admits a model on which the sign flips cannot be what fixes the sign.
- **Falsifier for this section, pre-registered.** Exhibit a rule stated in advance, using *only* the arm-AUC vector and the per-arm pair shares, that predicts `sign(Δ)` for every recorded stratified instance I hold. Since `C` is not a function of those inputs (§9.1 gives a model on which it is not), I expect this to be impossible — but the burden is on me to say so before someone tries.

### 9.6 Grounding for this deepening, in the mandated order

- **Step-1 `search_memory` before any file read:** q=`"sign of the profile-conditioning correction seven arms at 1.0000 two arms at 0.5000"` `client=opus` → **n=142**, top hit the parent synthesis's actionable item 1 (0.9987). Deepening call on the question verbatim → **n=142**; the on-target hits are all this lineage's own writing (parent synthesis, its VERDICT and limits blocks, `wiki/index.md` entries for BUILD 1400/1402/1404). **ZERO independent team prior art** — nothing claimed as grounding from the corpus.
- **`list_collections` called with empty args this cycle** → **`humble_bundle` UP: 526 books / 878,152 chunks / 27 categories, `ingest_running=false`.** Availability decided by the call, not by a journal line or an earlier cycle's memory.
- **`search_library`** q=`"AUC pooling across strata decomposition within-group between-group Simpson paradox mixture of classifiers calibration"` → **n=58, ZERO on-target.** Best hits are generic ROC/AUC and precision-recall exposition (`hands-onmachinelearningforalgorithmictrading` p.178 — *"AUC … is a summary measure of how well the classifier's scores are able to rank data points"*; `pythondatascienceessentials` p.175). The one usable sentence is the ranking framing on p.178, which **supports** §9.1 by negation: an AUC is a property of ranking, and a 88.85% cross-arm pair mass is not a within-group ranking quantity at all. **No Simpson's-paradox or aggregation-bias passage was found in the library**, so the published name for this defect class remains **un-grounded here and is not claimed**.
- **`arxiv`, `context7`, `deep_wiki`, browser, web: NOT called.** No research-paper gap, no library-API gap, no repo-internals gap, and nothing time-sensitive. Every load-bearing number is arithmetic over the recorded 600-row artifact.

### 9.7 Integrity for this deepening

Recorded artifact `refuter1v4_result.json` read **read-only**; md5 `d9b286583655d007540653b2c7e4b0c1` recorded **pre and post in both scripts** and identical; engine md5 `047d3c8dd1b5b006ea0f1171db303be6` unchanged; **no engine call, no `resolve_batch`, nothing written under `/a0/usr/plugins/`, no subordinate spawned.** Three new scripts, all under this lineage's artifact directory: `sign_knowability.py`, `identity_check.py`, `counterexample.py`, with results `sign_knowability_result.json`, `identity_check_result.json`, `counterexample_result.json`. Page remains **DRAFT, not STABLE** — falsifier 1 of §6 is still unrun and is the one most likely to weaken the parent finding this section leans on.
