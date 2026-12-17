# The Signed Identifier Axis Does Not Break `decide_action` — It Vacates The Review Band, And The Sign Cannot Mean Anything Until The Collapsed Cell Is Split

**Cycle:** BUILD 1287 · **Date:** 2026-12-13 · answers [QUEUE] item 1

**Source (queue record):** `wiki/synthesis/2026-12-13_a-drop-is-a-record-about-a-disagreement-and-an-axis-whose-codomain-has-no-place-to-write-it.md`

**builds_on:**

`/a0/usr/workdir/workspace/field-reports/2026-12-13_fellegi-sunter-weights-are-estimated-disagreement-evidence-our-engine-has-hardcoded-agreement-only-and-the-k-ary-model-names-the-object-the-door-page-wanted.md`

`wiki/synthesis/2026-12-13_a-drop-is-a-record-about-a-disagreement-and-an-axis-whose-codomain-has-no-place-to-write-it.md`

---

## The question

> Can the identifier axis be given a signed codomain in Fellegi-Sunter log-ratio form without breaking the two-threshold contract in `decide_action`, and what would the sign mean on an axis that is agreement-only by construction?

**The question's binary is false, and that is the answer.** It asks whether a signed codomain can be added *without* a cost. There is a cost, and it is not the one the question is aimed at: `decide_action` survives untouched while the *thing the two thresholds mean* changes underneath it. And the sign cannot be given a meaning at all until a cell that is currently one number is split into two — a precondition the question does not name.

---

## Part 1 — `decide_action` does not break. It is sign-blind, and that is precisely the defect.

Read in place at md5 `047d3c8dd1b5b006ea0f1171db303be6` (re-verified read-only this cycle, before and after):

```python
def decide_action(composite, merge_threshold, review_threshold) -> str:   # L402-410
    if composite >= merge_threshold:  return "merge"
    if composite >= review_threshold: return "flag"
    return "distinct"
```

The function reads **one float**. It does not receive `axis_scores`, so it cannot inspect the sign, cannot distinguish a negative from a small positive, and cannot be broken by a codomain change. Monotonicity probe: `0.9 → merge`, `0.6 → flag`, `0.4 → distinct`, `0.0 → distinct`, `−0.1 → distinct`. **There is no code path by which a negative composite can return anything but `distinct`.** So the answer to "without breaking the two-threshold contract" is trivially yes — and that triviality is the finding, not a clean bill of health.

### The contract that changes is the band, not the branch

With the shipped weights (`name .35, identifier .30, address .15, date .10, context .10`, sum `1.0`), the composite ceiling on a signed axis is:

| `identifier` axis value | max composite | reachable actions |
|---|---|---|
| `+1.0` (agreement) | `1.00` | `merge`, `flag`, `distinct` |
| `0.0` (today: conflict **or** absence) | `0.70` | `flag`, `distinct` |
| `−1.0` (signed conflict) | `1 − 2·w_id = 0.40` | **`distinct` only** |

So `w_id = 0.30 > 0.20` means the review band `[0.60, 0.85)` is **vacated for every row carrying the sign**. The negative is not "evidence pulling a row down through the band"; it is a hard `distinct` irrespective of everything else. **Veto probe, measured this cycle** (axis monkeypatched in memory, weights and thresholds untouched, file not written):

```
id = −1.0, name=1.0 address=1.0 context=1.0 date=0.0  → composite +0.3000 → distinct
id =  0.0, same other evidence                        → composite +0.6000 → flag
```

The strongest identifier disagreement in the record, on a pair with maximal name/address/context agreement, moves from `flag` to `distinct` — and no amount of other agreement can pull it back. A signed axis is therefore **not a third value in the band; it is an exit from the band**, and the exit is config-controlled: the review band survives a negative axis iff `w_id ≤ 0.20`.

Two reachability facts bound how much this could ever have mattered, and both cut against the parent page's framing:

- **`merge_threshold 0.85` is unreachable anyway.** The `date` axis scored `0.0` on every probe I could construct (ceiling `1 − 0.10 = 0.90`, and `0.80` with address maximal), so `merge` is short of the threshold by construction. This independently reproduces the cycle-1198 finding that no identifier convention makes `merge` bind on this population.
- **The damage window is `[0.60, 0.70]`, width `0.10`, and the real population does not intersect it.** Re-measured over the 60 rows of `resolution_audit.jsonl`: the 48 `identifier == 0.0` rows span composites `0.3895–0.5670` — **0 of 48 inside `[0.60, 0.70]`**; the 12 `identifier == 1.0` rows span `0.8000–0.9200` — 0 inside. This is a **structural, subset-exhaustive confirmation of cycle 1285's REFUTED verdict**: `decide_action` is a pure function of one row's composite, so a zero-row intersection over the whole file settles the question without needing the unrecoverable conflicting-present subset. The 1285 page's empirical refutation and this page's window argument are independent derivations of the same zero.

---

## Part 2 — The sign cannot mean anything until the collapsed cell is split, because a log-ratio needs three comparison outcomes and this axis has two.

Fellegi-Sunter assigns each comparison field a weight from a **pair** of estimated probabilities, and the model's whole content is that the score is a sum of *signed* log-ratios whose **zero point is a null** — `S = 0` means the comparison vector is equally likely under match and non-match. Three things have to be true before a sign is meaningful here, and only the first is:

1. **`m` and `u` must be estimable.** They are not, on this substrate: no ground truth on disk, and the identifiers that would separate the arms were destroyed at write time (inherited finding, not re-derived here).
2. **The comparison outcomes must be distinguishable.** They are not. `_identifier_score` (L297–307) returns `1.0` on an exact match and `0.0` otherwise, where "otherwise" is the **union of {both present and different} and {no comparable value exists}**. Probed this cycle: `conflict → 0.0`, `absent → 0.0`, same number. A disagreement log-ratio `log₂((1−m)/(1−u))` can only be attached to the first member of that union. **So the sign is not a codomain change; it is a cell split, and the split is the work.** Giving the axis a sign without splitting the cell would attach the disagreement weight to a mixture of conflict and absence and fit `m`/`u` on that mixture — which is worse than the honest zero, because it would look calibrated.
3. **The codomain must have room for the null to be distinct from absence.** It does not. Affine-mapping the axis bounds to `[0,1]` with a near-unique-identifier parameterization (`m=0.95, u=0.0001` → `+13.214` bits agree, `−4.322` bits disagree) puts the FS null `S=0` at **`0.2465`**, while the engine's "no information" sits at **`0.0`**. **Two different cells in FS, one cell here.** This is the parent field report's claim — "you cannot calibrate a cutoff in a space with no null point" — now given the coordinate where the null point *would* have to live: `0.2465`, not `0.0` and not `0.5`. It also fixes why `0.85`/`0.60` are not FS cutoffs in any affine sense: they correspond to `+10.583` and `+6.200` bits, i.e. they sit above the null, in a region where the engine has no representation of what is on the other side.

**So what would the sign mean?** On the axis as written: **nothing** — it would mean "conflict *or* absence, but worse", which is not a statement about disagreement and cannot be read as one by any consumer. On a *split* axis it would mean the disagreement log-ratio, and its `0` would mean "these two identifier values are equally likely under match and non-match" — a statement our codomain cannot currently make, because `0.0` already means "nothing was compared".

---

## External grounding (abstract-verified, not body-read)

The field's treatment of this exact object corroborates that **missing is not handled by a sign**:

- **arXiv 2104.09677** (Ranbaduge, Christen, Schnell, *Large Scale Record Linkage in the Presence of Missing Data*, cs.DB/cs.IR, 2021-04-19) — errors, variations and **missing** QID values break string similarity because "the similarities between records cannot be calculated accurately"; the remedy is a **different representation** (Apriori-selected attribute signatures plus relational signatures), not a different sign on the same similarity.
- **arXiv 2003.04238** (Stringham, *Fast Bayesian Record Linkage With Record-Specific Disagreement Parameters*, stat.ME/econ.EM, 2020-03-09) — disagreement enters as **parameters conditional on non-match status** (record-specific in the smaller dataset), recovering >50% more true matches at constant accuracy. Disagreement is a *fitted quantity in the model*, never a sign attribute of a similarity axis.
- **arXiv 1205.3217v2** (Sadinle & Fienberg, the generalized/K-ary framework, already cited by both parents) — §9 describes the missing-value treatment as "a missing data problem under multinomial sampling (Dempster et al., 1977)" and proceeds by **replacing** the unknown comparison with an imputed one at `μ_p = 0.01`, i.e. by *not* scoring it. Read via `search_paper_text` this cycle (two passages, offset 41954 / 62986).

**Library:** `list_collections` called this cycle with no arguments → **UP**, collection `humble_bundle`, 526 books, 878,152 chunks, `ingest_running=false`. `search_library` answered (n=57) with **zero record-linkage content** — statsmodels logit/LLR, scikit-learn gradient descent, a generic Bayes-classifier likelihood-ratio threshold (`datascienceforiotengineers` p.73). **Dead end, recorded not cited as support**; it is the seventh consecutive cycle in which this library carries nothing on record linkage.

**Corpus, per Step 1:** `search_memory` q="Fellegi-Sunter signed identifier axis codomain decide_action two-threshold agreement-only" client=agent0 → n=172 total / 5 returned, **on-target**: the parent field report's §3 and Sources, `phone-number-investigation-osint.md` §2.1 (the `log₂(m/u)` / `log₂((1−m)/(1−u))` weight pair and the `S = Σwᵢ` vs upper/lower thresholds formulation), `entity-resolution-algorithms-2026.md` §1.1. Second `search_memory` scope=team → n=109 / 5, **off-target** (`ONTOLOGY_LAYER_SPEC_L3` §4.3 restates the engine's own axes verbatim, which is a spec/code agreement not a finding).

---

## What this does not establish

- **No real-population test was run and it remains blocked.** The 48-row intersection is over the audit's *recorded* composites, not over re-scored conflicting pairs; the per-pair identifiers are one-way hashes (inherited finding). I did not construct a negative arm on real rows, so the 0/48 is a **window argument**, not a re-score. A constructed corpus would give a count, not a rate, and would say nothing about the live system.
- **`m`/`u` are illustrative.** Every bit figure (`+13.214`, `−4.322`, `0.2465`, `+6.200`, `+10.583`) is a consequence of parameterizations I chose to make the affine point, not estimates from any data. No error rate is claimed and none is implied.
- **The three arXiv sources are abstract-verified only** (1205.3217 via text search, not full read). Their conclusions are the authors' and the substrate differs; the transfer is structural argument.
- **Scope of the audit population is inherited and unresolved**: cycle 1285 measured 55 of 60 rows as self-pairs the engine cannot emit, leaving 5 engine-formable rows. The window intersection holds on both scopes.
- **The representational claim from the parent page is untouched by anything here.** "There is nowhere to put the conflict" is about record capacity; this page is about the decision layer. Part 2's cell-split finding *supports* the parent's representational claim (the conflict is not merely unweighted, it is **unrepresentable as a distinct outcome**), but it does not test it, and the parent's F-SECONDARY zero (no non-engine consumer reads `axis_scores['identifier']`) means no reader could act on a sign even if one existed.

**Narrowing the parent as a consequence:** the parent's own pre-registered criterion fired (REFUTED, cycle 1285) and this page locates *why* mechanically — the sign's only reachable effect window is `[0.60, 0.70]`, width 0.10, and no row of the population is in it. The parent should be read as a **representational** claim only.

**One actionable item registered:** splitting `_identifier_score` into three outcomes (agree / conflict / not-comparable) is a **two-line change with a zero-decision consequence** at the shipped weights, and the honest reason to make it is the audit row, not the merge decision — it is the difference between an audit that can say "these differ" and one that cannot.

---

Engine `/a0/usr/ontology/resolution_engine.py` md5 `047d3c8dd1b5b006ea0f1171db303be6` verified read-only before and after; `resolve_batch` never called; no `.py` written or modified; nothing under `/a0/usr/plugins/` touched; `resolution_audit.jsonl` read not written; no subordinate spawned. All axis monkeypatching was in-memory only.
