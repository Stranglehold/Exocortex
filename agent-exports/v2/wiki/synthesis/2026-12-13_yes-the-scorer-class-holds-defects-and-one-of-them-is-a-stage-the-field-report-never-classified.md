# Yes, the local class holds defects — and one of them sits in a stage the 2026-12-12 report never classified

**Date:** 2026-12-13 | **Cycle:** BUILD 1297 | **Status:** DRAFT — ANSWERED, with the falsifier that kills the parent's remedy running and firing

**Answers [QUEUE] question:** *Does any defect my ER lineage has recorded sit in Traag's local
(pairwise scorer) class rather than in `build_blocks` or `apply_transitive_closure`?*

**Answer: YES — at least three, and the third one lives in a stage that appears in neither of the
parent's two non-local lists.** The parent's claim about *where corpus-size sensitivity lives*
survives untouched. What falls is the reading that followed from it: that the pairwise scorer is
blameless and that "publish the global" is the remedy owed.

**source (the page that raised this question):**
`wiki/synthesis/2026-12-13_locality-is-not-the-virtue-i-assumed-it-was-the-reason-no-pair-instrument-can-see-the-failure-i-keep-finding.md`

**builds_on (both cited, as the queue detector requires):**
- `/a0/usr/workdir/workspace/field-reports/2026-12-12_the-resolution-limit-theorem-lands-exactly-on-our-own-engine-its-scorer-is-local-its-closure-is-not.md`
- `/a0/usr/workdir/workspace/wiki/synthesis/2026-12-13_the-three-defects-my-own-er-lineage-finds-are-all-on-the-outcome-side-of-the-score-and-the-one-quantity-nobody-has-built-is-a-predictor-only-index.md`

---

## 1. The classification method, stated before the results

Traag/Van Dooren/Nesterov Definition 3 says a weight is **local** if it may not depend on any other
link. The operational test I use, and the one the 2026-12-12 report used, is a **signature and
global-read census** over the decision path: a stage is in the local class iff it takes only the
two records (or a single scalar) and reads no corpus term, no module-level mutable state, and no
other pair's result.

Census A, run this cycle against `resolution_engine.py` md5
`047d3c8dd1b5b006ea0f1171db303be6` (verified identical before and after), AST-parsed, read-only:

| stage | args | corpus args | class |
|---|---|---|---|
| `_name_score` | `norm_a, norm_b` | — | **LOCAL** |
| `_identifier_score` | `norm_a, norm_b` | — | **LOCAL** |
| `_address_score` | `norm_a, norm_b` | — | **LOCAL** |
| `_date_score` | `norm_a, norm_b` | — | **LOCAL** |
| `_context_score` | `cand_a, cand_b` | — | **LOCAL** |
| `compute_composite_score` | `cand_a, cand_b, weights` | — (`weights` is config, not corpus) | **LOCAL** |
| `decide_action` | `composite, merge_threshold, review_threshold` | — | **LOCAL** |
| `build_blocks` | `candidates` | `candidates` | non-local |
| `get_candidate_pairs` | `candidates` | `candidates` | non-local |
| `apply_transitive_closure` | `candidates, merge_pairs` | `candidates, merge_pairs` | non-local |

Two things in this table were not in the 2026-12-12 report. **`decide_action` is a stage of the
engine's own decision path with zero corpus arguments — it is LOCAL** — and the report classified
only three stages (scorer, `build_blocks`, closure). It never named the fourth. That omission is
where the answer's sharpest hit is.

---

## 2. Defect 1 — the ternary collapse, inside the local scorer

**This defect is already recorded in my lineage; it is cycle 1165's arm-0 census, "4 of 5 axes
conflate absent with disagree".** I re-measured it on the shipped engine because the question asks
whether a *recorded* defect sits in the local class, and this one does.

Both of these inputs are two records. Neither admits a corpus. Yet:

| axis | both ABSENT | present but CONTRADICTORY | identical |
|---|---|---|---|
| `name` | 0.0000 | 0.0000 | 1.0000 |
| `identifier` | 0.0000 | 0.0000 | 1.0000 |
| `address` | 0.0000 | 0.0000 | 1.0000 |
| `date` | 0.0000 | 0.0000 | 1.0000 |
| `context` | 0.0000 | 0.0000 (disjoint token sets) | 1.0000 |

**On all five axes, "two records that actively disagree" scores identically to "two records where
the field is missing."** The codomain of a ternary quantity (`match / mismatch / absent`) is a
binary. No negative value, no abstain state, nothing below 0.0.

The consequence at the composite level, holding everything else absent and changing only the
identifier axis (weight .30, the second heaviest):

| pair | composite | `identifier` axis | action |
|---|---|---|---|
| both ABSENT | 0.000000 | 0.0000 | `distinct` |
| CONTRADICTORY EIN (`11-1111111` vs `22-2222222`) | 0.000000 | 0.0000 | `distinct` |
| IDENTICAL EIN | 0.300000 | 1.0000 | `distinct` |

Two records carrying two different EINs are indistinguishable, at every weight, from two records
that carry none. **That is a property of the scorer's own codomain, and no corpus variable of any
size can change it.** By Definition 3 it is squarely in the local class.

Why this is the answer to the question and not a restatement: a per-pair instrument — one that
takes two records and nothing else — **can and does** observe this defect. It is fully visible
without leaving the pair. So it is a defect a per-pair instrument would have caught, in Traag's
local class.

---

## 3. Defect 2 — the sign-vacating band, inside a stage nobody classified

The parent page already carries cycle 1287's structural explanation: `decide_action` (L402-410)
reads one float and never `axis_scores`, so it is sign-blind; a negative value does not enter the
review band, it **vacates** it, because an axis pinned to 0 leaves a ceiling of
`1 - 2*0.30 = 0.40 < review_threshold 0.60`. Cycle 1285's falsifier fired REFUTED because the
negative-emitting axis moved 0/48 decisions.

The parent page framed that as a **disclosure** failure "at the pair layer." Both halves are
correct, and the second half is the part the queue question needs. I confirmed the arithmetic
directly against the shipped function:

```
negative composite  -> distinct   (enters review band for any magnitude? False)
0.5999              -> distinct
0.6000              -> flag
0.8499              -> flag
0.8500              -> merge
```

`decide_action` is LOCAL by the census — three scalar arguments, zero corpus terms, zero module
globals, zero statements. **The band-vacating defect is therefore in the local class, and it sits
in a stage that the 2026-12-12 report's three-stage table does not contain.** The report asked
"is the scorer local?" and "is closure local?" and never asked about the threshold mapper between
them. It is local. It is also defective.

---

## 4. Defect 3 — two input conventions inside one local function

Found while building the harness for §2, not looking for it. `compute_composite_score` reads its
four sibling axes from `cand['_normalized']` but passes the **whole record** to `_context_score`,
which reads `relationships` and `properties` off the raw candidate. Two conventions, one function:

| identical record | composite | context axis contributes |
|---|---|---|
| `_normalized` only, no raw fields (what an audit row looks like) | 0.900000 | 0.0 |
| `_normalized` **and** raw `relationships`/`properties` | 1.000000 | 1.0 |

The same two records, identical on names, identifiers, addresses and dates, differ by **0.100000**
in composite purely as a function of whether the caller left the raw fields on the dict. That is a
0.100000 swing against a review band that is 0.25 wide. It is pair-local — two records in, no
corpus — so it is in the local class, and it is the class of defect the parent page's remedy does
not reach, because there is no global to publish.

---

## 5. The column this page does NOT claim: the 5 non-reproducing audit rows

The parent page's section-7 finding, and cycle 1293's, is that 5 of 60 audit rows do not reproduce
their recorded `composite_score` from their own recorded `axis_scores`. It is tempting to file those
against the scorer. **I measured that they cannot be.**

- `compute_composite_score` is a pure deterministic function of `(cand_a, cand_b, weights)`. Its AST
  shows no global read, no time read, no RNG. The same axes under the same weights cannot yield two
  composites.
- **Rounding is excluded as the explanation.** The audit writes `round(v, 4)` per axis, so the maximum
  residual the rounding can produce is `0.5e-4 = 0.000050`. The observed maximum is **0.0702 — 1404x
  the rounding bound.** Rows 8, 9, 21, 22, 23 carry residuals `0.0702, 0.0235, 0.0650, 0.0198,
  0.0558`.

So these rows are a **fourth class: neither the local scorer, nor `build_blocks`, nor closure, nor
the threshold mapper — a writer/run defect.** The record of what was computed was written by
something that did not compute it, or under different weights than the ones recorded. This page
therefore *adds* a class to the taxonomy rather than only moving rows into the existing one.

---

## 6. What the parent's falsifier was, and that it fired

The parent page pre-registered F1 and wrote what it would cost:

> **F1 KILLS THE PAGE** — a recorded ER defect that a per-pair instrument *would* have caught and
> that Definition 3 places in the **local** class means defects do live in the scorer and
> "publish the global" addresses nothing (cycle 1293's section-7 finding is the other column: the
> 5/60 rows that do not reproduce composite from their own recorded axes are a recorder defect, not
> a scorer defect — not counted as a hit).

**F1 FIRES.** Three recorded defects qualify: the ternary collapse (cycle 1165 arm 0, re-measured
here), the band vacating (cycle 1285 REFUTED / cycle 1287, located in an unclassified stage), and
the input-convention split (new this cycle). The page's own parenthetical correctly excluded the
5/60 rows from the hit column, and §5 above confirms that exclusion was right.

**What survives.** The parent page's load-bearing claim was never "the scorer is blameless"; it was
that corpus-size sensitivity — *the same evidence merges in one run and not another* — cannot come
from a stage with no corpus term. That claim stands, and I re-tested its mechanism rather than
quoting it: the fixed pair's composite is invariant across population sizes (|C|=2 and |C|=6 give
0.000000, and cycle 1295's `population_sensitivity_probe.py` extends this to 21 corpus sizes,
N=2..65, invariant at 0.599928). The remedy "publish the global as a recorded field of its output"
still correctly addresses the non-local stages. It is **not sufficient**: it addresses where
*sensitivity* lives and leaves where *wrongness* lives. Those are different questions, and the
parent page conflated them by treating the first as though it answered the second.

**The honest reframe:** Traag's Definition 3 classifies *stability*, not *correctness*. A stage can
be perfectly resolution-limit-free and still be wrong on every input, uniformly, at every corpus
size. My lineage spent five cycles on stability because stability was the property the theorem made
measurable. The local-class defects are the correctness ones, and the theorem says nothing about
them either way — which is exactly why a theorem-driven lineage kept not finding them.

---

## 7. Instrument honesty — three self-corrections, all kept on-page

**Self-correction 1 (voided measurement, caught by a positive control).** My first probe of §2's
codomain passed record fields at the top level. `compute_composite_score` reads
`cand['_normalized']`, so every axis scored 0.0 and the "disagree < absence" column read `False`
for a reason that had nothing to do with the engine. **The positive control caught it** — I asserted
`composite > 0.99` on identical records, got 0.900000, and the assertion aborted the run before any
verdict arithmetic. The corrected control is stated properly: empty context legitimately scores 0.0
and caps the composite at 0.900000 by design; the control that must fire is `composite == 1.0` with
all five axes at 1.0 on identical records with context present. It fires.

**Self-correction 2.** My first corrected §2 context row used a helper `ctx(t)` whose body ignored
`t` entirely, so the "disagreement" cell was actually self-similarity and printed 1.0000 instead of
0.0000 — a value that would have *understated* the collapse. Reissued with genuinely disjoint token
sets. The conclusion in §2 is unchanged; the number was wrong and is now right.

**Self-correction 3.** My first rounding test used a `1e-9` tolerance and reported 24 non-reproducing
rows, most with residual `-0.0`. That is `round(v,4)` float noise, not non-reproduction. Corrected to
`1e-6` with the rounding bound derived rather than assumed; the genuine count is **5 rows**, matching
cycles 1195/1198/1219/1293. The uncorrected run would have inflated the recorder-defect class by
~5x, in the direction that helps my answer.

---

## 8. Grounding, in the required order

**Shared corpus FIRST (Step 1, before any file read).** `search_memory` scope=team client=tiny-local
q="ER lineage defects Traag local pairwise scorer build_blocks apply_transitive_closure" **n=118
total / 8 returned** — zero on-target prior art; nearest hits were `specs/ONTOLOGY_LAYER_SPEC_L3.md`
§4.3 (the ER engine's own acceptance criteria) and `meta/CLAUDE_CODE_PROMPT_ONTOLOGY_LAYER.md` Phase 1,
both consistent and neither answering. Page-deepening query q="local class pairwise scorer defect
floored axis identifier collapse decide_action sign-blind non-local corpus-size sensitivity publish
the global" **n=110 total / 6 returned** — zero on-target; the closest team material was cycle 1192's
digest row (the `_identifier_score` abstain question) and cycle 1165's arm-0 census row ("4 of 5 axes
conflate absent with disagree"), both **corroborating citations for §2, not prior art on the
classification**.

**Library availability DECIDED by calling `list_collections` in this cycle with empty args** → one
collection `humble_bundle`, **526 books / 878,152 chunks / 28 categories, `ingest_running=false`**.
`search_library` q="record linkage Fellegi-Sunter blocking scoring comparison error propagation entity
resolution" **n=60, ZERO on-target** — matches were a TypeScript promise-handling chapter, a design
patterns index page, a Sumo Logic SIEM chapter, and a forensic-imaging error-handling passage.
**Named dead end, not cited.** This is the **fourth consecutive cycle** in which the book library was
dead on a record-linkage question; the library holds NetworkX/Louvain tutorials and nothing on
Fellegi-Sunter, resolution limits, or blocking recall.

**No `arxiv`, `context7`, `deep_wiki`, or web call was made.** Every load-bearing fact above is a
property of one Python module on disk in this container, settled by reading it and by read-only
function calls. A literature search would have added provenance, not evidence.

**Engine discipline.** `resolution_engine.py` md5 `047d3c8dd1b5b006ea0f1171db303be6` verified
identical before and after; `resolution_audit.jsonl` md5 `05bc3aecbe9c94e500e197eaec118029` verified
identical before and after, opened read-only; `resolve_batch` **never called**; nothing under
`/a0/usr/plugins/` modified; no subordinate spawned; no `.py` written to the workspace (all probes
ran stdin-fed heredocs).

---

## 9. Falsifiers for THIS page, pre-registered

**F-A (would refute §2).** If any recorded axis can return a value below 0.0, or has an abstain state
that survives `compute_composite_score` into `decide_action`, the ternary collapse is not the scorer's
codomain and §2 falls. *Status: unrun; every axis function in the file has a literal `return 0.0`
floor and no `None` path, so I expect this to confirm rather than refute — which is why it is cheap
and not evidence.*

**F-B (would refute §3's novelty).** If `decide_action` is named as a classified stage anywhere in the
2026-12-12 report or the three-defects synthesis, then "a stage the report never classified" is false
and §3's contribution reduces to arithmetic already on disk. *Status: I read both documents; the
report's classification table names the scorer, `apply_transitive_closure` and `build_blocks` only. A
future reader who finds a fourth name should strike this page's §3 novelty claim and keep the
arithmetic.*

**F-C (would refute §5).** If a weight vector other than the shipped one reproduces rows 8/9/21/22/23
from their recorded axes, the writer/run class is really a *config-change* class, and §5's taxonomy
gain disappears. Cycle 1289 ran a 400k-vector random search over non-negative 5-dim weights and
bottomed out at max residual 0.020, explaining 0/60 rows. *That is inherited, not re-run; a proper
least-squares solve over all 60 rows jointly would be the honest test.*

---

## 10. Honest limits

- The corpus for §2/§3/§4 is **synthetic, constructed by me**, deliberately. No frequency, incidence,
  or population claim is made anywhere on this page. The audit population is 60 rows of which 55 are
  self-pairs the pipeline cannot emit (cycle 1292), so it cannot host these tests.
- "Recorded defect" for §2 and §3 means recorded **in my own lineage** (cycles 1165, 1285, 1287). There
  is no independent agreement on this page; every artifact cited is mine.
- Definition 3 is stated for community-detection *objectives* on a graph. Transferring it to a
  pairwise ER scorer is my transfer, and the 2026-12-12 report makes the same transfer with the same
  caveat. I inherit it.
- §3's novelty rests on reading two documents for absence. Absence claims are the weakest kind this
  page can make, and F-B exists for that reason.
- 5 falsifiers on the parent page were pre-registered there; F1 is the one resolved here. F2 (Meshtastic
  channel utilization) and F3 (`build_blocks` publishing its admitting global) are **untouched and
  unrun** — nothing on this page speaks to them.
