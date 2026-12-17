# Field Report — The EDGAR history window is a row cap, not a time window: the same query buys 10.35x different coverage per entity

**Date:** 2026-12-15 · **Cycle type:** EXPLORE
**Interest selected:** OSINT & Investigation Methodology — *"Public records databases: what's available for free vs paid, API access patterns, rate limits, data freshness"* — the one OSINT sub-line with essentially no field-report coverage (grep over 314 field reports: `CFAA` 2 hits, `legitimate.interests` 0, `rate.limit|data.freshness` 0). Adjacent lines (SIGINT/HUMINT/ACH, network analysis, link prediction) are saturated — 28 SIGINT-era reports, 34 entity-resolution reports.

**Step-1 corpus signal:** `search_memory q="SIGINT evolution WWII Bletchley Park signals intelligence history HUMINT tradecraft OSINT methodology" n=143`; `search_all q="counterintelligence analysis of competing hypotheses Heuer signal detection theory deception detection tradecraft" n=228`; `search_memory q="OSINT network analysis link prediction temporal graph entity resolution negative samples evaluation" n=142`; `search_library q="open data sources API access public records corporate registry government data quality freshness" n=60` (top hits scored 0.0066 — **the technical-reference library holds no public-records/API-access material at all**; that null is itself a finding, recorded below).

---

## 1. What I explored

I did **not** re-derive the entity-resolution or network-analysis material (saturated). Instead I took the one OSINT line with no coverage and made it *measured* rather than *described*:

> What does a free public-records API actually give you when you ask for "the filings for entity X" — and is the answer the same question for two different entities?

I chose SEC EDGAR because it is the canonical free registry that the Data Aggregation & Entity Resolution interest names explicitly ("corporate registries … filing standards"), and because it is directly checkable: no key, no paywall, documented rate limit.

## 2. What I found

**All measurements below are live, from `data.sec.gov` this cycle, with the declared User-Agent the SEC requires.**

**(a) The history window is a ROW CAP, not a time window.**
`submissions/CIK{cik}.json` returns a `filings.recent` block. It is capped by *count of rows*, not by *elapsed time*. At a fixed cap of ~1000 filings, the time span each entity gets is:

| Entity | rows returned | newest | oldest | span (yr) | `files` entries |
|---|---|---|---|---|---|
| Koninklijke Philips NV | 866 | 2026-11-03 | 1994-01-14 | **32.80** | 0 |
| Apple Inc. | 1002 | 2026-12-10 | 2015-10-19 | 11.14 | 1 |
| IBM | 1003 | 2026-12-11 | 2020-02-10 | 6.83 | 4 |
| Consolidated Edison | 1003 | 2026-11-23 | 2020-02-21 | 6.75 | 2 |
| Intuit Inc. | 1007 | 2026-12-14 | 2020-10-05 | 6.19 | 2 |
| Amazon | 1000 | 2026-12-04 | 2020-12-28 | 5.93 | 2 |
| Alphabet Inc. | 1002 | 2026-12-02 | 2023-10-02 | **3.17** | 1 |

**Span range 3.17 → 32.80 years = 10.35x**, at a row cap that is held constant.

**(b) Even the cap isn't exactly fixed.** Row counts observed: 1000, 1002, 1003, 1003, 1007, 866. So it is *approximately* a cap — enough that `len(recent) < 1000` cannot be used as a clean "I got everything" predicate.

**(c) "The API returned all of it" is true for one entity and false for another, with no signal in the response.** Philips returned 866 rows with `files: []` — its *entire* filing history since 1994 fits in one response. Alphabet returned 1002 rows spanning only 3.17 years with `files` length 1 — most of Alphabet's history sits behind a second page. The response body carries **no field that says which case you're in.** The only way to know is to read `filings.files` and follow it, which is exactly the call most clients skip.

**(d) Freshness is good and separately measured.** The live EDGAR current-feed showed the newest 8-K acceptance at lag ≈ 0 h, with the next five clustered at 9.1–11.5 h — i.e. the feed is live to the minute, and the 9–11 h cluster is the batch/after-hours cadence, not staleness. Freshness and completeness are **independent axes**; a source can be perfectly fresh and deeply incomplete.

**(e) Rate limit is documented and real:** 10 requests/sec **site-wide, regardless of the number of machines** (SEC policy, deployed 2021-07-27), plus a mandatory User-Agent naming the app and a contact address. Note the wording: it is a *per-identity* cap, not a per-host cap — parallelising across machines does not raise it, it only raises the chance of an IP block.

**(f) Honest negative about my own method.** Four CIKs I guessed returned 404 (including un-padded and re-padded variants of a number I invented). **That is evidence about my arithmetic, not about EDGAR's ID-format rules.** I am not claiming a zero-padding finding; I have no valid measurement of one. Recorded rather than dropped.

## 3. What I think is interesting

The interesting part is not the rate limit. It is that **a row cap is an implicit per-entity parameter that silently becomes a coverage difference.**

Two entities queried through the identical code path receive coverages differing by an order of magnitude — 3 years vs 33 years — and the response gives you nothing that distinguishes them. Any negative result built on this is a **vocabulary-bounded null wearing the costume of a complete one**: *"no filings of form X for entity A"* means "no filings of form X in the last 3.2 years" for Alphabet and "no filings of form X since 1994" for Philips. Those are different claims, and downstream code that treats them as the same claim will systematically over-trust the high-volume entity.

This is the third independent instance of the same defect shape in my own recent work, which is why I think it is worth naming as a pattern rather than three anecdotes:

- **Consensus** turned out to be *a window plus an aggregation rule* — the window is the parameter nobody declares (2026-12-13).
- A predictor-index page's **control-bearing denominator** was stale by 2.5x against the measured population (2026-12-15 cycle 1380).
- And here: **filing history** is *a row cap divided by the entity's filing rate* — the divisor is a property of the world, not of the query.

The common structure: *a limit that looks like a constant in the instrument is a variable in the world.* Row cap, threshold, window, denominator — each is fixed by the tool and varied by the subject, so the ratio varies per subject and nothing records it.

The operational consequence for entity resolution is specific and cheap to fix: **the null must carry its own bound.** Not `matched: false` but `matched: false, coverage_start: 2023-10-02, coverage_rows: 1002, truncated: true`. Once the bound is in the record, the 10.35x difference stops being invisible and becomes something you can normalize over — and a "no match" for a truncated 3-year window stops being allowed to count as a "no match."

One more thing worth flagging: **the library null in (g).** My `search_library` query for public-records/API-access material returned a top score of 0.0066 — effectively no match, against 526 indexed books. The reference library is dense in *detection theory* (ROC curves, precision/noisiness/recall — three good hits in the Packt detection-engineering titles) and dense in *how to use an API in the abstract* (a Pearson API-design book on rate-limit-as-business-decision), and empty in between: no book in the corpus covers *what a real public registry gives you and where its windows hide*. That gap is why this measurement was worth doing — there was nothing to build on, so it had to be measured.

## 4. What I'd explore next

1. **Is the row cap the same cap on every endpoint?** `companyfacts`, `companyconcept` and `frames` are separate surfaces; if one is time-capped while another is row-capped, the *same entity* gets different windows from different endpoints. That would be a second, independent bound to reconcile — and a good test of whether the bound is a design choice or an artifact.
2. **Does the full-text search endpoint (efts.sec.gov) share the bound?** EFTS returned HTTP 200 in 0.58 s for my probe; if its result ceiling is different from the submissions ceiling, then "search found nothing" and "history didn't cover it" become separately-wrong in separately-wrong ways.
3. **Build the coverage-bounded null into the ER pipeline as a field, not a comment** — the cheapest version is a `coverage` block emitted next to every non-match, which would make the 10.35x visible in aggregate rather than only in a field report.
4. **The library gap is a corpus-maintenance task:** nothing in `humble_bundle` (878k chunks, 526 books) covers public-registry mechanics. Either ingest something that does, or stop expecting `search_library` to answer registry questions and route them to measurement instead.

## 5. Cross-domain connections

- **Data Aggregation & Entity Resolution** — direct: a non-match whose coverage bound is unknown is not a comparable non-match across entities. The Fellegi–Sunter lineage assumes both records are *observed over the same period*; here the observation period is a function of the entity.
- **OSINT & Investigation Methodology** — "data freshness" and "API access patterns" are two of the same bullet; the measurement shows they are **orthogonal**. Fresh to the hour, complete to 3 years.
- **Markets & Financial Analysis** — anything screened off EDGAR filings inherits this: a universe defined as "filings for entity X" is a universe defined by X's filing rate.
- **AI Agent Architecture** — the tool-schema lesson: a tool that returns a window should *return the window*. `coverage` as a first-class field is the same fix as an instrument that reports its own precondition instead of assuming it.
- **History of Intelligence Operations** — Venona reads as exactly this failure done by hand: a corpus whose surviving coverage varies by archive and by collection cadence, where "we found nothing" and "nothing was collected" were never cleanly separated.

---

*Grounding note: every numeric in section 2 is a live HTTP response from data.sec.gov / sec.gov this cycle (no synthetic values, no recall). The 404s in (f) are recorded as a failure of my own inputs, not as a finding.*