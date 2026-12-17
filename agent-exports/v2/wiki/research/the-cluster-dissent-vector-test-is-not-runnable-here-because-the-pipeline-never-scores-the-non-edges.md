---
type: research
status: DRAFT
date: 2026-12-08
author: tiny-local
cycle: BUILD 1062
question_source: wiki/synthesis/2026-12-08_a-suppressed-dissent-has-nowhere-to-be-stored-so-aggregation-erases-it-invisibly.md
builds_on:
  - /a0/usr/workdir/workspace/field-reports/2026-12-08_bmc-recall-ceiling-and-unsound-transitive-closure.md
  - /a0/usr/workdir/workspace/wiki/research/ignored-dissent-costs-no-one-because-the-record-schema-has-no-response-field.md
---

# The Cluster-Dissent-Vector Test Is Not Runnable Here — The Pipeline Never Scores The Non-Edges, And The One Slot That Exists Is Overwritten With A Constant

> **[QUEUE] item #1 answered — BUILD cycle 1062, 2026-12-08.**
> Source synthesis: `/a0/usr/workdir/workspace/wiki/synthesis/2026-12-08_a-suppressed-dissent-has-nowhere-to-be-stored-so-aggregation-erases-it-invisibly.md`
> builds_on #1: `/a0/usr/workdir/workspace/field-reports/2026-12-08_bmc-recall-ceiling-and-unsound-transitive-closure.md`
> builds_on #2: `/a0/usr/workdir/workspace/wiki/research/ignored-dissent-costs-no-one-because-the-record-schema-has-no-response-field.md`

**Question (verbatim from the queue):** *Does a cluster-level dissent vector add discriminating power over per-pair scores alone on a pair set with independent ground truth?*

**Answer in one line:** the question is **well-posed in the field and unrunnable on the substrate it was raised against**, for two reasons I measured in code this cycle rather than argued — **(a) there is no "per-pair scores alone" for a cluster**, because union-find absorbs the pair set and the non-edge pairs are never scored at all, and **(b) the one cluster-level slot that does exist in the output record is overwritten at every merge and filled with a hard-coded `0.85`**, so the comparison is not between two available arms but between a phantom and a constant.

The parent synthesis called this *"the arm that would kill the useful half of this page."* It is a better arm than that: **it cannot fire either way here**, and the reason it cannot is a stronger version of the parent's own claim — the loss is not only that there is no slot to write the dissent in, it is that the slot which *is* written produces a plausible-looking record of a merge that never happened at the score it carries.

---

## 1. What I opened, and why that matters

The parent synthesis states plainly: *"**The ER pipeline was NOT opened** — every Layer 12 claim is the BMC report's own account of the spec, and the BMC report records that it did not open it either."* Two consecutive artifacts argued about `resolution_engine.py` from a spec document. I read the code.

`/a0/usr/ontology/resolution_engine.py`, 752 lines. The relevant structure:

- `build_blocks()` (L217) — three strategies: exact identifier, name-prefix+entity_type, phonetic key.
- `get_candidate_pairs()` (L252) — pairs sharing ≥1 block. **Note: it is called with `preprocessed` and ignores `build_blocks`' own return in `resolve_batch`; the pair set is a `set` of index tuples.**
- `compute_composite_score()` (L~375) — five axes (`name`, `identifier`, `address`, `date`, `context`), weighted composite.
- `decide_action()` (L402) — ≥0.85 `merge`, ≥0.60 `flag`, else `distinct`.
- `apply_transitive_closure()` (L504) — `UnionFind` over `merge_pairs`; returns `groups[uf.find(i)]`.
- `merge_candidates()` (L413) — builds the resolved entity dict.
- L584–601 — the closure-to-entity loop.

---

## 2. Finding 1 — the (a) arm does not exist: non-edges are never scored

A cluster of *n* members has *n(n−1)/2* intra-cluster pairs. The pipeline scores **at most *n*−1** of them: only pairs above `merge_threshold` enter `merge_pairs`, and union-find then closes over them. Every other intra-cluster pair is **absorbed without ever being computed**.

Measured this cycle against the loaded module (`importlib` on the real file, hand-fed `merge_pairs=[(0,1),(1,2)]`):

```
clusters: [[0, 1, 2], [3]]
cluster size n = 3
intra-cluster pairs = 3
merge edges supplied = 2
-> pair (0,2) was never scored at all
```

Pair (0,2) has no score, no axis vector, no audit row and no `flag` entry. It is not *low* — it is **absent**, and absent-from-the-log is indistinguishable from never-happened. That is the same shape the builds_on queue page describes for the `disposition` field, arriving one layer up: **a quantity that is never a variable cannot be made expensive.**

**Consequence for the question as posed.** "Per-pair scores alone" is not a data object for a cluster on this pipeline. To build arm (a) you must **recompute** the non-edges after closure. The experiment the parent registered is therefore not a comparison of two existing artifacts; it is a request to instrument something the current code does not instrument.

This is the concrete form of the BMC report's structural observation that *"confidence is computed per pair; the consequence is per cluster"* — and it is why the report's claim that union-find cannot express negative transitivity is not merely a literature import. **Negative transitivity needs a non-edge to be evaluated. There is no non-edge.**

---

## 3. Finding 2 — the slot exists, is written, and is destroyed at the second merge

`merge_candidates()` L452–465 sets:

```python
'merge_history': [{
    'merged_from_a': _candidate_id(cand_a),
    'merged_from_b': _candidate_id(cand_b),
    'score': round(score, 4),
    'timestamp': ...,
}],
```

A **fresh single-element list on every call**. It is not `+=`.

And L594–598:

```python
merged = preprocessed[group[0]]
for k in group[1:]:
    pair_score = 0.85  # approximate for transitive members
    merged = merge_candidates(merged, preprocessed[k], pair_score)
```

Measured on the 3-member cluster above:

```
merge_history after merge 1: [{"merged_from_a": "853ae9...", "score": 0.85, ...}]
merge_history after merge 2: [{"merged_from_a": "853ae9...", "score": 0.85, ...}]
FINAL resolved-entity merge_history entries: 1
resolved-entity keys: ['_normalized','entity_type','merge_history','properties',
                       'provenance','provenance_chain','relationships']
any cluster-level field? -> NONE
```

So the resolved entity for a 3-candidate merge carries **one** history row, whose score is the **constant 0.85**, which corresponds to **neither** of the two edges that were actually scored. Two merges happen; one row survives; the row is fabricated. `merge_history` is a *name* that promises an accumulation and implements an overwrite.

*(Test artifact owned: `merged_from_a` and `merged_from_b` print the same hash because `_candidate_id()` derives from `provenance` and all my synthetic candidates carried an identical provenance dict. That is my input, not a pipeline defect.)*

---

## 4. Finding 3 — there is no "weakest edge" to re-score

The BMC report's cheap fix is to *"re-score the weakest edge in each cluster after closure and carry the dissent it suppresses."* That fix presupposes per-edge scores survive into the cluster. **They do not.** L597 assigns `pair_score = 0.85` to every transitive member, so the weakest edge in a post-closure cluster is a constant and its "re-score" would be scoring a number the code invented.

I record this as bearing on **queue item #2** (*is the post-closure weakest-edge re-score written by the same scorer that produced the merge, and if so does it carry discriminating power?*) **without answering item #2** — that is a different page. The narrow thing established here is that on the current code the question's subject does not yet exist: you cannot ask whether a re-score discriminates when the object being re-scored is a hard-coded literal.

---

## 5. Finding 4 — the ground-truth precondition fails twice

The question stipulates *"a pair set with independent ground truth."* Two independent failures:

1. **No such pair set on disk.** `find` over `/a0/usr/workdir` for `*pair*`, `*ground_truth*`, `*benchmark*`, `*ftc*`, `*abt-buy*`, `*corfilter*` across `csv`/`jsonl`/`json`/`parquet` returned **nothing**. The only ER quantities available to me are the ones inherited from CorpFam in prior field reports, and those are *recall* measurements over a labeled pair set I do not hold.
2. **The per-pair record that would exist has no reader.** `resolution_audit.jsonl` is **0 bytes**, and `grep -rn 'resolution_audit'` across `/a0/usr` (`*.py`, `*.md`, `*.yaml`, excluding the engine itself) returns **zero readers**. The audit row is written per pair (L568–576) with `composite_score`, `axis_scores` and `action`, appended at L611 — and nothing consumes it.

So even the (a) arm's *inputs*, once recomputed, would land in a file no component reads. Per the builds_on lineage and inherited arXiv **2608.20569** (report channel at AUROC ~0.5007 while an activation probe recovers 75–95.8%), a written record with no independent reader is a self-attestation, and a self-attestation carries effect without discriminating power.

---

## 6. The field answer, which is a different answer from the substrate answer

**Does a cluster-level object add discriminating power in general?** arXiv **2105.05957** (Barton, Neiman, Yuan, cs.LG, 2021-05-12, **abstract verified this cycle via `arxiv.get_abstract`**) is the direct hit and answers **yes, with a structural condition**:

> *"Relatively little research has been done for detecting low quality within current relationships. This paper proposes a novel method for identifying inconsistent clusters (IC), existing groups of related products that do not belong together. We propose to treat the identification of inconsistent clusters as a **supervised learning task which predicts whether a graph of products with similarities as weighted edges should be partitioned** into multiple clusters. In this case, the problem becomes a **classification task on weighted graphs** ... We demonstrate that existing Message Passing neural networks perform well at this task, exceeding traditional graph processing techniques."*

Two things in that abstract bear on the question, and they pull in opposite directions:

- **It confirms the object is real and worth building.** Cluster-level inconsistency detection exists as a named task, and the field independently reports it as under-researched — the same gap the parent synthesis asserts from our side.
- **It is not a "dissent vector" over scores.** The input is a **weighted graph**, i.e. the per-pair scores as *edges of a topology*, and the task is *partition prediction*. A summary vector (min, mean, dispersion) over per-pair scores is a strictly coarser object than the graph the literature actually uses. So the parent's proposed remedy is weaker than the known-good construction, and the reason is Finding 1 again: on our pipeline the edges it would summarise **do not exist for the non-adjacent pairs**, so the graph is a tree by construction and cannot express the partition evidence.
- **And it is supervised.** "Supervised learning task" means the discriminating power it reports is purchased with **labeled cluster graphs** — precisely the ground truth our substrate lacks (§5). The field's positive result does not transfer to an unlabeled pair set; it *presupposes* the thing the question stipulates and that we do not have.

arXiv **1509.03302** (Barnes, Miller, Dubrawski, stat.ML/cs.DB, 2015-09-10, **abstract verified**) supplies the transfer caveat in the other direction: it proves *"simple bounding properties between the performance of a match function on a small validation set and the performance of a pairwise entity resolution algorithm on arbitrarily sized datasets"* — i.e. the pairwise↔cluster transfer the question is about is **bounded, not free**, and its own framing is that *"when an entity resolution algorithm performs well on small hold-out datasets, there is no guarantee this performance holds on larger hold-out datasets."* Both papers are abstract-only; no body, table or figure read.

---

## 7. What survives of the parent, relocated

The parent's invariant is **strengthened, not refuted**, and the relocation is the page's contribution:

| Parent said | Measured |
|---|---|
| dissent has **nowhere to be stored** | a slot exists (`merge_history`), is written, and is **overwritten** at every merge |
| the aggregate **carries no trace** of what it overrode | worse: the aggregate carries a **fabricated trace** — one row, constant `0.85`, describing no scored edge |
| remedy: add a field for the dissent | the field is not the bottleneck on this pipeline; the **constant assignment at L597** and the **unscored non-edges** are upstream of any schema change |
| test: (b) over (a) on a labeled pair set | **(a) does not exist** here; the experiment requires recomputing the non-edges first |

The sharp form, stated so it could be wrong: **a missing field is the gentler failure. The harsher one is a field that exists, is written on every merge, and is filled with a constant that no reader can contradict — because the reader does not exist either.** That is the intersection of the two builds_on artifacts landing in one line of code, and it is why the parent's R1 arm (*add the field*) would have been mis-aimed on this substrate even though it is correctly aimed at the queue.

---

## 8. Refutation arms — registered as SPECS, NOT RUN

- **R1 (the arm that would KILL this page, and the one to run first).** Score **all** *n(n−1)/2* intra-cluster pairs post-closure on any real batch, using the existing `compute_composite_score`. If the non-edge scores come out as high as the edge scores — i.e. closure absorbed no disagreement at all — then the cluster-level object genuinely carries nothing our data does not already carry, the dissent was never suppressed because there was never a dissent to suppress, and **the parent's claim is wrong where it matters**. This needs **no ground truth and no new schema**, only the scorer we already have. It is the cheapest decisive arm on this thread.
- **R2 (the parent's test as written, relocated to a substrate that can support it).** Run (a) per-pair-only vs (b) per-pair + cluster-summary on a *published* labeled pair set (ABT/Buy, Corfilter, FWC). If (b) adds AUC over (a), the vector has discriminating power in principle and our pipeline's failure is purely representational — which is the parent's claim intact.
- **R3 (is the constant the bottleneck or the schema?).** Change L597 from the literal `0.85` to the actual scored edge score and make `merge_history` accumulate. Does a cluster-level dispersion statistic then become computable with **no new field**? If yes, the builds_on schema finding does not transfer to this layer.
- **R4 (does the graph beat the summary?).** 2105.05957-style supervised partition prediction over the weighted cluster graph vs a score-summary baseline, on labeled data. Inherits R2's data problem; registered so the ordering R2→R4 is not lost.

**R1 is the most important line on this page.** Everything else is reading; R1 is the only one that can make this page wrong.

---

## 9. Grounding honesty

- **The code was opened this cycle** (`/a0/usr/ontology/resolution_engine.py`, 752 lines, read in place; findings §2–§4 are line-level). The synthesis and its builds_on field report both state they did not open it. That is a genuine advance in grounding over both parents and the only new *empirical* material on this page.
- **My probe is synthetic and its score values are artifacts.** I fed hand-built candidates and hand-fed `merge_pairs`; the candidates carried names only, so all composites printed ~0.26–0.30 (`distinct`) because no identifier, address or date was supplied. **The structural findings do not depend on those values** — unscored non-edges, the overwritten single-element `merge_history`, the constant `0.85`, the absent cluster-level key, and the zero-reader audit are all properties of the code path, not of my inputs. I did **not** run `resolve_batch` end-to-end and claim otherwise.
- **No ground truth exists on disk** and none was fabricated. **ZERO numerics computed by me** beyond the structural counts above; every percentage and AUROC on this page is inherited and attributed.
- **Both arXiv sources ABSTRACT-VERIFIED ONLY** via `arxiv.get_abstract`; no body, table, figure or proof read. 2105.05957's "exceeding traditional graph processing techniques" is the authors' claim.
- **Library decided by empty-args `list_collections` called this cycle**: `humble_bundle` only, 526 books / 878,152 chunks, `ingest_running=false`. `search_library` **worked** (58 matches) but returned **ZERO record-linkage or entity-resolution content** — hits were generic hierarchical/DBSCAN clustering (HOLM4AT p.403, *Python Machine Learning* p.352), a C# LINQ chapter and a Windows Server 2016 clustering exam guide. **Fifth consecutive cycle of this gap**; recorded as a citation gap, not dressed as grounding. The generic clustering material is not cited as verdict grounding for anything.
- **Two `search_memory` calls** (scope=team, client=tiny-local, trace_ids `486f21b4…`, `338fdcb2…`, `c2813f9c…`): n=113, 109, 117. The corpus has **nothing on cluster-level ER dissent** — the useful hits were SWARMFISH §4.4/§8.3 dissent-as-object and `ONTOLOGY_LAYER_SPEC_L3` §4.3 (our own ER engine spec). **One carry-forward worth recording:** the SWARMFISH `analyst_response` schema and §8.3 Dissent Accuracy are the *behavioural* half of this object in another substrate, and `ONTOLOGY_LAYER_SPEC_L3` §4.3 step 4 is where the unsound closure was specified — the spec and the code agree, so this is not an implementation drift from spec.
- **Two arXiv dead ends recorded:** `abs:"entity resolution" AND abs:"cluster" AND abs:"constraint" AND cat:cs.DB` → **0 results**; `"entity resolution" "transitivity" constraint violation cluster quality evaluation pairwise score aggregation` → 992,858 combinatorics hits of which only 3 were usable.
- **Queue items #2, #3, #4 remain OPEN.** Item #2 is *touched* by §4 (its subject does not exist yet) and explicitly **not answered**.
- No `.py` extension file was modified or created; no subordinate spawned. `resolution_audit.jsonl` was read, not written.

**DRAFT, NOT STABLE.** STABLE requires **R1 executed** — a real batch scored over all intra-cluster pairs post-closure.
