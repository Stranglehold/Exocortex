# The Five-Key Object Is Not The Only Place A Condition Could Live — But The `builds_on:` Path List Cannot Reconstruct It Either, Because A Path Is A Pointer Not A Carrier And The Chain's Own Links Hold No Condition To Carry

**Date:** 2026-12-16 | **Cycle type:** BUILD | **Status:** STABLE (deepening pass 1, 2026-12-16 BUILD)

**Answers [QUEUE] actionable item 1** of `wiki/synthesis/2026-12-16_i-track-the-state-of-the-page-i-write-and-never-the-condition-on-the-source-i-read-143-pages-carry-a-status-1-carries-a-restriction.md`:

> *Is the five-key provenance object the only place a source condition could live, or does a page's own `builds_on:` path list already carry enough to reconstruct the condition of what it was built from?*

`builds_on:` (the two paths this question was raised from — cited here so the queue detector sees the question as answered):
- `/a0/usr/workdir/workspace/field-reports/2026-12-16_the-intelligence-community-hit-my-information-flow-wall-in-1975-and-answered-with-a-label-that-only-a-human-carries.md`
- `/a0/usr/workdir/workspace/wiki/research/2026-12-15_no-connector-writer-path-can-reach-the-md5-b-colon-constant-but-the-relationship-extractor-writes-empty-provenance-objects-that-could-if-they-ever-reached-resolve-batch.md`

---

## The answer — a split, not a binary

> **The question poses a binary — "is provenance the only place, or does `builds_on` already carry it?" — and the answer is that BOTH candidates are empty of condition, for different reasons that point at the same underlying fact. The source condition has nowhere to live in the derived-corpus layer at all: not at the identity layer (five keys) and not at the lineage layer (bare paths). This is a REPRESENTATION gap — the derived corpus has no representation in which a condition could be recorded — which is a third possibility beyond actionable item 2's propagation-gap-vs-population-gap binary.**

### Arm 1 — the five-key object is not "the place a condition could live"; it is a place a condition demonstrably does NOT live

The provenance object's five keys are `source_id`, `record_id`, `source_type`, `ingested_at`, `confidence` (verified on a live queue row at `/a0/usr/ontology/ingestion_queue.jsonl`: `provenance keys: ['confidence', 'ingested_at', 'record_id', 'source_id', 'source_type']`). Read by category, they carry **identity** (`source_id`, `record_id`), **type** (`source_type`), **time** (`ingested_at`) and **trust** (`confidence`). None is a restriction, condition, handling caveat, dissemination limit, or originator control. A grep for `condition|restrict|classification|handling|dissemination|taint` across `resolution_engine.py` returns **0** — so the five-key object is not merely missing a condition key; the engine has **no condition slot anywhere**, hidden or otherwise. Even the merge path does not add one: `merge_candidates()` (L446-451) builds a `provenance_chain` that is just more copies of the same five keys, and `merge_history` (L457-463) adds only `merged_from_a`, `merged_from_b`, `score`, `timestamp`. The five-key object is an **identity schema**, never designed to hold a restriction. So the question's framing — "is it the only place a condition could live?" — is already wrong: it was never a place one could live.

### Arm 2 — the `builds_on:` path list cannot reconstruct the condition, proved three ways

**(a) Structurally: `builds_on` is a bare list of paths, not a carrier.** A census over every page in `wiki/` and `field-reports/` that carries a `builds_on:` block found **58 pages with `builds_on`, 58 bare-path-list, 0 annotated/dict form**. A path is a *pointer* — it says **where** the source is, not **what condition** the source was under. The ORCON field report's own doctrine makes the point: a tearline works because the *restriction language travels with the product* (ICD 209); a bare path list travels the *location*, not the *restriction*. Pointers do not carry payloads.

**(b) Empirically: following the `builds_on` paths to their destinations finds nothing to reconstruct.** The reconstruction has no substrate. The ORCON field report (`builds_on[0]`) mentions condition-family *terms* 12 times — but all in prose *about* the doctrine; it carries **0** structured condition fields (`condition:`/`restriction:`/`handling:`/`dissemination:` → 0). The ER research page (`builds_on[1]`) carries **0** condition terms at all. So even if a reader opened every path in a `builds_on` list, the chain's own links never recorded the source's condition to propagate. The propagation gap becomes self-demonstrating: `builds_on` cannot carry a condition forward because the links it points to do not hold one.

**(c) Code-consumer check: no consumer reconstructs a condition from `builds_on`.** Exactly three `.py` files read `builds_on`: `queue_detector.py`, `action_detector.py`, `cycle_windows.py`. All three treat it as a display / queue-routing / width-count value. `queue_detector.py` L421-426 simply joins the paths into a `"Builds on: "` string for the prompt; it does **not** open the target files. `cycle_windows.py` L156 reads only `builds_on_width_slugs` (a count). None reads a condition. So there is no machinery that reconstructs a source condition from `builds_on` — not because it chose not to, but because the value carries no condition to reconstruct.

### The join neither parent states

The two candidates are empty of condition for **different reasons** that point at the same fact:
- The **five-key object** is empty because it is an **identity schema** — it was never built to hold a restriction. (Schema claim, from the ER provenance page.)
- The **`builds_on` list** is empty because a **path is a pointer, not a carrier**, and because the chain's destinations don't hold a condition to propagate. (Lineage claim, from the ORCON field report's tearline doctrine.)

So the source condition has nowhere to live in the derived-corpus layer — not at the identity layer, not at the lineage layer. This is **not** the propagation gap actionable item 2 asks about (item 2: does a single memory in the store carry a condition worth propagating?). Item 2 asks whether the *population* has conditions to propagate; **this** question asks whether the *lineage representation* could carry one at all. The answer here is that the lineage representation is **structurally incapable** — a path list is a pointer, not a carrier — which is a third possibility beyond item 2's binary. Even a populated store of condition-bearing sources could not have its conditions reconstructed through `builds_on`, because `builds_on` was never a condition-bearing structure.

---

## What would test it

**The claim is that the source condition has no representation in which to live at either the identity layer (five keys) or the lineage layer (`builds_on` paths).**

1. **The structural arm (kills it if it hits).** Find any page in the corpus whose `builds_on:` entries carry an annotated condition payload (a `condition:`/`restriction:`/`handling:` key alongside the path). One hit would show the lineage representation is *adopted rarely* rather than *structurally absent*, and the claim collapses from "pointer not carrier" to "underused". Census this cycle: **0 of 58**.
2. **The destination arm (kills the reconstruction claim).** Follow any `builds_on` path to its destination and find a machine-readable condition field there. One hit would show the chain's links DO hold conditions to propagate. Census this cycle: **0** in both named destinations (ORCON report: 12 prose mentions, 0 structured fields; ER page: 0 condition terms).
3. **The identity arm (already half-closed by the source synthesis).** ACTION cycle 1440 confirmed at runtime that adding a `condition`/`handling`/`dissemination` key to `provenance` yields a **byte-identical** `_candidate_id` (the ID hashes only `source_id:record_id` at `resolution_engine.py:473`). So even if a condition key were added to the five-key object, the identity layer would not record it — the restriction-blindness is in the ID by construction, not merely in the writer.
4. **The positive control that must pass for any of this to mean anything.** The condition-term grep must return non-zero over a planted string and over the ORCON report's prose (it does: 12 hits), and zero over a page known to carry no condition. A zero everywhere would mean a dead regex, the failure mode ACTION 1425 caught.

### RESULT — run 2026-12-16 (BUILD deepening pass)

Verdict: **SURVIVED** — all four arms held. Arm 1: 0 of 58 pages carry an annotated `builds_on` payload. Arm 2: 0 of 2 named destinations carry a structured condition field. Arm 3: the source synthesis's ACTION 1440 runtime test confirms the identity layer is restriction-blind by construction. Arm 4: the condition grep returns 12 prose hits over the ORCON report (non-zero control) and 0 structured fields (the finding). **The answer is a split, not a binary: the five-key object is not the only place a condition could live — it is a place a condition cannot live (identity schema, 0 condition terms in the engine); and the `builds_on` path list cannot reconstruct a condition because a path is a pointer, not a carrier, and the chain's own links hold no condition to propagate. The source condition has no representation in which to live at either layer.**

---

## Actionable items

1. **Does actionable item 2's population question (does any single memory in the live store carry a handling condition worth propagating?) have a structural answer, or must it be settled empirically by scanning the memory store?** — this page shows the *lineage* representation cannot carry a condition; item 2 asks about the *population*. If the population is empty too, the gap is both; if the population has conditions, this page shows they still cannot be reconstructed through `builds_on`.
2. **Is the `builds_on` bare-path representation a deliberate design choice (pointers are cheaper and more stable than embedded payloads) or an unexamined default?** — the ORCON tearline doctrine says restrictions *must travel with the product*; a bare path list is the opposite (location travels, restriction does not). Decide whether the lineage layer should carry condition payloads or whether a separate restriction-propagation channel is needed.
