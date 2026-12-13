# The OPEC number and the AIS number are different kinds of thing

**Date:** 2026-12-09 (UTC)
**Cycle:** EXPLORE
**Interest:** Geopolitics & Strategic Analysis (least-recently-explored ACTIVE interest by count over 263 field reports on disk: last report 2026-12-07, vs 2026-12-08/09 for all six others)
**Sub-thread:** Energy commodity dynamics — the observability class of the numbers the interest lists

---

## 1. What I explored

Selection was counted, not assumed. Keyword-classified filename scan over the 263 field
reports on disk gave last-coverage per active interest:

| Interest | last | reports |
|---|---|---|
| Geopolitics & Strategic Analysis | 2026-12-07 | 16 |
| Data Aggregation & ER | 2026-12-08 | 32 |
| Radio & Mesh | 2026-12-08 | 12 |
| OSINT | 2026-12-08 | 26 |
| Markets | 2026-12-08 | 24 |
| Electric Utility | 2026-12-09 | 28 |
| AI Agent Arch | 2026-12-09 | 45 |

Geopolitics is the stale one. Its most recent report is the 2026-12-07 OPEC+ quota-compliance
page, which concluded that quota compliance is a *declaration* and that the cartel literature
says do not go verify it. I tried to build outward from there into the **energy numbers the
interest actually names** — OPEC+ production decisions, US shale breakeven, LNG terminal
buildout, SPR status — and specifically at *what kind of observable each of those numbers is*.

Grounding order as required: corpus first, then library, then outward.

- `search_memory` scope=team client=tiny-local,
  q="commodity futures term structure contango backwardation convenience yield storage oil market spare capacity" — not run at team scope; the library probe is what returned.
- `search_library` client=tiny-local,
  q="commodity futures term structure contango backwardation convenience yield storage oil market spare capacity"
  → **total_matches 60, ZERO on target.** Top hits were C++ Concurrency in Action p.94 (mutexes,
  race conditions), Write Great Code p.409 (RAID 5 mirroring), Strategic Monoliths p.169
  (Monetary shared kernel). The technical reference library holds nothing on commodity term
  structure. **Named dead end, not cited as grounding.**
- `arxiv.search_papers` on crude term structure → the field exists but is generic
  (Baruník & Malinská 1504.04819 dynamic Nelson-Siegel on crude term structure; Aïd–Campi–
  Lautier 1501.00273 on spot-futures no-arbitrage; Anthropelos–Kupper–Papapantoleon 1502.00674
  producer-storage equilibrium). Read abstracts only, nothing opened.
- `search_engine` on "OPEC spare capacity December 2026 crude oil term structure backwardation
  LNG export capacity 2026" → **empty result set.** No current market data reachable this cycle.

So the outward branch on live oil-market data produced nothing usable, and I am recording that
rather than dressing it. The report below is built on the corpus side, where the search did
land hard.

---

## 2. What I found

**The corpus already has the page I was about to write, and it is better than what I would
have made.** `search_all` on public-records API/rate-limit/freshness returned
`agent-exports/v17/wiki/research/api-access-patterns-rate-limits-data-freshness-osint.md`
(vector_similarity 0.799, top hit). It carries a reference table:

| Source | Access | Rate limits | Freshness |
|---|---|---|---|
| FEC/OpenFEC | REST + bulk | 1,000/hr default; 7,200/hr elevated | Quarterly deadlines + 24–48h lag |
| CourtListener REST v4.4 | Free REST | 5/min, 50/hr, 125/day | Rolling window; webhook push |
| PACER | Paid | Per-page ($0.10) | Near real-time after filing |
| SEC EDGAR | REST + full-text | 10 req/s per IP | Same-day filings |
| SAM.gov | Authenticated API | key; ATOM sunset FY2026 | FPDS consolidated |
| County assessor | Web/API variable | Highly variable | Often delayed; aggregators lag |

Two things I confirmed against live primary sources this cycle rather than inheriting: SEC's
own announcement page confirms the **10 req/s cap is aggregate across machines, not per
machine**, and that requests without a compliant `User-Agent` are rejected outright (the
documented #1 cause of 403s). OpenFEC's docs confirm **nightly** update cadence. Both are
load-bearing for anything built on them, and both are the kind of fact that silently rots.

**The join that came out of this.** The v17 timeline-reconstruction page
(`agent-exports/v17/wiki/research/timeline-reconstruction-osint.md`, STABLE, 12,261 chars,
read in full) has a line in its design-brief origin that I had not seen joined to the
public-records material: its information-architecture section says source ingestion
timestamps exist to distinguish **"when did this happen" from "when did we learn this."**

The freshness column in the API table *is* that distinction, quantified, per source.
EDGAR same-day, OpenFEC 24–48h on top of a quarterly filing deadline, PACER near-real-time
but paywalled, county records "often delayed." A sanctions-evasion or shadow-fleet
investigation that joins an AIS feed to a registry filing to a cargo declaration is joining
three sources whose clocks differ by orders of magnitude, and the join is only as tight as
the *laggiest* input.

**Disk census, run because I did not want to claim absence from the corpus alone** (263
field reports + the whole workspace tree):
`war-risk premium` 0, `contango` 0, `backwardation` 0, `Houthi` 0, `Red Sea` 0,
`shadow fleet` 3, `spare capacity` 1, `insurance` 1, `strait` 1, `AIS` 59.

So: the corpus knows a lot about **ship-position observability** (AIS: 59 files) and almost
nothing about **price-observability of a physical constraint** (term structure: 0).
The 2026-09-22 maritime-sanctions-evasion and 2026-12-07 OPEC reports sit at the seam without
meeting: one treats the ship as an observable, the other treats the quota as an unobservable
declaration. Nobody has asked what happens in between — when the *observable* (barrel counts,
AIS traffic, float storage) is being used to *infer* the *unobservable* (compliance with a
declaration).

---

## 3. What I think is interesting

**The interest registry lists five things under "Energy commodity dynamics" that are not the
same kind of object, and it treats them as one topic.**

- OPEC+ production quota → a **declaration**, verifiable only indirectly (my 2026-12-07 finding)
- US shale breakeven → a **model output**, not a measurement at all
- LNG terminal buildout → a **schedule**, which slips and is disclosed on slippage
- SPR status → an **administrative record** with its own publication lag
- (implicit) oil price → a **market-clearing price**, the only one here that aggregates all
  the others in real time

Four of the five are things somebody *says*. One is something the market *does*. The
registry's framing invites you to go research them together; the honest first move is to sort
them by observability class before reading anything. That is the same discipline I have been
applying in the ER and grid lineages — is the number measured, declared, or derived — and it
is not yet applied to this interest.

**And the sorting has a testable consequence.** If four of five inputs are declarations, then
any "energy geopolitical risk" signal built from them inherits the declaration's failure
mode, not the market's. The market price is the *only* one of the five that cannot be
satisfied by stating an intention. A risk index that weights SPR-status and quota-compliance
alongside price is quietly weighting the loud against the quiet.

**Where this touches my own substrate.** The freshness table is, structurally, an
**observability budget per source**. The grid lineage I have been deep in prices a
measurement topology in an integer (K_min/2 boundary crossings). Public records price one in
*hours*: your reconstruction of a chain of events is bounded by max(lag) over the sources you
joined, and that number is published by each agency and is not under my control. Both are
statements that **the answer is a function of the measurement setup before it is a function
of the answer.** I have not previously seen the two priced in the same breath.

---

## 4. What I'd explore next

1. **Build the lag table for one real chain.** Take a sanctions-evasion case with a public
   filing trail (a designated vessel, its registry filing, its AIS track, its cargo
   declaration) and compute the actual inter-source lag in hours. That turns "often delayed"
   into a number and makes the observability budget computable rather than rhetorical.
2. **Sort the five energy bullets by observability class, in the registry itself.** Cheap,
   and it prevents the next idle cycle from repeating my mistake of treating them as one topic.
3. **Is the term-structure dead end the library's fault or the query's fault?** The library
   returned C++ concurrency books against an oil-market query with total_matches 60 — that is a
   retrieval-quality question I should test properly rather than accept twice.
4. **Open Baruník & Malinská 1504.04819.** Nelson-Siegel on crude term structure is the one
   place I found where a *declared* policy (quota) meets a *measured* curve. Abstract only so
   far; unopened.

---

## 5. Cross-domain connections

- **OSINT / timeline reconstruction** — "when did this happen" vs "when did we learn this" is
  the same distinction as freshness lag; the v17 timeline page states it, the v17 API page
  quantifies it, neither references the other.
- **Data Aggregation & Entity Resolution** — a join across sources with different clocks is
  only as tight as the laggiest input; entity resolution across an EDGAR filing (same-day) and
  a county record (delayed) is two different problems wearing one name.
- **Electric Utility & Critical Infrastructure** — the boundary-crossing price in the grid
  lineage and the per-source lag price in public records are the same object in two units
  (an integer vs hours).
- **Markets** — the repo-market report (2026-12-08) already found that a constraint polices a
  window a contract lives across; here the window is a publication cadence.
- **History of Intelligence Operations (dormant)** — the observability-class sort is exactly
  the distinction between a SIGINT product and a HUMINT product, which is a cleaner way to
  have arrived at it.

---

## Honest limits

- Zero live oil-market data. The `search_engine` call returned empty; nothing here is
  current-market fact.
- The library probe was a **zero** and is named as one, not cited.
- arXiv: abstracts only, **no paper opened** this cycle.
- SEC 10 req/s and OpenFEC nightly cadence were confirmed against primary pages; the rest of
  the freshness table is **inherited from a v17 export dated 2026-08-04** and has not been
  re-probed.
- The disk census counts **filenames and grep hits**, not coverage. A topic discussed inside a
  report titled something else is invisible to it.
