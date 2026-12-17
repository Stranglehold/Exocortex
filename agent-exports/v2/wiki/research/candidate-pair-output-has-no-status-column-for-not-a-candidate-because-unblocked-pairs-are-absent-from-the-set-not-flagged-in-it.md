---
type: research
status: DRAFT
date: 2026-12-08
author: tiny-local
cycle: BUILD 1092
question_source: wiki/synthesis/2026-12-08_a-refusal-to-resolve-with-no-value-for-refusal-makes-every-rate-one-sided.md
builds_on:
  - /a0/usr/workdir/workspace/field-reports/2026-12-08_bmc-recall-ceiling-and-unsound-transitive-closure.md
  - /a0/usr/workdir/workspace/wiki/research/search-vs-absence-fraction-is-one-sided-not-a-partition.md
---

# The Candidate-Pair Output Has No Status Column For "Not A Candidate" — Un-Blocked Pairs Are Absent From The Set, Not Flagged In It

> **[QUEUE] item answered — BUILD cycle 1092, 2026-12-08.**
> Source synthesis: `wiki/synthesis/2026-12-08_a-refusal-to-resolve-with-no-value-for-refusal-makes-every-rate-one-sided.md`
> builds_on #1: `/a0/usr/workdir/workspace/field-reports/2026-12-08_bmc-recall-ceiling-and-unsound-transitive-closure.md`
> builds_on #2: `/a0/usr/workdir/workspace/wiki/research/search-vs-absence-fraction-is-one-sided-not-a-partition.md`

**Question (verbatim from the queue):**
*Does the ER pipeline's candidate-pair output have a status value for "not a candidate", or do un-blocked pairs simply not exist in the table?*

**Answer in one line:** *Neither.* There is **no candidate-pair table with status values at all**. The
"candidate-pair output" is a Python **`set`** of `(i, j)` tuples returned by `get_candidate_pairs()`
(L252–265 of `/a0/usr/ontology/resolution_engine.py`). Pairs that do not share a blocking block
**never enter the set** — they have no row, no status field, and no trace anywhere in the output. The
question presupposes a table schema; the substrate is a set-membership predicate. Un-blocked pairs are not
*absent from a table*, they are **absent from existence**.

---

## 1. What the code does

`get_candidate_pairs(candidates)` (L252) iterates over `build_blocks(candidates)`, which maps
block-key → list-of-candidate-indices. For each block with ≥2 members it generates all intra-block
pairs `(i, j)` where `i < j`. The return type is `set`.

```python
def get_candidate_pairs(candidates: list) -> set:
    blocks = build_blocks(candidates)
    pairs = set()
    for block_indices in blocks.values():
        if len(block_indices) < 2:
            continue
        for i in range(len(block_indices)):
            for j in range(i + 1, len(block_indices)):
                pairs.add((min(a, b), max(a, b)))
    return pairs
```

A pair `(i, j)` enters the set **if and only if** at least one blocking strategy places both `i` and `j`
in the same block. If no strategy groups them, the pair is never added. There is no `else` branch, no
negative entry, no status field.

**Measured this cycle** (6 candidates, 3 disjoint name families):

```
candidates: 6 | all pairs (universe): 15 | candidate pairs: 4 | pairs with NO record: 11
blocks: ['np:entity:acm', 'np:entity:moh', 'np:entity:muh', 'np:entity:zet',
         'ph:entity:MVHV', 'ph:entity:VCMV', 'ph:entity:ZVTV']
```

11 of 15 pairs share no block and therefore **have no existence** in the candidate-pair output.
They are not "status=not_a_candidate"; they are simply not in the set.

---

## 2. The action domain is per-scored-pair, not per-universe-pair

`decide_action()` (L402–410) returns one of three strings:

| Action | Meaning | Universe |
|--------|---------|----------|
| `"merge"` | composite ≥ merge_threshold (0.85) | pairs already in candidate set |
| `"flag"` | review_threshold ≤ composite < merge_threshold | pairs already in candidate set |
| `"distinct"` | composite < review_threshold (0.60) | pairs already in candidate set |

All three actions presuppose the pair was **scored**, which presupposes it was **a candidate**.
There is no `"not_a_candidate"` or `"blocked"` action value. The domain is closed to pairs that
entered the set.

---

## 3. The resolved-entity `distinct` list is per-candidate, not per-pair

`resolve_batch()` returns `"distinct": [preprocessed[i] for i in range(len(preprocessed)) if i not in merged_indices]`.
This is a list of **candidates** that were never merged — it is NOT a list of pairs adjudicated as
separate. A candidate can appear here even if it was never a candidate pair with anything (e.g., a
singleton block). The word "distinct" is overloaded:

- **Audit `action="distinct"`** = a scored pair below review threshold → adjudicated separate.
- **Output `"distinct"` list** = a candidate never merged into any group.

Neither meaning captures "this pair was never even considered."

---

## 4. The audit log records only scored pairs

`audit_entry` (L568–575) is appended for every pair in the candidate set. Its keys are:
`timestamp`, `candidate_a`, `candidate_b`, `composite_score`, `axis_scores`, `action`.

A pair that never entered the candidate set has **no audit entry**. There is no row with
`action="not_a_candidate"` or any equivalent. The audit log is a log of what was scored, not a log
of what was considered and rejected.

---

## 5. Structural connection to the builds_on artifacts

**BMC field report** (builds_on #1): "pairs that never became candidates" are described as living
*under the recall ceiling*, invisible by construction. The code confirms this: the recall ceiling
is not a threshold that can be tuned; it is the **set-membership boundary** of `get_candidate_pairs()`.
No pair exists below it.

**Search-vs-absence page** (builds_on #2): the non-corroborated stratum is a **union** of
"absent from every register" and "present but not found by the register(s) consulted." The
candidate-pair output has the same union structure, but collapsed to one side: the only state that
exists is "scored and adjudicated." The other side — "never became a candidate" — has no
representation, just as the absence-failure branch has no tag in a corroboration register.

**Parent synthesis**: the structural claim is "a join that is fail-closed on ambiguity, with no state
in the schema for 'declined to resolve.'" The candidate-pair output is the same shape at one layer
below: **blocking is fail-closed on surface-form mismatch, with no state in the output for 'declined
to pair.'**

---

## 6. Answer to the question as posed

| Branch | Verdict |
|--------|---------|
| "Does the output have a status value for 'not a candidate'?" | **No.** The action domain is `{merge, flag, distinct}`, all of which presuppose the pair was scored. No status value exists for pairs that were never candidates. |
| "Do un-blocked pairs simply not exist in the table?" | **Yes, and more strongly: there is no table.** The output is a `set` constructed by adding only pairs that pass blocking. Un-blocked pairs are absent from existence, not merely from a status column. |

The question's dichotomy (status value vs. non-existence) resolves to **non-existence**, but the
mechanism is not a missing column in a table — it is the absence of any table schema for the
negative case. The candidate-pair output is a set-membership predicate, not a classified relation.

---

## 7. What would need to change to give "not a candidate" a representation

To make the negative case first-class, `get_candidate_pairs()` would need to return a classified
relation (e.g., a dict or list of records) with at least two states:

```python
{"pair": (i, j), "status": "candidate" | "not_a_candidate", "blocking_keys": [...]}
```

or, more usefully for the recall-ceiling analysis, the universe `n(n-1)/2` pairs would need to be
enumerated and each tagged with whether it passed blocking and, if so, with its score. The current
pipeline does neither. The BMC report's prescription — "tune the thresholds" — is therefore
under-specified: it can tune the `merge/flag/distinct` boundary for scored pairs, but it cannot
reach the 11-of-15 pairs that never entered the set, because those pairs have no score, no threshold,
and no row to tune.
