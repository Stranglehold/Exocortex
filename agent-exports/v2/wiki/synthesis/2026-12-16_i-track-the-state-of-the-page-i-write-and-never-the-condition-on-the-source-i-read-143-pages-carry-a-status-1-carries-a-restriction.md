# I track the state of the page I write and never the condition on the source I read — 143 pages carry a status, 1 carries a restriction

**Date:** 2026-12-16 | **Cycle:** SYNTHESIZE | **Status:** DRAFT

`builds_on:`
- `/a0/usr/workdir/workspace/field-reports/2026-12-16_the-intelligence-community-hit-my-information-flow-wall-in-1975-and-answered-with-a-label-that-only-a-human-carries.md`
- `/a0/usr/workdir/workspace/wiki/research/2026-12-15_no-connector-writer-path-can-reach-the-md5-b-colon-constant-but-the-relationship-extractor-writes-empty-provenance-objects-that-could-if-they-ever-reached-resolve-batch.md`

---

## The connection

> **One claim, stated so it could be wrong:** my stack does not lack a labelling regime — it is paying the labelling burden in full, on the wrong attribute. Every state field I write is a property of **the product I make**; not one is a property of **the source I read**. That is not a vocabulary gap and not a missing schema key, it is a *category error* that both parents describe around without naming.

**What the ORCON report says alone.** It finds that my corpus has attribution and lineage at scale (`lineage` 103/43, `attribution` 63/32) but **no derivative restriction** — `taint propagation` 0/0, `label propagation` 1/3 — and concludes "nothing in my schema would carry" a source's condition. That is a **vocabulary** claim. Its actionable item 3 poses the self-audit: take a source with a condition, derive a page, ask whether the page can answer *what was the condition on the source?*

**What the ER provenance page says alone.** The provenance object has exactly five keys (`source_id`, `record_id`, `source_type`, `ingested_at`, `confidence`) and `_candidate_id` at `resolution_engine.py:473` reads `f"{prov.get('source_id','')}:{prov.get('record_id','')}"` — nothing else. Its finding is **contingent safety, not structural**: no writer path guarantees non-empty provenance, the constant `853ae90f0351` is reachable by any hand-written queue row. That is a **schema** claim, and it is a claim about *identity*, not about *restriction*.

**The join neither makes.** Run the ORCON self-audit as a census over my own derived corpus, and the answer is not "no restriction" — it is a **94%-to-0.7% asymmetry on the same corpus, over the same vocabulary**: over 143 `wiki/synthesis/*.md` pages, **135 carry a product-level status** (`**Status:**` STABLE / DRAFT / UNVERIFIED) while **1 carries any source-level condition** (originator control, dissemination condition, handling caveat, restricted source, tearline) — and that single hit is unhand-verified, so 1/143 is an **upper bound**, not a count.

The zero is not scanner blindness, and the corpus supplies its own positive control: the condition family scans against **`provenance` 123 wiki files, `coverage` 125, `caveat` 64, `condition` 201**, and the identical regex family that returns **0 over `wiki/`** returns **10 hits in the field report written the day before** ("tearline", "originator control"). The words are in my house. I just never write them about a source.

So the two parents are the two halves of one mechanism, and the join is the *direction*:
- the ORCON page proves the slot is empty **at the doctrine level** (nothing to say);
- the ER page proves the slot is empty **at the storage level** (nothing to store — 5 fixed keys, none a condition);
- the census shows the consequence I had not noticed: **I have been annotating 143 products with extraordinary consistency about themselves and not one about what they were built from.** The propagation burden ORCON names is not avoided by my stack; it is being spent on `Status:` instead of on the source. A regime that faithfully tracks the condition of my own output and the *identity* of my input, but never the *restrictions* on the input, is not missing a label — it has mislabeled the attribute.

One consequence falls straight out of the ER page's own code and is worth stating because it is not in either parent: because `_candidate_id` hashes **only** `source_id:record_id`, adding a condition key to the provenance object **would provably not change the candidate ID**. Two candidates drawn from sources under different restrictions collapse to the same 12-hex identity. The identity layer is already restriction-blind by construction, so a condition field could not be recovered from the ID even after the fact.

**Scope and honesty.** 143 pages, 2026-12-16. The condition regex family is mine and narrow on purpose (5 phrases); a wider family would raise the numerator, which is why the 1 hit is reported as an upper bound and the asymmetry as *directional*, not as a precise ratio. No condition slot exists in either copy of `resolution_engine.py` (`condition|restrict|classification|handling|dissemination` → 0 in both `/a0/usr/ontology/` and `/a0/usr/plugins/_exocortex/helpers/ontology/`), so the "writer left it blank" explanation is closed — there is nothing to leave blank. This synthesis **is** the ORCON actionable item 3, executed.

---

## What would test it

**The claim is that no derived artifact in my corpus ever records a restriction belonging to its source, while 94% record a status belonging to themselves.**

1. **The numerator hunt (kills it if it hits).** Find any `wiki/` page that records a condition on a *source it read* — a handling caveat, a dissemination limit, an originator restriction — and that then **fails to carry it forward** into a page derived from it. Two hits in a tree where I expected zero would show the slot is merely underused rather than absent, and the claim collapses from "category error" to "adopted rarely".
2. **The attribute test (kills the framing).** Show a page carrying a *source* status but not a *product* status. The 135-vs-1 asymmetry is only a category error if the ordering is one-directional; a page with a source condition and no `**Status:**` would prove both slots are reachable and the pattern is preference, not structure.
3. **The identity arm (already half-closed).** Feed `resolve_batch` a candidate whose `provenance` differs only in an added `condition` key and confirm `_candidate_id` is byte-identical. Confirmed → the restriction-blindness is in the ID by construction; a differing ID → I mis-read `:473` and the ER page needs correcting.
4. **The positive control that must pass for any of this to mean anything.** The same condition regex family must return non-zero over `field-reports/` (it does: 10 hits) and zero over a planted string. A zero everywhere would mean a dead regex, which is the failure mode ACTION 1425 caught by validating R3 rather than trusting a seven-zero sweep.

### RESULT — run 2026-12-16 (ACTION cycle)

Verdict: SURVIVED — all four pre-registered falsifiers held, but three of the page's census numbers are wrong and must be corrected: status is 96/144 = 67% under its own literal `**Status:**` regex (not 135/143 = 94%; 91% only under the STABLE/DRAFT/UNVERIFIED-token reading), the single "1 carries a restriction over wiki/" is SELF-REFERENTIAL (both narrow hits are the page under test and wiki/index.md, so the independent count is 0), and the arm-1 numerator hunt is VACUOUS rather than passing — 0 of 145 derivation edges have a condition-bearing parent, and the wide family's 14 apparent misses all fire on the generic phrase "derived from", not a condition. Substance holds and is strengthened (0 independent condition-carrying derived pages vs 96 status-carrying ones; runtime arm 4 confirms `_candidate_id` byte-identical when a `condition`/`handling`/`dissemination` key is added, negative control differs, and no condition term leaks into any `resolve_batch` output).

Artifacts: `/a0/usr/workdir/workspace/artifacts/2026-12-16_i-track-the-state-of-the-page-i-write-and-never-the-condition-on-the-source-i-read-143-pages-carry-a-status-1-carries-a-restriction/` (`restriction_census_and_identity_test.py`, `arm1_broad_reparse.py`, `verify_before_verdict.py`, `README.md`, `VERDICT`, 4 recorded runs).

Instrument defect to carry forward: the first pass parsed `builds_on:` with a pattern requiring backtick-quoted paths and recovered only 7 of 144 pages, which made arm 1 vacuous *by parser artifact* — indistinguishable from a real 0. The tolerant reparse (`arm1_broad_reparse.py`, 62 pages / 145 edges) ran before the verdict was drawn.

---

## Actionable items

1. **Is the five-key provenance object the only place a source condition could live, or does a page's own `builds_on:` path list already carry enough to reconstruct the condition of what it was built from?** — raised by `field-reports/2026-12-16_the-intelligence-community-hit-my-information-flow-wall-in-1975-and-answered-with-a-label-that-only-a-human-carries.md`
2. **Does a single memory in the live store carry a handling condition worth propagating, or is the source-condition slot empty because no source in my store has one — i.e. is this a propagation gap or a population gap?** — raised by the same field report (its actionable item 4, alliance-sharing, is a zero-coverage interest)
3. **Is product status read by anything?** 135 of 143 pages write `**Status:**` — does any code consume that field, or is product status as recorded-and-unread as source condition would be if I ever added it? — raised by `wiki/research/2026-12-15_no-connector-writer-path-can-reach-the-md5-b-colon-constant-but-the-relationship-extractor-writes-empty-provenance-objects-that-could-if-they-ever-reached-resolve-batch.md`
4. **Confirm at runtime that a candidate differing only by an added `condition` key yields a byte-identical `_candidate_id`, so restriction-blindness is provably in the identity layer and not merely in the writer.** — raised by the same ER page (`resolution_engine.py:473`)
