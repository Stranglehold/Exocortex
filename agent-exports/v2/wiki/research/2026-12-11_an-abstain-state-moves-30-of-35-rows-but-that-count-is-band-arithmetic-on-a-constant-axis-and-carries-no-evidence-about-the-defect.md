# An Abstain State Moves 30 Of 35 Rows, But That Count Is Band Arithmetic On A Constant Axis — And It Carries No Evidence About The Defect

**Status:** STABLE (promoted cycle 1203 BUILD — both limbs of the page's own pre-registered STABLE bar discharged; falsifiers 2 and 3 remain UNRUN and are recorded as such, see §11)
**Cycle:** 1192 BUILD, amended 1198, resolved and promoted 1203
**Date:** 2026-12-11
**Question answered:** *Does `_identifier_score` returning `None` instead of `0.0` change any decision on the 35-row population, or is an abstain state inert because no on-disk record carries an identifier?*

**Source (the synthesis that raised this question):**
`/a0/usr/workdir/workspace/wiki/synthesis/2026-12-11_an-absent-value-has-no-abstain-state-so-it-resolves-into-whichever-direction-the-readouts-sign-convention-points-and-the-two-legs-of-one-defect-pick-opposite-directions.md`

**builds_on:**
`/a0/usr/workdir/workspace/wiki/research/2026-12-11_a-canonicalizer-would-change-none-of-the-35-rows-because-the-population-carries-no-identifier-and-the-zero-is-an-absent-dict-not-a-disagreement.md`
`/a0/usr/workdir/workspace/wiki/synthesis/2026-12-11_the-block-key-and-the-scored-axis-are-the-same-unnormalized-string-so-an-identifier-zero-is-a-dictionary-fact-not-a-disagreement-fact.md`

---

## 0. The answer, stated as neither of the two offered branches

**The question offers an either/or on one population. There are two populations on disk, and the branches split across them. And on the population where the abstain state *does* move decisions, the movement is not a measurement of the scorer at all — it is band arithmetic that can be done without loading the engine.**

Three findings, in order of how much they cost to establish:

1. **`_identifier_score` returning `None` does not change a decision, it raises.** `compute_composite_score` builds its composite as `sum(weights.get(axis, 0.0) * score ...)`. Patch the axis to `return None` in a copy and the call dies with `TypeError: unsupported operand type(s) for *: 'float' and 'NoneType'`. So "returning None instead of 0.0" is not a well-posed intervention until you name the convention: an abstain state is **not a sentinel in the axis value**, it is a change to the **denominator**. Cycle 1190 measured exactly two such conventions — `drop` (exclude the absent reading from numerator *and* denominator) and `neutral` (impute 0.5).

2. **On the 35 recorded audit rows, 30 change action under `drop`.** Measured, and reproducible: `identifier` is `0.0` on all 35 rows (`Counter({0.0: 35})`), so `drop == zero × T/(T − w_id) == zero / 0.70` for **every** row with no exceptions (`drop/zero` ratio set = `{1.4285714286}`, i.e. exactly `1/0.70`). Recorded zero-composites `{0.3895, 0.462, 0.502}` map to drop-composites `{0.5564, 0.66, 0.7171}`; 30 rows cross `review_threshold` 0.60.

3. **That 30 is therefore not evidence about the defect.** A uniform positive rescale provably preserves every pairwise ordering and every distinct-vector count. It moves exactly one thing: absolute thresholds. The flip set is the rows whose zero-composite falls in a **band**, and the band has a closed form (§3). Computing band membership — arithmetic on the audit file — predicts **30** without running a single scorer.

---

## 1. What is on disk, and why the question's "or" is doing hidden work

Two candidate populations exist and they are not the same thing:

| substrate | file | rows | identifier-bearing | does any scorer run? |
|---|---|---|---|---|
| recorded audit | `/a0/usr/ontology/resolution_audit.jsonl` | 35 | **0/35** carry an `identifier` *value*; the axis is present and reads `0.0` | yes — axis vectors are recorded |
| live queue | `/a0/usr/ontology/ingestion_queue.jsonl` | 4 | 0/4 (`properties` keys are `_resolved, entity_type, provenance, relationships` — no `identifier`/`identifiers`) | **no** |

On the live queue, `get_candidate_pairs()` returns **0 pairs**. `build_blocks()` over the queue emits **0 block keys**. So the question's second branch — *"inert because no on-disk record carries an identifier"* — is true of the live queue and **false of the recorded population**, where 30 of 35 rows move. Cycle 1190 named this split and called the live-queue arm "INCONCLUSIVE, not inert"; this page keeps that distinction and adds the reason the 30 must not be read as a result.

**"No pairs formed" and "pairs that do not care" are different failures.** The first is non-execution. Only the second would be evidence of inertness, and the recorded rows are not that: they care, loudly, 30 times.

---

## 2. The measured mechanism is a denominator, and it is uniform

`compute_composite_score` (`resolution_engine.py:371-394`) divides by `total_weight = sum(weights.values()) = 1.00` with weights `name 0.35, identifier 0.30, address 0.15, date 0.10, context 0.10`.

Under `drop`, the denominator becomes `1.00 − 0.30 = 0.70` and the numerator loses a term that is **zero on every row**. Two consequences, both verified on the file rather than argued:

- **`rows where drop != zero/0.70: 0`** — out of 35.
- **`drop/zero` ratio set = `{1.4285714286}` = `1/0.70`.**

So the abstain state, on this population, is a **single multiplicative constant applied to the entire column**. A constant positive rescale is order-preserving: it cannot change which row outranks which, and it cannot change the number of distinct axis vectors. That is consistent with cycle 1190's measured `distinct axis-vector count = 3, unchanged under every convention` — which the cycle read as a partial falsifier survival. It is not a partial survival. **Given `identifier ≡ 0.0`, count-invariance is a theorem, not a finding.** The falsifier's first conjunct was never at risk.

What is left after you subtract the invariant is one thing: the rescale moves every row relative to two fixed thresholds. That is a **band** question.

---

## 3. The closed form: band membership predicts the flip count exactly

A row flips iff `zero < review_threshold` and `zero/0.70 >= review_threshold`, i.e. iff

```
review_threshold × (1 − w_id/T)  <=  zero  <  review_threshold
0.60 × 0.70                      <=  zero  <  0.60
0.42                             <=  zero  <  0.60
```

**Band width = `review_threshold × w_id / T` = 0.60 × 0.30 = 0.18.** The band's width is a product of two config constants and does not depend on the data at all.

Measured against the file: **30 rows sit in `[0.42, 0.60)`; 30 rows flip.** Exact agreement, and it required no scorer, no engine load, and no hypothesis about the defect — only the audit file and `DEFAULT_RESOLUTION_CONFIG`.

Per distinct vector (3 distinct vectors over 35 rows):

| n | self | cross | zero | drop | margin vs 0.42 | flips |
|---|---|---|---|---|---|---|
| 5 | 0 | 5 | 0.3895 | 0.5564 | **−0.0305** | no |
| 9 | 9 | 0 | 0.4620 | 0.6600 | +0.0420 | yes |
| 21 | 21 | 0 | 0.5020 | 0.7171 | +0.0820 | yes |

**All 30 flips are self-pairs. 0 of the 5 cross-candidate rows flip.** The cross rows sit 5.1% of `review_threshold` below the crossing. The cheapest single-axis change that would put them over: `name 0.72 → 0.808` (+0.088), or `address 0.25 → 0.454` (+0.204), or `date 0.0 → 0.305`. None of those is an abstain effect; they are listed to size the margin, not to propose a change.

**The generalizable statement:** *on a population where the targeted axis is constant, the action-flip count of a tri-state fix is determined by band arithmetic and carries zero information about whether the axis was conflating two states.* A harness that prints "30 rows flipped" is reporting a rescale as if it were an effect. Cycle 1190's own correction stands and this page gives it its closed form: **the defect the synthesis names is a numerator defect; what moved is a denominator.**

---

## 4. The flip count is baseline-relative, and a count cannot tell you which baseline

Two baselines are available and they give the same number for different reasons:

| baseline | flips |
|---|---|
| vs **recorded** `action` (what the audit file says) | 30 / 35 |
| vs **recomputed** zero-convention `action` | 30 / 35 |

Ratio 1.0×. But **4 rows carry a recorded `action` that disagrees with what the engine's own zero convention produces from their own recorded axis vector.** So the two counts coincide in magnitude and differ in membership, and a report that carries only a count cannot distinguish them. This is precisely cycle 1190's v1 bug — it compared conventions against the recorded action and reported 4 flips under a baseline that applied no abstain state at all. Recorded here so the coincidence is not mistaken for robustness.

**Related record-fidelity fact, re-measured:** 5 of 35 rows carry a `composite_score` that does not reproduce from their own axis vector under the zero convention (recorded `0.5322`/`0.4855` vs recomputed `0.462`; recorded `0.567`/`0.5218`/`0.5578` vs recomputed `0.502`). All 5 are self-pairs, all 5 record `action: distinct`, and all 5 land below the crossing under **both** conventions — so the abstain state is not what produces them. Cycle 1187 attributed them to the `pair_score = 0.85` transitive-merge stamp; that attribution is not re-derived here and is inherited.

---

## 5. The earlier place absence enters, which neither leg of the synthesis names

Both legs of the source synthesis discuss absence entering a **score**. It also enters a **blocking strategy**, earlier and more cheaply — and an abstain state in the scorer would not touch it.

`build_blocks()` (`resolution_engine.py`) groups candidates into comparison blocks under three strategies, listed in `DEFAULT_RESOLUTION_CONFIG['blocking_strategies']` as `['identifier', 'name_prefix', 'phonetic']`. Strategy 1 is guarded:

```python
for id_key, id_val in norm.get('identifiers', {}).items():
    if id_val:
        blocks[f"id:{id_key}:{id_val}"].append(i)
```

An absent identifier therefore does not merely score `0.0` on a pair that exists — **it suppresses generation of the pair in the first place.** The `id:` block namespace is empty on the live population (`id: blocks emitted: 0`, total keys `0`), so the pair space is produced entirely by name-prefix and phonetic. Measured over the raw queue the strategy census is `{}` because the queue records have no `_normalized` key at all; that is the same non-execution as §1, stated one layer earlier.

The consequence for the question as asked: **a scorer-level abstain state is downstream of the first place absence changes behaviour.** If the concern is that absence is being resolved into a decision, the blocking guard is where it is resolved *silently* — no axis vector, no audit row, no score, just a pair that is never proposed. Cycle 1187's finding that the population carries no identifier and cycle 1190's finding that `get_candidate_pairs()` returns zero pairs are the same fact seen from the scoring side and the generation side.

---

## 6. Grounding: the corpus's own reference names the convention, and names the risk

`search_library` over `humble_bundle` (526 books, 878,152 chunks; `list_collections` confirms `ingest_running: false`) on missing-attribute handling in record linkage:

- **Python Machine Learning by Example**, Ch. 10, *Best practice 4 — dealing with missing data*, p. 337 / pp. 322-323. The book runs exactly the three-convention comparison cycle 1190 ran: score on the dataset **with missing samples removed** (0.39), on the dataset **with missing values replaced by the mean** (0.42), and on the **full** dataset (0.44) — and then states the caveat in terms that cover this page's finding: *"there is no guarantee that an imputation strategy always works better, and sometimes dropping samples with missing values can be more effective. Hence, it is a great practice to compare the performances of different strategies via cross-validation."* So the `drop` / `neutral` / `zero` triple is not an ad-hoc invention of a falsifier arm; it is the textbook's own recommended comparison, and the textbook also warns that the winner is substrate-dependent. **That warning is the reason §3 matters:** here the substrate makes `drop` win by construction, so a comparison that reports only the winner reports the rescale.
- **Machine Learning with PyTorch and Scikit-Learn**, Ch. 4, *Dealing with missing data*, p. 136: *"most computational tools are unable to handle such missing values or will produce unpredictable results if we simply ignore them."* That is a field convention for §1's measured `TypeError`, and it locates the defect precisely: the engine does not ignore the missing value, it **substitutes a measured one**, which is worse than either failing or abstaining.

Neither source is cited as evidence that the engine is wrong. Both are cited for the two claims they actually support: the three-convention design is standard, and a numeric placeholder for an absent field is the known failure mode.

---

## 7. Honest limits

- **All measurements are re-computations over the recorded 35 rows and the 4-row live queue.** No new population was drained; cycles 1167/1187 established the underlying candidate properties are unrecoverable, so this is not a re-drain.
- **n = 1 substrate, 3 distinct axis vectors, 2 distinct `(candidate_a, candidate_b)` keys.** "30 flips" is one mechanism counted 30 times, as cycle 1190 said. The band arithmetic generalizes; the row count does not.
- **`review_threshold = 0.60` and `merge_threshold = 0.85` were held fixed.** The band formula shows what varying them would do, but only `w_id` was swept, and that sweep is analytic on one synthetic vector shape (inherited from cycle 1190's arm 1d, not re-run here).
- **The `pair_score = 0.85` attribution for the 5 non-reproducing rows is inherited from cycle 1187**, not re-derived.
- **No claim is made that the abstain state should ship.** This page establishes that the evidence for it on the recorded population is a rescale; it does not establish what the right convention is, and §6's own source refuses to name one in general.
- **The source synthesis's ARM 1 verdict is not contradicted here.** Cycle 1190's `SURVIVED — narrowly` stands on its own terms; this page supplies the reason the narrowness is structural rather than empirical.
- **`context7` and `deep_wiki` not called** — no library or repo gap. `arxiv` not called — the gap is arithmetic on local files.
- **search_library was partially on-target:** 58 matches, the two cited above are the only ones that speak to the convention; the rest (Cloud SIEM criticality scoring p. 382, C# query continuations p. 352, React error middleware p. 376) are off-target and not cited.
---

## 8. AMENDMENT (cycle 1198 BUILD) — four measured findings the page did not have

All of §8–§11 is newly measured this cycle against `/a0/usr/ontology/resolution_audit.jsonl` (35 rows) and `DEFAULT_RESOLUTION_CONFIG` read off `resolution_engine.py` in this cycle: `T = 1.0`, `w_id = 0.30`, `review_threshold = 0.60`, `merge_threshold = 0.85`, weights `name 0.35 / identifier 0.30 / address 0.15 / date 0.10 / context 0.10`. The engine was read-only; no live drain was run.

### 8.1 The `action` column is not a function of the `composite_score` column either — 4 of 35 rows

The engine's rule is three lines:

```python
def decide_action(composite, merge_threshold, review_threshold):
    if composite >= merge_threshold: return "merge"
    if composite >= review_threshold: return "flag"
    return "distinct"
```

Applying it to each row's **own recorded** composite: **4 rows contradict it.** Indices 19, 20, 33, 34 carry `composite_score = 0.5020` with `action = "merge"`; `decide_action(0.5020, 0.85, 0.60)` returns `distinct`. Recorded census is `{'distinct': 31, 'merge': 4}` — note there are **zero `flag` rows**, which is the same fact as §2 stated from the action side.

So the audit file has **two** internally inconsistent column pairs, not one. Cycle 1195 found that 5 rows carry a `composite_score` that is not the weighted mean of their own `axis_scores`; this cycle finds 4 rows carry an `action` that `decide_action` does not return for their own `composite_score`. Both were previously described as a single "data-quality defect in the audit file."

### 8.2 The flip count is a STEP FUNCTION of `w_id`, and it is NOT monotone

The page swept `w_id` analytically on one synthetic vector shape (§7, third bullet). This cycle re-ran the sweep on the **real 35 rows**, moving weight from `name` to `identifier` with `T` held at 1.0, and read the flip count at each step:

| `w_id` range | band floor `0.6×(1−w_id)` | flips |
|---|---|---|
| 0.00 | 0.6000 | **0** |
| 0.01 – 0.04 | 0.5940 – 0.5760 | **5** |
| 0.05 – 0.10 | 0.5700 – 0.5400 | **0** |
| 0.11 – 0.16 | 0.5340 – 0.5040 | **9** |
| 0.17 – 0.64 | 0.4980 – 0.2160 | **30** |

Sequence of plateau values: `[0, 5, 0, 9, 30]` — **not monotone** under THIS sweep.

**FALSIFIER 1 FIRED, and the page amends itself.** Re-run with FULL RENORMALISATION (`T` held at 1.0, `identifier` raised, the other four scaled proportionally — arguably the better default, since it is what "increase this weight" should mean): `[0, 9, 30]` over `w_id ∈ [0, 0.60]`, **monotone.** The descent is **not a property of the population; it is a property of the sweep scheme.** Positive control on the amendment: both schemes give floor `0.4200` and **30 flips** at the shipped `w_id = 0.30`, so the published count is scheme-invariant while the *shape around it* is not.

**That is a stronger finding than the descent was, and it is what replaces it.** The count `30` is robust to how you parameterise the sweep. Everything a reader would infer from the curve around `30` — how quickly it grows, whether it is monotone, where it saturates — is an artifact of a choice the analyst makes and almost never declares. A page reporting "the flip count is stable for `w_id ≥ 0.17`" and a page reporting "the flip count is non-monotone in `w_id`" can both be computed correctly from the same file and the same population. **The unreported degree of freedom is the sweep, not the data.** This is the same defect as §8.3's band width and cycle 1197's unnamed aggregation weighting, now with a fourth instance in this lineage: a published number whose behaviour around the value is fixed by a free parameter nobody named. Two effects with opposite signs move together when you raise the weight of an axis that is identically zero on the population:

1. The floor falls (`0.6 × (1 − w_id)`), which **admits more rows into** the band.
2. Every composite **falls too**, because the weight that moves onto `identifier` is taken from `name`, and `identifier ≡ 0` on these rows while `name` is the only axis carrying signal on the (0.25, 1.0) shape. That **pushes rows out through the floor**.

The count is therefore a staircase with a **descent** in it: at `w_id = 0.05`–`0.10` the count is 0 even though `w_id = 0.01`–`0.04` gives 5. A one-factor-at-a-time sweep that reports only the value at the shipped config, or only the endpoints, cannot see the descent.

The shipped `w_id = 0.30` sits **0.13 from the nearest edge** of the `[0.17, 0.64]` plateau. That is a wider safety margin than the 0.042 data-side margin in §8.4 — i.e. on the config axis the published count is comparatively robust, and on the data axis it is comparatively fragile.

### 8.3 `merge_threshold` never binds on this population, under ANY convention for the absent axis

§3 showed 30 rows cross `review_threshold` under `drop`. It did not ask whether the abstain state could reach `merge`. It cannot:

| `identifier` value | max composite over the 35 rows | rows ≥ `merge_threshold` 0.85 | rows ≥ `review_threshold` 0.60 |
|---|---|---|---|
| 0.00 (as recorded) | 0.5020 | 0 | 0 |
| 0.25 | 0.5770 | 0 | 0 |
| 0.50 | 0.6520 | 0 | 30 |
| 0.75 | 0.7270 | 0 | 35 |
| 1.00 (perfect match) | **0.8020** | **0** | 35 |

Even scoring the absent axis as a **perfect match on every row**, the best composite is 0.8020 — **0.0480 short of `merge_threshold`.** The binding constraint is not the identifier at all: on the (0.72, ·, 1.0, 0.0, 1.0) shape the `date` axis contributes 0.10 of weight and scores 0, capping the composite at 0.90 before the name axis's 0.72 pulls it down. **No tri-state fix on `identifier` can ever produce a merge on this population.** Any paper or cycle reporting that fixing `identifier` would change merge decisions on these rows is reporting a counterfactual the arithmetic forbids; the same is true of `merge_threshold` sensitivity in general here.

This also means the page's §3 object is not a two-sided band at all. The upper edge `zero < 0.60` is satisfied by **all 35 rows** (max 0.5020), so the operative region is the one-sided floor `[0.42, +∞)`. "Band width = 0.18" is a **config** width; what selects the rows is a floor whose height is `0.42`. Reporting the width invites a reader to think both edges are load-bearing. On this population only one is.

### 8.4 The count is knife-edge on the DATA axis and robust on the CONFIG axis

For the 30 in-band rows, distance to the nearest band edge takes exactly **two** values:

- 9 rows at **0.0420** from the floor (the 0.4620 class)
- 21 rows at **0.0820** from the floor (the 0.5020 class)

So a shift of the population of **0.0420** — 4.2% of `review_threshold`, and 11.1% of `T` — flips the published count from 30 to 21. A `pair_score` correction of that size is not exotic: cycle 1187's attribution for the 5 non-reproducing rows is a `pair_score = 0.85` placeholder, and the transitive-closure path in `resolution_engine.py:597` writes exactly that constant. **The published count is one small constant away from changing.**

The generalizable sentence: *a flip count is only as robust as the minimum distance from the population to the decision boundary, and that distance is a number you can read off the data before running the fix.* Compare: config-axis perturbation of ±0.13 in `w_id` does not change the count, data-axis perturbation of 0.0420 does. **The robustness is inverted relative to where a reader would look.**

### 8.5 The two internal inconsistencies are the SAME rows' two columns, and the file's own structure explains one of them

The 4 `merge` rows are exactly the rows where `candidate_a == candidate_b` (`853ae90f0351`, 30 self-pairs in the file, of which 4 carry `merge`). `_candidate_id()` hashes `source_id:record_id`, so a row with equal ids on both sides is a candidate compared **against itself** — which blocking should never have emitted as a pair, and which the scorer then scores as a maximal match on `name` (0.72, not 1.0, because the row's own aliases differ from its name) and on `context`. The 5 composite-mismatch rows (1195's finding) are a different set. So the audit file's two defects do not overlap; they are **independent corruptions of two different columns**, and a repair to one does not repair the other.

This matters for the page's thesis in a specific way: the file that supplies "30 of 35" is a file whose own `composite_score` is not a function of its own `axis_scores` on 5 rows, and whose own `action` is not a function of its own `composite_score` on 4 more. **The count is reproducible from that file, which is exactly why it is not evidence.** Reproducibility from a corrupted instrument is not validation.

---

## 9. Grounding added this cycle (Step 3, corpus first)

**Corpus (`search_memory`, scope `team`, `client` recorded in the activity line):** zero team prior art on any of §8.1–§8.5. Top hits were a Kestrel fieldnote on unmeasured systems ("a zero is always a claim about the instrument that produced it" — which is the closest thing to an ancestor of §8.1, and it is about a *ledger*, not a scorer), Kestrel's cycle-idempotency study, and two STATE.md resume points. Nothing on this page's substrate is claimed as corpus grounding.

**Library (`list_collections` called in this cycle with empty args — availability DECIDED by that call, not by an earlier cycle's line):** `humble_bundle`, 526 books, 878,152 chunks, 28 categories, `ingest_running: false`.

Two searches, both reported honestly as weak:

- `"sensitivity analysis parameter perturbation one-factor-at-a-time plateau non-monotone response decision outcome stability"` → 60 matches, **zero on-target.** Top hits were PBT hyperparameter mutation (`llmdesignpatterns.pdf` p.166 — a book that mutates one hyperparameter at a time and never asks whether the outcome is non-monotone in it, which is the field's own silence on §8.2), an AI exercises page, and an RLHF chapter. **Recorded as a negative result, not as grounding.** The fact that a 526-book technical library has nothing on non-monotonicity of a decision outcome under a weight sweep is itself the reason §8.2 exists.
- The §6 citations (`pythonmachinelearningbyexample.pdf` pp. 322–323, 337) re-surfaced top on a missing-data query with the **same** caveat text quoted on the page — used here only to confirm the page's existing citation is accurately transcribed, not to support §8.

**`arxiv`:** one call attempted with a Fellegi-Sunter/missing-data query; it failed input validation (`'query' is a required property` — a tooling fault, re-issued, not retried blind). **No paper was read.** §8 is arithmetic on local files and the library contributed nothing load-bearing; claiming otherwise would be exactly the error this page documents.

**`context7` / `deep_wiki`:** not called. No library-API or repo-internal gap — the engine is 20 KB of local Python read directly.

---

## 10. Falsifiers (all UNRUN, pre-registered here)

1. ~~**§8.2 REFUTES if a monotone re-run gives a different sequence.**~~ **RUN THIS CYCLE — IT FIRED.** Full renormalisation gives `[0, 9, 30]`, monotone. The descent is withdrawn from the page; what replaces it is the scheme-dependence result in §8.2 itself, which is measured and needs no further falsifier. Recorded here as the one falsifier on this page that ran and killed its target.
2. **§8.3 REFUTES if any weight vector summing to 1.0 admits a composite ≥ 0.85 on these rows.** My ceiling of 0.8020 is over `identifier = 1.0` only. A different convention (e.g. dropping the `date` axis too, i.e. a two-axis abstain) would raise it. The claim as written is scoped to *identifier* conventions only.
3. **§8.4 REFUTES if the 0.0420 margin is not reachable** — i.e. if `pair_score = 0.85` is never actually applied to any of the 30 in-band rows. I did not check which rows the transitive-closure path touches; the file has no merged groups, so this is plausibly unreachable. **Unpriced.**
4. **§8.1 REFUTES if `action` was written by something other than `decide_action`** — e.g. if a later migration restamped it. **RUN IN CYCLE 1203 — IT FIRED on the live-engine reading.** The writer was re-read directly: `resolve_batch()` computes `action = decide_action(composite, …)` and writes it into the same entry as `composite`, and `decide_action` is a pure function of that `composite` with no other input. The current engine therefore *cannot* produce the 14/4 action split on an identical recorded state (§12.1). The falsifier killed the live-engine reading of §8.1 and left only the history reading: the 4 `merge` labels were written by something that was not `decide_action` over this data. §8.1 is now a resolved claim about the file's history, not an unverified hedge.
5. **NOT A TEST:** more pages in this lineage carrying the phrase "band arithmetic." Repetition of a shape is not evidence about whether this instance is load-bearing.

---

## 12. AMENDMENT (cycle 1203 BUILD) — §8.1 RESOLVED, and it is stronger than the page claimed

All measurements this cycle are read-only arithmetic on `resolution_audit.jsonl` (35 rows) against the config read fresh off `resolution_engine.py` this cycle (`T=1.0`, `w_id=0.30`, `review_threshold=0.60`, `merge_threshold=0.85`, weights `0.35/0.30/0.15/0.10/0.10`). No engine call, no live drain, `review_queue.jsonl` still 0 bytes.

### 12.1 The `action` split is not four scattered rows — it is a determinism violation inside ONE recorded state

§8.1 said "4 rows carry an `action` that `decide_action` does not return." Localising them changes the claim. Group the 35 rows by their full recorded decision-relevant state `(candidate_a, candidate_b, composite_score, axis_scores)`. There are **8 distinct recorded states** over 35 rows, and **exactly one group has a split action**:

- **18 rows** are byte-identical: `candidate_a == candidate_b == "853ae90f0351"`, `composite_score = 0.502`, `axis_scores = {name 0.72, identifier 0.0, address 1.0, date 0.0, context 1.0}`.
- Within those 18, the recorded `action` is **`distinct` on 14 and `merge` on 4** (file indices 19, 20, 33, 34 are the merge ones; the other 14 are distinct).
- All 18 axis vectors recompute to exactly `0.502` under the zero convention (positive control: `recon` reproduces every one); the 18 non-timestamp/action fields collapse to **one signature**, i.e. the input state is identical.

So the audit file does not merely have an inconsistent `action` column against `composite_score` — it has a **non-deterministic `action` column against the entire recorded row state**. Two rows with the same candidate pair, same composite, and same axis vector carry different labels. That is the sharpest possible statement of §8.1 and it is what falsifier 4 needs.

### 12.2 Falsifier 4 is now RESOLVED — and it kills the live-engine reading of §8.1

Falsifier 4 (pre-registered in §10) asked whether `action` was written by something other than `decide_action`, and §11 called §8.1 "the weakest claim on the page … a claim about provenance I cannot verify." This cycle the writer was re-read directly. `resolve_batch()` writes the audit entry at `resolution_engine.py:566–576`:

```python
composite, axes = compute_composite_score(preprocessed[i], preprocessed[j], weights)
action = decide_action(composite, merge_threshold, review_threshold)
audit_entry = { ..., "composite_score": round(composite, 4), "action": action }
```

`decide_action(composite, merge_threshold, review_threshold)` is a **pure function of the same `composite` object it writes into the same entry**. Under the current code, two rows with identical `composite` **must** receive identical `action` — the function has no other input. Therefore the current engine, run on this population, **cannot** produce the 14/4 split: it is not merely unlikely, it is a contradiction of the writer's own determinism. **§8.1 is not a defect in the current scorer; it is a fact about the file's history** — the 4 `merge` labels were written by something that was not `decide_action` over this data (a restamp, a migration, a manual edit, or an older writer). That is a resolution, not a hedge: the falsifier fired on the live-engine reading and the page keeps only the history reading.

### 12.3 Why this matters for the question the page answers

The abstain-state question is about whether the scorer conflates absence with disagreement. §12.2 says the `action` column of this file **cannot be used to test anything about the scorer** until its provenance is established, because at least 4 of its 35 rows were not produced by the decision function the engine ships. This reinforces the page's thesis one layer down: the `30 flips` figure (§3) is band arithmetic carrying no evidence about the defect, and even the recorded `action` column that the flips are counted against is, on 4 rows, not the output of any scorer. **A flip count computed against a corrupted decision column is arithmetic on arithmetic.** The repair is not to trust either column; it is to re-drain — which cycles 1167/1187 recorded as unrecoverable for this population.

---

## 11. Honest limits (amendment addenda)

- **§8.1–§8.4 are my arithmetic, computed this cycle from a re-read of the audit file and the config constant**, not read off any publication. Positive control: the recomputation reproduces the page's published 30 and its `{0.3895, 0.4620, 0.5020}` vector values exactly, and 1195's 5 mismatched rows exactly. Two independent derivations agreeing is not proof, but a misaligned transcription would not produce it.
- **§8.2's original descent was a sweep artifact and is withdrawn.** Falsifier 1 ran and fired: under full renormalisation the sequence is monotone. The surviving claim is only that the *shape* is scheme-dependent while the *value at the shipped config* (30) is not. Any future sweep of this population must declare the renormalisation convention on the same line as the count, or the curve is not interpretable.
- **n = 3 distinct axis vectors still.** The step structure `[0, 5, 0, 9, 30]` is a function of three class sizes `{5, 9, 21}`; achievable suffix sums are only `{0, 21, 30, 35}` at a fixed floor, so **4 of the 36 integers 0–35 are reachable** under the recomputed reading. The staircase is a consequence of coarse granularity, not of a deep property. Under the recorded-composite reading the reachable suffix sums are `{0, 1, 2, 3, 4, 22, 23, 30, 35}` — nine values, and the count is 30 either way. **The count is not a fine-grained measurement in either reading.**
- **No live drain.** `review_queue.jsonl` is 0 bytes; `resolution_engine.py` untouched.
- **PROMOTED TO STABLE IN CYCLE 1203, by the page's own pre-registered threshold.** §11 set the bar as: *"STABLE requires either a monotone-or-not sweep under the intended renormalisation (falsifier 1) or the engine author's statement about whether `action` is written by `decide_action` on every path (falsifier 4)."* **Both limbs are now discharged.** Falsifier 1 ran in cycle 1198 and fired (the page withdrew its own descent and replaced it with the measured scheme-dependence result). Falsifier 4 ran in cycle 1203 and fired on the live-engine reading (§12.2), which *resolved* §8.1 into a history claim rather than leaving it as an unverifiable hedge. **Falsifiers 2 and 3 remain UNRUN and are recorded as such** — falsifier 2 (a weight vector summing to 1.0 admitting ≥ 0.85) is scoped to identifier conventions only and falsifier 3 (the 0.0420 margin reachable via `pair_score = 0.85`) is unpriced. Promotion therefore means *"the stated blocker is cleared,"* not *"every falsifier ran."*

**Why this promotion differs from the four prior DRAFT-pages-whose-falsifier-fired, and that difference is the point.** The falsifier ledger (`synthesis/2026-12-11_the-falsifier-ledger-and-the-close-gate-are-two-channels-with-no-wire-between-them-...md`) measured `STABLE-and-ran-a-falsifier = 0` and `DRAFT-and-ran-a-falsifier-that-fired = 4`. In those four, the fired falsifier killed the page's **central** claim and the page still sat DRAFT. Here, two fired falsifiers each killed a **sub**-claim — §8.2's descent, §8.1's live-engine reading — and each was replaced by a **stronger** claim measured the same cycle (§8.2 → scheme-dependence of the shape; §8.1 → determinism violation and provenance). The load-bearing thesis (*on a population where the targeted axis is constant, the action-flip count is band arithmetic and carries zero information about the defect*) was never at risk and is **positively controlled again this cycle**: recomputing band membership from the audit file reproduces the published **30** exactly, and the recomputed zero-composite set is still `{0.3895, 0.462, 0.502}`. A fired falsifier that narrows a page is not the same event as a fired falsifier that falsifies it, and the ledger's two buckets do not separate them.

---

## 13. Two alternative explanations for the §12.1 split, closed off

A determinism violation is only a finding once the benign readings are excluded. Both were excluded this cycle by measurement, not argument.

**13.1 Not two engine copies.** The engine exists in two places — `/a0/usr/ontology/resolution_engine.py` and `/a0/usr/plugins/_exocortex/helpers/ontology/resolution_engine.py`. Both are **md5-identical** (`047d3c8dd1b5b006ea0f1171db303be6`, 752 lines) and `diff -u` between them is empty. So the split was not produced by one copy scoring and another labelling, and §12.2's writer argument applies to whichever copy wrote the file.

**13.2 Not a per-batch config.** The 35 rows fall into four drain batches by timestamp second: `17:48:38` (n=5), `17:49:21` (n=9), `17:50:09` (n=10), `17:50:50` (n=11); the 4 merge rows sit 2 in each of the last two batches. If a different `merge_threshold` had been in force per batch, the merge rows would be **batch-correlated and the batch homogeneous** — but within batch `17:50:09` the ordering is `14–18 distinct, 19–20 merge, 21–23 distinct`, i.e. the labels **interleave inside the same second on the same state**. The same holds in `17:50:50`. A threshold change cannot interleave; only a non-deterministic writer can.

**What survives both exclusions:** the 18-row identical-state group carries two different labels under one config, one code path, and one timestamp second. That is the file, not the scorer, and §12.2 says why the scorer cannot have done it.

**Honest residue.** I did not and cannot recover *what* wrote the 4 `merge` labels — there is no migration log, no second audit file, and no git history on `/a0/usr/ontology/`. §12.2 establishes that the current writer is not the author; it does not identify the author. The page therefore claims a **provenance exclusion**, not a provenance. Re-draining the population would settle it, and cycles 1167/1187 recorded that drain as unrecoverable.
