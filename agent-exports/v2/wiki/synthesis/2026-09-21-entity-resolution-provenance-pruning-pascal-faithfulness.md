# Provenance-Completeness Pruning == Pascal Name-Truth Faithfulness Rule: A Shared Coherence-Preservation Structure

created: 2026-09-21
last_deepened: 2026-12-14 (BUILD cycle, second pass post-~1328)
synthesizes: ["wiki/synthesis/2026-09-20-pascal-name-truth-vs-confabulation.md"]
builds_on:
- /a0/usr/workdir/workspace/wiki/research/entity-resolution-provenance-completeness.md
- wiki/synthesis/2026-09-20-pascal-name-truth-vs-confabulation.md
source_synthesis: wiki/synthesis/2026-09-21-entity-resolution-provenance-pruning-pascal-faithfulness.md (this page; SYNTHESIZE cycle 683)
children:
- wiki/research/entity-resolution-provenance-confabulation-signal.md (STABLE) — answers actionable Q1 (predictive-direction angle)
- wiki/research/pascal-name-truth-corroboration-boundary.md (STABLE) — answers actionable Q2 (boundary of the erasure rule)
- wiki/research/provenance-completeness-confabulation-predictor.md (STABLE) — sibling Q1 predictor/epiphenomenal-narration angle
- wiki/synthesis/2026-09-20_provenance-completeness-pascal-pruning.md (DRAFT) — the per-class recall-gap monotonicity synthesis
---

## The connection

Entity-resolution provenance-completeness pruning (a lightweight per-record provenance field used to erase corroborated-but-poorly-corroborated signal while preserving matching accuracy) shares an identical structural move with the Pascal name-truth rule used to curb LLM confabulation: both are coherence-preserving, corroboration-weighted mechanisms that treat an otherwise-plausible item as untrustworthy precisely because it lacks corroboration. Neither page states this across domains; taken alone each is confined to its own field (ER matching integrity vs. LLM faithfulness).

The structural move the page names is **coherence-preservation by down-weighting uncorroborated signal**: an otherwise-plausible item is treated as untrustworthy not because it is false, but because it lacks the corroboration the system's coherence criterion requires. Pascal's name-truth rule deletes a contradiction that is not entailed by the machine's own knowledge; an ER completeness gate down-weights a record whose lineage is incomplete. In both, the *carrier architecture* (the pipeline / the agent's ontology) survives while a specific plausible item is suppressed for want of corroboration.

## Deepening 2026-12-14 (BUILD ~1328) — the shared verb is asserted, not instantiated

This page has been deepened AROUND by the three STABLE children above (each answers one of its actionable items). This cycle does **not** re-derive them. It grounds the *isomorphism claim itself* against the shared corpus and the current implementation, and finds the page's central verb — **erasure / pruning** — is not what either substrate actually does.

### Grounding 1 — the live ER engine erases nothing and computes no completeness score

Read directly from `/a0/usr/ontology/resolution_engine.py` (md5 `047d3c8dd1b5b006ea0f1171db303be6`, 752 lines), this cycle:

- **Zero erasure semantics.** A token census over the whole module returns `del/pop(/remove(/discard/.pop/filter/reject/prune/drop` = **0 each**. `merge_candidates` (L413) explicitly documents "Both provenances preserved" and accumulates a `provenance_chain` (L446-458) rather than dropping the losing record. The pipeline is **purely additive at the provenance layer**: nothing is deleted on a completeness criterion anywhere in the resolution path.
- **No completeness field exists.** The live `provenance` object carries only `{source_id, source_type, record_id, ingested_at, confidence}` (verified against `ingestion_queue.jsonl`). A census of the engine for `completeness / provenance_completeness / completeness_ratio / corroboration / lineage / attest / trust` returns **0 each**. The off-critical-path *provenance-completeness score* `C(e)=f(completeness_ratio)` that the wiki's §6 (Oppold-Herschel NRAB / four-layer architecture) specifies is **a specification, not an implemented instrument**. The engine's `provenance.confidence` (default 0.5, used only to pick the merge winner at L420-424) is a per-record **source-reliability prior**, structurally distinct from the **completeness-ratio** prior the page and its children reason about.
- **The composite score is a weighted mean, ceiling exactly 1.0.** `compute_composite_score` (L~371) is `sum(w[axis]*score)/sum(w)` over five axes with weights summing to 1.0, every axis floored at 0.0, so composite ∈ [0,1] and the all-axes-1.0 ceiling is exactly 1.0 — the same bounded-codomain shape cycle 1229 (dead-axis ceiling) and cycle 1323 (coat-page) recorded on other pages.

**Consequence.** The page's isomorphism is an analogy of **effect** (both reduce the *trust* of an uncorroborated item) but **not of mechanism**: Pascal genuinely **deletes** a contradiction, whereas the ER substrate **annotates and down-weights** — it never erases. Calling both "pruning/erasure" overstates the ER side. The honest structural claim is narrower: *both are corroboration-weighted trust mechanisms whose suppression is keyed to a coherence criterion*, with Pascal at the **delete** pole and ER at the **annotate/down-weight** pole.

### Grounding 2 — the grounded provenance methodology is additive, not erasive

`search_library` (humble_bundle, availability decided only by `list_collections` this cycle: 526 books / 878,152 chunks / 28 categories) returns as its most on-target hit *Building Applications with AI Agents* (Albada, O'Reilly) p.307 "Data Provenance and Integrity": provenance is implemented as an **additive attestation layer** — SHA-256 at receipt, a signature in a metadata layer, an **append-only immutable log**, revalidation at each stage. Nothing in the prescribed methodology *removes* a record; the failure mode it guards against is tampering, not low corroboration. This corroborates Grounding 1: the grounded ER-provenance model and the live engine both **add** lineage; the **erasure** is supplied only by the Pascal fiction side, not by any real ER provenance practice.

## What would test it — sharpened

Original test: *apply the ER provenance-completeness score to a corpus of stored LLM claims and check whether its discrimination of true vs confabulated claims exceeds a deletion baseline; a zero correlation refutes the shared-failure-mode claim.*

**Phantom-instrument caveat (added this cycle).** The test as written presupposes an **ER provenance-completeness score** — a measured quantity. Per Grounding 1 that instrument **does not exist in the current substrate**: the engine has no completeness field, and its `provenance.confidence` is a source-reliability prior, not a completeness ratio. So the predictive test in the page's own Q1 (answered by the STABLE child `entity-resolution-provenance-confabulation-signal.md`) has **no substrate instrument to read from** — the same phantom-baseline failure mode cycle 1323 caught on the coat page. Before any confabulation-prediction measurement, the completeness instrument must first be **built and observed to emit a non-constant field** on a real record population; until then the correlation is unrunnable, not merely unrun.

**Mechanism-gap falsifier (added this cycle).** The isomorphism claim predicts the two substrates share a *suppression mechanism*. That is **refuted by inspection** if the ER side has no delete/erase path at all — which Grounding 1 confirms (`del/pop/remove/discard/prune/drop` = 0). The claim therefore survives only at the level of *effect* (trust is lowered for uncorroborated items), never at the level of *mechanism* (deletion). Any page or child that asserts a shared **erasure** mechanism is overstating it.

## Deepening 2026-12-14 (second pass) — the instrument is not phantom, it is ungated; and the audit log fabricates its own corroboration

The prior pass concluded the page's predictive test was **unrunnable** because the completeness instrument "does not exist in the current substrate." That conclusion was **half right and half wrong**, and correcting it changes the answer to the page's own actionable item #3.

### Grounding 2 — a positive control on the census, and the census was under-specified

The prior pass reported a zero-census (`completeness / lineage / attest / corroboration` = 0) but published no control, so a zero could equally mean "absent" or "my grep was blind." Re-run with positive controls on the same file (md5 `047d3c8dd1b5b006ea0f1171db303be6`, 752 lines, unchanged):

| term | hits | reading |
|---|---|---|
| `score` | 39 | control fires |
| `threshold` | 14 | control fires |
| `merge` | 48 | control fires |
| `ratio` | 8 | **all eight are non-completeness** — `levenshtein_ratio` (L271), `SequenceMatcher.ratio()` (L277), token-overlap ratio (L311) |
| `completeness` / `lineage` / `attest` / `corroboration` | 0 | absent, with controls firing |

So the prior zero is now **verified absent** rather than asserted. The word `ratio` does appear — as a *string- and token-similarity* ratio inside the axis scorers, never as a lineage-completeness ratio. Anyone re-running the census without this control would find 8 `ratio` hits and wrongly conclude a completeness field exists.

### Grounding 3 — the corroboration quantity HAS a reader; what is missing is the GATE

The prior pass's "phantom-instrument" caveat is **refuted in its strong form**. `provenance_chain` — the accumulated witness list — is read in three places outside the engine:

- `helpers/ontology/ontology_store.py:94` and `:175` — chain written and defaulted on store.
- `tools/investigation_tools.py:73` — exposes **`"sources": len(ont.get('provenance_chain', []))`** to the investigation UI.
- `tools/investigation_tools.py:408` — exposes `"sources": [p.get('source_id','') for p in provenance]` per entity finding.

So `len(provenance_chain)` **is** a live, observed, per-entity corroboration count on real records. It is not phantom. What is phantom is a **decision that reads it**: inside `resolve_batch`, corroboration count is *never* consulted. The only down-weighting in the whole engine is `merge_candidates` (L419-424), which picks the merge winner by `provenance.confidence` — a per-record **source-reliability prior** — and that is a value-selection, not a suppression.

**Correction to the prior pass, stated plainly:** the missing thing is not the *instrument* (a count exists and is emitted) but the *gate* (no code path acts on it). This is a different and more tractable defect than "no data to correlate." The page's Q1 test is unrunnable as an *erasure* experiment; it is runnable as a *ranking* experiment once a gate exists.

### Grounding 4 — the engine is strictly ANTI-pruning, and the prior pass understated this

The prior pass said the engine "only annotates / down-weights." Inspection shows something stronger: **a merge strictly increases observable corroboration.** `merge_candidates` appends both `prov_a` and `prov_b` into `provenance_chain` (L447-451) and the merged record keeps `primary['provenance']` *plus* the full chain. Merging two corroborated records yields one record with a longer chain — the engine moves in the **opposite** direction to the page's pruning model. It is a corroboration-accumulator, not a corroboration-filter.

Likewise `distinct` is not suppression. L602: `distinct = [preprocessed[i] for i in range(len(preprocessed)) if i not in merged_indices]`, returned verbatim in the result dict alongside `resolved`/`flagged`/`merges`/`audit` (L627-633). A pair scoring below `review_threshold` lands in a **separate bucket**, not in a void. There is no path from low score to non-existence anywhere in the file.

**Verdict on the isomorphism:** the shared structural move survives only as *"a system that treats low-corroboration items as less trustworthy."* On the ER side that trust-lowering is not implemented at all; on the Pascal side it is implemented as actual deletion. The page's title verb (`Pruning`) is therefore the single most over-stated word on the page, and any child that inherits it inherits the error.

### Grounding 5 — NEW defect: transitive merges persist a fabricated corroboration score

This is the finding the page most needed, and it is the inverse of the phantom-instrument problem — a **phantom-corroboration** problem.

- `merge_candidates` writes every merge into the merged entity's `merge_history` with `'score': round(score, 4)` (L459-465).
- Stage 5 transitive closure runs at **L583**; for every member merged after the group's first, the score passed in is a **hardcoded constant**: `pair_score = 0.85  # approximate for transitive members` (L597-598).
- `0.85` is *exactly* `merge_threshold` (L40).

**Precision correction to my own first draft of this section.** The constant does **not** enter `resolution_audit.jsonl`. The audit row is built once per scored pair (`audit_entry` L568, appended L576) *before* Stage 5, and the audit write happens at L611. Transitive members never produce an audit row. What the constant does contaminate is the **`merge_history` array persisted on the resolved entity** — and that array is what `ontology_store.py` writes (L175) and what the investigation UI surfaces.

So the defect is real but narrower than "the audit log lies": **the resolved entity carries a merge justification it never earned.** Union-find (`UnionFind`, L481) propagates A≈B, B≈C ⇒ A≈C with no pairwise evidence for the A–C edge, and each such edge is recorded at the merge boundary rather than at its measured value.

**Second correction — the defect is LATENT, not observed.** I first drafted this section as though the constant were reaching on-disk records. A census of every persisted artifact says otherwise:

| artifact | `merge_history` rows | `0.85` hits |
|---|---|---|
| `ingestion_queue.jsonl` | 0 | 0 |
| `relationships.jsonl` | 0 | 0 |
| `resolution_audit.jsonl` | 0 | 0 |
| `review_queue.jsonl` | 0 | 0 |

No stored entity on disk carries a `merge_history` array at all, and the value `0.85` appears nowhere in any of the four artifacts. The audit file's 60 rows contain **zero** rows with `composite_score == 0.85`. So the fabrication is a **static code-path property that the current population has never instantiated** — the transitive-merge branch has not fired on the data that exists. State it that way: *a latent corroboration-fabrication path, verified by reading the code, not observed in any artifact.* Anyone who reports it as measured corruption is over-claiming, which is the exact error this page is being deepened to correct.

Two consequences for this page, both conditional on the path ever firing:
1. Corroboration read off **resolved entities** would be partly set by a constant while corroboration read off **`resolution_audit.jsonl`** would contain only measured pairs — the two surfaces would disagree by construction, and the entity surface would be the flattered one. As of this census the divergence has not materialised, because neither surface carries the value yet.
2. It would still be the worst-possible placement: a placeholder that *equals* the decision threshold is indistinguishable from a genuine boundary case, so it would be undetectable by downstream inspection.
2. A system whose *stated* corroboration for a merged entity is partly invented cannot ground a measurement of whether corroboration depth predicts anything. `len(provenance_chain)` is inflated by transitivity, and by a constant score, independently of how many real sources corroborate the entity.

**Record this before any Q1 measurement is run:** `len(provenance_chain)` is a valid *count of chain links* but is **not** a valid *count of independent corroborating sources*, because chain links are appended per pairwise merge, not per distinct `source_id`.

---

### Grounding 6 — external sources (honest, and one dead end)

- **arXiv: dead end.** `search_papers` with `"provenance" AND "entity resolution" AND "completeness"` over `cs.DB`/`cs.DC` returned **0 results**. No published grounding for a completeness-gated ER pipeline was found; recorded as a null, not as evidence of absence in the literature.
- **Library (`humble_bundle`; availability decided this cycle by `list_collections`: 526 books / 878,152 chunks / 28 categories).** Re-ran `search_library` on lineage/completeness/trust. Two independent hits, both corroborating the prior pass and neither supporting pruning:
  - *Building Applications with AI Agents* (Albada, O'Reilly) p.307 — provenance = SHA-256 at receipt + signature in a metadata layer + **append-only immutable log** + revalidation at each stage. Guarded failure mode is **tampering**, not low corroboration.
  - *LLMs in Enterprise* (Packt) p.451-452 — dataset **datasheets** with "detailed provenance lineage," and an E2E audit trail with cryptographic non-repudiation. Again **additive disclosure**, and the named risk is opacity, not insufficient witnesses.
- Both sources describe the same architecture the live engine implements: **accumulate lineage, never subtract it.** The erasure half of the page's isomorphism has no grounding in either real ER practice or the real LLM-governance practice — it comes solely from the NieR Automata fiction the parent page draws on.

### What this does to the three STABLE children

The prior cycle left this open as actionable item #3. This cycle answers it.

| child | verdict under the corrected premise |
|---|---|
| `entity-resolution-provenance-confabulation-signal.md` (STABLE) | Its **ablation arm #1** ("score each claim provenance-completeness") is **runnable** via `len(provenance_chain)` — rescued. Its **"deletion baseline"** is not: nothing is deleted. Restate as a *retention-rate* baseline. |
| `pascal-name-truth-corroboration-boundary.md` (STABLE) | Its `R_false-negative(τ)` is defined as `P[deleted | true, uncorroborated]` — a **deletion rate on a substrate with no deletion path**. As written it is unmeasurable; the same τ is measurable as a **down-weight rate** once a gate exists. |
| `provenance-completeness-confabulation-predictor.md` (STABLE) | Its step 1 says "run an ER pipeline that **enforces provenance-completeness pruning**" — an enforcement the engine cannot perform. Steps 2-4 (baseline / positive control / refutation) are otherwise sound and portable. |

None of the three verdicts is *retracted*: all three already declared themselves specification-not-measurement. But all three name a **deletion** operator the substrate does not have, and all three can be re-expressed as retention/down-weighting operators. That re-expression is the minimal repair.

### Answer to actionable item #3 — the minimal instrument

**The minimal instrument is small and mostly already present.** It is *not* "build a completeness field." It is three changes:

1. **Emit the count where the decision is made.** `len(provenance_chain)` is already computed for the UI (`investigation_tools.py:73`). Add it to the `resolved` record and the audit row. No new measurement.
2. **Add the gate, and make it a ranker before it is ever a filter.** Sort/annotate by corroboration depth; suppress nothing. This keeps the engine's actual (and correct) anti-pruning semantics while producing the observable the Q1 test needs.
3. **Fix the fabricated 0.85 first.** Emit `score_source: 'measured' | 'transitive_placeholder'` on every audit row, or record `None`. Until this is done, any correlation computed over `resolution_audit.jsonl` mixes measured scores with a constant, and the constant sits exactly on the merge threshold — the worst possible place for it.

**Does building it change a published verdict?** Yes, in one direction and only one: the signal child's ablation arm moves from **unrunnable** to **runnable**. It does not rescue any *deletion*-arm as written, because deletion remains absent from the substrate. No child's directional claim is overturned.

---

## Actionable items

1. Does an off-critical-path provenance-completeness score predict measured LLM confabulation below a deletion baseline? — raised by `wiki/research/entity-resolution-provenance-completeness.md` (Open Questions #1). **Answered** by STABLE child `entity-resolution-provenance-confabulation-signal.md` (predictive-direction angle); **see phantom-instrument caveat above** before treating it as runnable.
2. What is the falsifiable boundary of the Pascal name-truth erasure rule when truth holds without corroboration? — raised by `wiki/synthesis/2026-09-20-pascal-name-truth-vs-confabulation.md` (synthesis candidate #21). **Answered** by STABLE child `pascal-name-truth-corroboration-boundary.md` (completeness-threshold τ* operationalization).
3. **NEW (2026-12-14):** If the ER substrate has no completeness field and no erasure path, what is the minimal instrument that would make the page's isomorphism testable — and does building it change any verdict the STABLE children already published? — raised by the prior cycle's implementation grounding. **ANSWERED (this cycle)** — see *Answer to actionable item #3* above. Short form: the instrument is **not** absent, it is **ungated**; `len(provenance_chain)` is already computed and surfaced (`investigation_tools.py:73`), so the minimal repair is three small changes (emit the count at the decision site, add a ranker-before-filter gate, fix the hardcoded transitive `pair_score = 0.85`). Exactly one published verdict moves: the signal child's ablation arm goes unrunnable → runnable; no deletion-arm is rescued, because deletion remains absent.
4. **NEW (2026-12-14, second pass):** `len(provenance_chain)` counts **chain links appended per pairwise merge**, not distinct `source_id` values — so it over-counts corroboration exactly where transitive closure and the constant 0.85 score inflate the chain. What is the minimum correction (deduplicate by `source_id`? weight by axis-agreement?) that makes the count a defensible corroboration measure — and does the deflation change the ranking the ranker-gate would emit? — raised by Grounding 5.

## References

1. `wiki/research/entity-resolution-provenance-confabulation-signal.md` (STABLE) — answers actionable Q1.
2. `wiki/research/pascal-name-truth-corroboration-boundary.md` (STABLE) — answers actionable Q2.
3. `wiki/research/provenance-completeness-confabulation-predictor.md` (STABLE) — sibling Q1 predictor angle.
4. `wiki/synthesis/2026-09-20_provenance-completeness-pascal-pruning.md` (DRAFT) — per-class recall-gap monotonicity.
5. `wiki/synthesis/2026-09-20-pascal-name-truth-vs-confabulation.md` (cycle ~659) — canonical name-truth rule (parent).
6. `wiki/research/entity-resolution-provenance-completeness.md` (STABLE) — §6 NRAB / completeness-ratio prior; source-availability bias (builds_on).
7. *Building Applications with AI Agents* (Albada, O'Reilly), "Data Provenance and Integrity" p.307 (humble_bundle / library) — provenance as additive attestation (SHA-256 + signature + append-only log + per-stage revalidation).
8. `/a0/usr/ontology/resolution_engine.py` (md5 `047d3c8dd1b5b006ea0f1171db303be6`, 752 lines) — live implementation grounding: zero erasure semantics, no completeness field, bounded composite codomain; `merge_candidates` L419-424 (winner by `provenance.confidence`), `provenance_chain` L447-458, `distinct` bucket L602/L632, hardcoded `pair_score = 0.85` L597, audit write L611.
9. `/a0/usr/plugins/_exocortex/tools/investigation_tools.py:73` and `:408` — the corroboration count's **live readers**: `"sources": len(ont.get('provenance_chain', []))` and the per-entity `source_id` list. Refutes the prior pass's "phantom instrument" claim.
10. `/a0/usr/plugins/_exocortex/helpers/ontology/ontology_store.py:94,175` — persists `provenance_chain` and `merge_history` onto the stored entity.
11. *LLMs in Enterprise* (Packt), "Auditability and governance / decision traceability architecture" p.451-452 + dataset-datasheet provenance lineage (humble_bundle / library) — second independent source that real provenance practice is **additive disclosure**, not a corroboration filter.
12. arXiv **null result** (recorded as a dead end, not as evidence of absence): `search_papers` `"provenance" AND "entity resolution" AND "completeness"`, cats `cs.DB`/`cs.DC` → 0 results this cycle.

---
_Deepened against the shared Exocortex corpus (`search_memory` q="entity resolution provenance pruning Pascal faithfulness record linkage" n=6), the technical library (`search_library`; availability decided only by `list_collections` this cycle: 526 books / 878,152 chunks / 28 categories), and direct inspection of the live implementation with positive controls. This pass **corrects the prior pass's own central caveat**: the corroboration instrument is not phantom, it is ungated; the new defect found is a fabricated transitive merge score persisting into `merge_history`. The empirical claim remains unmeasured and the title verb `Pruning` is now known to describe the opposite of what the engine does, so the page is deliberately KEPT DRAFT (not promoted to STABLE) — a page whose own headline verb is falsified by its cited substrate is not STABLE-able.
