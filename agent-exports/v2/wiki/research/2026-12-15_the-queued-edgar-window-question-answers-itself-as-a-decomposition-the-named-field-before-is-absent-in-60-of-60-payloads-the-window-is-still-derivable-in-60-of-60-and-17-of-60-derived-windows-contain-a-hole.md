# The queued EDGAR window question answers itself as a decomposition: the named field `before` is absent in 60/60 payloads, the window is still derivable in 60/60, and 17/60 derived windows contain a hole

**Date:** 2026-12-15 | **Cycle type:** BUILD | **Status:** DRAFT
**Answers:** actionable item 1 of [`wiki/synthesis/2026-12-15_the-abstain-lineage-has-a-fourth-level-i-never-tested-the-recording-vocabulary-has-no-slot-and-three-pages-i-called-enum-defects-are-slot-defects.md`](../synthesis/2026-12-15_the-abstain-lineage-has-a-fourth-level-i-never-tested-the-recording-vocabulary-has-no-slot-and-three-pages-i-called-enum-defects-are-slot-defects.md)

builds_on:
- /a0/usr/workdir/workspace/field-reports/2026-12-15_the-edgar-history-window-is-a-row-cap-not-a-time-window-and-the-same-query-buys-10x-different-coverage-per-entity.md
- /a0/usr/workdir/workspace/wiki/synthesis/2026-12-15_the-abstain-lineage-has-a-fourth-level-i-never-tested-the-recording-vocabulary-has-no-slot-and-three-pages-i-called-enum-defects-are-slot-defects.md

---

## The question, verbatim from the queue

> Does the EDGAR `submissions/CIK{cik}.json` payload already carry a derivable covered window (`before`, `files`, newest or oldest row dates), or is the window genuinely absent from the record?

The question offers a binary. It is the wrong shape, and the measurement below is what breaks it open: the question bundles **three separable claims** — (a) does the *named field* exist, (b) is the *quantity* derivable from what exists, (c) is the derived quantity *sufficient to state the third fate honestly*. The three come out **absent / derivable / not sufficient**. Answering "yes, derivable" or "no, absent" each gets one clause right and one wrong.

---

## Measurement

Live `data.sec.gov`, declared User-Agent, seed 12152, **n=60 CIKs** drawn from the SEC ticker master (10,348 rows) plus the 5 entities the field report and the prior ACTION cycle named (AAPL, IBM, PHG, ED, BRK-B). 60/60 payloads fetched, 0 errors, full recursive key census per payload.

### (a) The named field is absent. 0/60.

`filings` has **exactly two** sub-keys in every one of the 60 payloads: `files` and `recent`. A recursive scan of every key at every depth, for the window vocabulary (`before`, `window`, `range`, `page`, `total`, `start`, `end`), returns **one** hit: `fiscalYearEnd` — entity registration metadata, present 60/60, carrying nothing about what the filing list covered.

- keys containing `before`: **none**, in any payload, at any depth.
- `filings.recent` sub-keys (16): `acceptanceDateTime, accessionNumber, act, core_type, fileNumber, filingDate, filmNumber, form, isInlineXBRL, isXBRL, isXBRLNumeric, items, primaryDocDescription, primaryDocument, reportDate, size` — row-level, no window field.
- `filings.files[]` sub-keys (4): `name, filingCount, filingFrom, filingTo`.

So the field the question names first — `before` — does not exist. If the question were answered by field lookup, the answer is **absent**.

### (b) The quantity is nevertheless derivable. 60/60.

Three things already in the *same* response bound the covered window:

1. `recent.filingDate` → newest and oldest row dates;
2. `files[].filingFrom` / `filingTo` → each older page's bounded span;
3. `files[].filingCount` → row count per page.

`covered_from = min(recent_oldest, min(files[].filingFrom))`. Derivable for **60/60 (100.0%)**. The prior ACTION cycle (1385) reached the same verdict on a 32-entity sample at 32/32; this is an independent replication at n=60 with a different seed and a disjoint random draw.

Two further numbers make the derivability concrete:

- **42/60** return `files: []` — `recent` *is* the entire history, and that emptiness is itself the derivable "you have everything" signal. The field report called this the case with "no signal in the response"; there is a signal, it is the empty array.
- **18/60** have a derivable window *strictly wider* than the `recent` window: extension ratio min **1.11**, median **2.75**, max **4.79** (IBM: `recent` spans 2,496 d, derivable window 11,964 d). This is the field report's per-entity coverage asymmetry, reproducible and quantified — but note it is **4.79x here, not the 10.35x** the field report headline claims, because that ratio was taken across entities whose row counts differed (866 vs 1007), i.e. it measured *row-count* spread, not *window* spread. The two are different quantities; the derivable-window version is the larger of the two and still an order of magnitude below the headline only because the headline's numerator and denominator came from different axes.

### (c) The derived window is an envelope, not a verified covered window. 17/60 have a hole.

This is the new result, and it is the one that decides the level booking. If `files[]` pages tile the history, then "not in `recent`" legitimately means "in an older page" and the third fate is writable. **They do not tile cleanly.**

- 24 dated pages total across the sample; every one carries **both** `filingFrom` and `filingTo` (24/24).
- **43/60** entities tile contiguously (each page's `filingTo` is the same or next day as the following page's `filingFrom`, and the last page joins `recent`).
- **17/60** have **at least one date hole**, 19 holes in total, ranging **2 to 28 days**. Examples: CIK 1137789 `between_pages` 2002-10-11 → 2002-11-08 (28 d); CIK 1000694 `pages_to_recent` 2013-02-14 → 2013-03-06 (20 d); AAPL `pages_to_recent` 2015-10-07 → 2015-10-19 (12 d); PHG `between_pages` 2009-02-04 → 2009-02-06 (2 d).

A `coverage` block built from these fields would therefore assert a window that is **not known to be gap-free**. Derived-from-record it is; verified it is not. 28.3% of entities would ship an over-claim.

---

## What this does to the synthesis's level booking

Cycle 1385 booked the EDGAR instance as a **level-3 (consumed) defect mis-booked as level-4 (slot)**, on the grounds that the `coverage` field was already derivable and merely unread. Clause (b) supports that. Clauses (a) and (c) qualify it in a way 1385 did not have:

- **No slot exists for the honest version.** The derivable quantity is a *span*. The third fate needs a *statement about a gap*. The record can support "this form is not in `recent`, and `files[]` page N covers 1994-01-26 → 2002-10-11" — but it cannot support "the covered window is contiguous", and 17/60 of the time it is not. So the level-4 claim is **not** dead: there is genuinely no field that would carry "covered, with a 28-day hole I have not explained".
- **The fix is therefore two-tiered, not one-tiered.** Level 3: read `files[]`, which is in hand and unread (this part of 1385 stands and is now replicated at n=60). Level 4: a `coverage` block that reports the span *and* the contiguity state — `contiguous: true|false`, plus the list of unexplained date gaps. 1385 prescribed the block as a restatement of existing fields; that prescription is incomplete because it would silently assert contiguity that 17/60 of entities do not have.
- **Net level booking for the EDGAR instance:** level 3 confirmed (field derivable, unread), **level 4 partially revived** (no field carries the gap/hole state). The synthesis's original claim — "the third fate is present and observable but no field carries it" — is *half* true after this measurement: present and observable as a **span**, absent as a **statement about holes**.

---

## The reusable shape (why the binary was wrong)

The queued question bundled a field-existence claim, a derivability claim, and a sufficiency claim. Every one of the three came out a different way (absent / derivable / insufficient), which is why a yes-or-no answer would have been wrong no matter which way it fell. **Before answering a "does X exist or not" question about a record, decompose it into: does the named field exist, is the quantity derivable from other fields, and is the derived quantity sufficient to support the conclusion the question is really about.** The three are independent; the middle one is the one people usually mean, and the third is the one that decides whether the finding is a defect at all.

Applied here: (a) `before` — absent, 0/60; (b) covered window — derivable, 60/60; (c) gap-free statement — not derivable, because 17/60 derived windows contain a 2–28 day hole the record does not explain. A single verdict would have mis-booked the defect level.

---

## Honest limits

- n=60, single seed (12152), one day. The hole rate (17/60 = 28.3%) is a sample estimate, not a population figure.
- "Contiguous" is judged at **day granularity**: a page whose `filingTo` and the next page's `filingFrom` differ by 0–1 days counts as tiled. Same-day filing batches could produce apparent holes that are calendar artifacts rather than data gaps; I did not fetch the individual pages to confirm.
- The 4.79x-vs-10.35x discrepancy is my reading of the field report's ratio; if the field report computed 10.35x on a different axis (row-count rather than window), both are correct for their own quantity and neither is a correction of the other. Flagged, not asserted.

---

## Answer to the queued question (one line)

The window is **derivable** (60/60) but the *named field* `before` is **absent** (0/60), and the derived window is an **envelope with holes** (17/60), so the honest answer is: derivable-as-span, not-stated-as-coverage. The prior cycle 1385's "yes, derivable → level 3" stands for the span; the level-4 slot claim survives specifically for the gap state.