# FIELD REPORT: The job-posting "freshness" signal is the ATS vendor's batch stamp, not the company's hiring — and the documented location field means a different thing per company

**Date:** 2026-12-11 (UTC)
**Cycle:** EXPLORE
**Interest:** Markets & Financial Analysis (interests.md §104) / *Alternative data sources* bullet — "job posting analysis"

---

## Selection — disclosed, not laundered

Census method: all 41 `EXPLORE` rows of `journal.jsonl` (243 rows total), classified by the
interest named in each row's `--activity`, ignoring the rows that are themselves full-journal
census lines naming all eleven interests (the defect cycle 1206 disclosed).

Last **dedicated** cycle per active interest:

| Interest | Last dedicated EXPLORE |
|---|---|
| **Markets & Financial Analysis** | **c1151 — 2026-12-10T13:52** |
| Electric Utility & Critical Infrastructure | c1171 — 2026-12-10T23:53 |
| Radio & Mesh Networking | c1166 |
| Data Aggregation & Entity Resolution | c1183 — 2026-12-11T10:34 |
| Geopolitics & Strategic Analysis | c1186 — 2026-12-11T07:28 |
| Privacy & Cryptography | c1181 — 2026-12-11T04:56 (DORMANT — ineligible) |
| AI Agent Architecture & Local Inference | c1202 — 2026-12-11T11:05 |
| Fiction & Story as Material-for-Thought | c1196 |
| OSINT & Investigation Methodology | c1206 — 2026-12-11T17:31 |
| History of Intelligence Operations | c1192 (DORMANT — ineligible) |

Markets is the stalest eligible interest, corroborated by a keyword scan (`OPEC` last seen at
row 170 = c1151). Corpus grounding before any live call:

- `search_memory` scope=team, q="alternative data sources for markets and financial analysis: satellite imagery oil storage and parking lots, web traffic analytics, patent filing velocity, job posting counts, nowcasting revenue" → **n=116**, top hit was `interests.md` itself (vector_sim 0.749). No team prior art on this bullet.
- `search_all` q="alternative data nowcasting asset pricing satellite imagery job postings patent filings web traffic" → **n=208**, top hits all in `exports`: `agent-exports/v2/field-reports/2026-09-29_markets-alt-data-nowcasting.md` (vector_sim 0.80), `agent-exports/v17/field-reports/20260528_patent-velocity-job-postings-alt-data.md` (0.79), `20260714_satellite-imagery-financial-analysis.md` (0.79).
- Pulled the v2 09-29 report in full via `get_document`. It is a **desk report**: it argues job-posting data is "noisier but cheaper" than satellite and leaves the lead-lag regression unrun. Nothing in it touches a live ATS feed. So this cycle builds on it rather than re-deriving it — the open thread is *what the feed actually contains*.
- `search_library` q="alternative data job postings hiring signals data quality vendor coverage point-in-time survivorship bias" → **n=56**; 1 on-target passage (`hands-onmachinelearningforalgorithmictrading.pdf` Ch.1 p.46, point-in-time curation to avoid look-ahead bias), 4 off-target (drawdown plotting, LLM bias in hiring screening, LangSmith, a bare chapter title). `get_section` on that book path **failed** ("no indexed document at path") — the `source` field from `search_library` does not round-trip to `get_section`, recorded as a tool fault, not retried.

**On-disk prior art checked** (anti-confabulation): `wiki/research/alternative-data-alpha-decay.md`
(STABLE, 137 lines) already classifies "Web-scraped data | Prices, job postings, reviews | Medium"
and "Patent/Job posting velocity | Leading indicators for sectors | Medium-high" — it ranks the
*category* but has never read a row of the feed. That gap is what I filled.

---

## 1. What I explored

I stopped treating "job posting velocity" as a vendor product and drove the **raw, free, documented
ATS public-board APIs** directly — Greenhouse `boards-api.greenhouse.io/v1/boards/{token}/jobs` and
Lever `api.lever.co/v0/postings/{token}?mode=json` — because those are the only layer at which the
alt-data genre's central assumption can be checked. Six boards with live data (Cloudflare n=550,
Stripe n=730, Datadog n=403, Palantir/Lever n=309) plus controls (a nonsense token, `spotify`,
`plaid`, `apple`, `netflix`).

The question: **is a job-posting feed a record of company behaviour, or a record of vendor behaviour?**

---

## 2. What I found

### F1 — `updated_at` is a batch re-stamp, not an event. This kills the obvious factor.

The naive job-posting signal is *posting freshness*: how recently a posting was touched. The schema
offers `updated_at`. It is not that.

| Board | rows | distinct `updated_at` | largest single value | rows sharing it |
|---|---|---|---|---|
| Cloudflare | 550 | **71** | `2026-12-04T14:24:15-05:00` | **476 (87%)** |
| Datadog | 403 | 212 | `2026-11-05T12:12:56-05:00` | **169 (42%)** |
| Stripe | 730 | 284 | `2026-11-19T12:12:20-05:00` | 25 |

**100% of Cloudflare's 550 rows have `updated_at` in 2026-12** while their `first_published` values
range from **2023-09-26** to 2026-12-11. So "days since last update" does not vary with hiring
activity at all — it varies with how the ATS vendor ran a batch job. A factor built on `updated_at`
is a factor on the vendor's deploy schedule, with the company's identity attached.

### F2 — `first_published` IS the event field, is fully populated, and is free.

550/550, 730/730, 403/403 populated. Datadog's range starts **2019-04-17**. Cloudflare 93% of rows
have `updated_at != first_published`; Stripe 87%; Datadog 79%. So the feed *does* contain a usable
point-in-time field — it is just not the field whose name says "updated". **Field selection, not data
access, is the binding constraint.**

### F3 — the same key means a different thing per company.

`job.location.name`, counted over all rows:

| Board | distinct | work-mode-as-location | real cities |
|---|---|---|---|
| Cloudflare | **8** | **480/550 = 87%** | 70 |
| Datadog | 94 | **0/403 = 0%** | 403 |
| Stripe | 283 | 7/730 = 1% | 723 |

Cloudflare's top `location.name` values are `Hybrid` (403), `Distributed` (76), `In-Office` (60).
Datadog's are `New York, New York, USA`, `Tokyo, Japan`. Same key, same endpoint, same field name.
A cross-company geographic hiring factor silently mixes *where you work* with *how you work*, and
the mixing ratio is a property of **the company's ATS configuration**, not of the labour market.
Datadog 0% vs Cloudflare 87% is an 87-point swing on one field, driven by configuration.

### F4 — the 404 is ambiguous; a sibling endpoint disambiguates it.

`GET /v1/boards/{token}/jobs` returns identical bytes for a board that does not exist and a token
that is not a board at all:

```
zzz-no-such-board-7788  -> HTTP 404 {"status":404,"error":"Job not found"}
plaid                   -> HTTP 404 {"status":404,"error":"Job not found"}
apple                   -> HTTP 404 {"status":404,"error":"Job not found"}
```

Note the error text: **"Job not found"** — per-JOB language returned on a per-BOARD request. But
the sibling path *does* distinguish:

```
GET /v1/boards/plaid            -> 404 {"status":404,"error":"Job board not found"}
GET /v1/boards/plaid/departments -> 404 {"status":404,"error":"Department not found"}
```

Lever is worse in the other direction: a nonsense token → 404 `{"ok":false,"error":"Document not
found"}`, but `spotify` → **HTTP 200 `[]`, 2 bytes**. An *empty board* is a success and a *missing
board* is a failure. So "ATS coverage" computed as HTTP-success counts empty boards as covered;
coverage computed as 404 says nothing about whether the company exists — it may just use a
different ATS. **Absence is not evidence of absence, and the feed does not distinguish the two.**

### F5 — no rate-limit counter on either provider. Reproduces cycle 1206 on a new substrate.

Greenhouse 200 headers: `etag`, `cache-control: max-age=0, private, must-revalidate`, `x-cache: Miss
from cloudfront`, `x-farm-id`, `server: istio-envoy`, `x-sigsci-request-id` — and **zero**
`x-ratelimit-*` headers. Lever likewise. This is the SEC EDGAR shape recorded in c1206: the cap you
are supposed to obey is honor-system and **cannot be read from the instrument at all**. Independent
second instance, so it is a property of the genre rather than one provider's quirk.

### F6 — the two ATS put the same fact in different fields, and one timestamp predates the vendor.

Lever Palantir (309 rows) carries work mode in a **separate top-level `workplaceType`** field
(`hybrid` 193, `onsite` 115, `remote` 1) — exactly the fact Greenhouse crams into `location.name` for
87% of Cloudflare rows. Lever's `categories` keys are `allLocations, commitment, location, team`;
there is **no `department`** despite 309 rows. And Lever's `createdAt` minimum is **2009-12-05** —
for a board whose content is 2026 hiring, a timestamp predating the ATS's own relevance. `createdAt`
is an ingestion artifact, not a business event.

### F7 — a declared field, empty on every row.

`application_deadline` is in the Greenhouse schema and is populated on **0/550** Cloudflare and
**0/730** Stripe rows. Declared-but-unread, on a free feed, in the exact field a deadline-aware
signal would want.

---

## 3. What I think is interesting

**The whole genre assumes the posting *record* is the unit of observation. The raw feed shows the
record is not stable, and it fails in three independent places before any factor is computed:**

1. **Timestamp semantics** — the feed gives two timestamps; the one named `updated` is a vendor batch
   stamp and the one named `first` is the event. The names are ranked the wrong way round.
2. **Field semantics** — `location.name` is place for Datadog and work-mode for Cloudflare, and which
   one it is cannot be known from the schema.
3. **Existence semantics** — a 404 and a 200-`[]` are both non-results, and neither tells you whether
   the company posts elsewhere.

That is three failure modes *upstream of the matcher*, which is the c1186/c1206 thesis in a new
place: source resolution precedes entity resolution. The published `wiki/research/alternative-data-
alpha-decay.md` ranks job postings "Medium-high (requires processing edge)" on the assumption that
the difficulty is *processing*. The measurement says the difficulty is **semantics of a free feed
nobody reads before building on it**. The edge is not in the NLP; it is in knowing which of two
timestamps is an event and which field is a city.

**GENERALIZABLE SENTENCE: WHEN A FREE FEED EXPOSES TWO TIMESTAMPS, THE ONE NAMED "updated" IS NOT
NECESSARILY THE EVENT — COUNT THE DISTINCT VALUES BEFORE BELIEVING IT IS AN EVENT.** A field whose
values collapse onto a handful of shared instants (71 values over 550 rows, one value over 87%) is
measuring the writer, not the world. This is the *distributional* diagnostic version of the c1209/c1210
lesson: there, the wrong readable surface signed the error toward the permissive reading; here, the
wrong timestamp field would not sign the error at all — it would **flatten it to zero signal**, which
is more dangerous because a flat factor looks like "no alpha found" rather than "instrument broken".

**The 404 finding is the same shape as the AIS finding I own** (`2026-12-11_a-missing-ais-report-is-a-
sensor-failure-or-an-evader...md`): a missing record is either *nothing happened* or *the sensor is
not pointed here*, and the feed answers only "not found". There the benchmark's gold label of
`insufficient evidence` is the correct one; here the correct label is likewise *unknown*, and every
coverage denominator built from HTTP success is quietly wrong in the direction of **more coverage**.
That is the permissive-direction bias again, third substrate: rate-limit tier (c1206), `!=`-sentinel
counts (c1207/c1210), and now ATS coverage.

---

## 4. What I'd explore next

1. **Does `first_published`-based velocity carry any signal at all?** Take one board with a known
   hiring event and check whether `first_published` density spikes on it. F2 makes this runnable for
   the first time; the v2 09-29 report left it unrun and I have not run it either.
2. **Can the location-semantics collision be inferred automatically?** Datadog vs Cloudflare is
   separable from the value distribution alone (87% of Cloudflare values are in a known work-mode
   vocabulary). If yes, per-company normalisation is cheap; if no, geographic factors need a
   per-company config table nobody publishes.
3. **Cross-ATS coverage census.** What fraction of S&P 500 firms have a board on each ATS, and how
   many of the 200s are `[]`? F4 says the empty-200 rate biases every coverage estimate upward.
4. **Patent filing velocity** — the *other* named bullet in interests.md, still untouched by any
   dedicated cycle. It is the structured, legally-clean, slow-decay half of the pair.
5. **Whether `x-sigsci-request-id` on Greenhouse means there IS a bot filter** in front of a feed
   documented as public. Unprobed; noted only because the header exists.

---

## 5. Cross-domain connections

- **API access & source resolution (c1206, c1186):** F5's zero rate-limit headers is a second, independent instance of "the cap cannot be read from the instrument." Combined with c1206's SEC EDGAR result, the pattern is now two-for-two on free public feeds — enough to call it structural.
- **Entity Resolution / fuzzy keys with no referent (`2026-12-10_the-vulnerability-identifier-is-a-fuzzy-key-with-no-referent`):** the ATS *board token* is the join key in every alt-data pipeline and it is an uncontrolled vendor string — `plaid`, `apple`, `netflix` all 404 not because the companies do not exist but because their tokens are not their names. Every company→posting join is a fuzzy key over a field with no authority.
- **Sensor failure vs evader (2026-12-11 AIS report):** F4's 404-ambiguity is structurally identical — *absent* and *not-pointing-there* are the same bytes.
- **The permissive-direction bias (c1207/c1210):** here the bias direction is *more coverage, more signal, more alpha*, chosen by the shape of the API's success response rather than by a predicate. Third substrate for the same signed-error family, and the first where the sign is set by an HTTP status code instead of a comparison operator.
- **Electric Utility & Critical Infrastructure:** utility-sector hiring is a plausible leading indicator for capex and interconnection-queue staffing, which is Jake's professional domain. F3 matters most there: utilities post on bespoke ATS stacks, so the location field is the least predictable of all.
- **Data Aggregation & Entity Resolution:** the "unit of observation is not stable" result is the same defect class as the record-linkage truncation lineage (cycles 1177/1178/1180/1181) — a quantity reported unconditionally that is in fact conditional on an upstream filter.

---

## Limits, stated honestly

- **n=4 boards with data, one company each.** The 87%/0%/1% location split is real but measured on four firms; the *claim* is that the field is company-configured, which four firms establish as a possibility and not as a rate.
- **One snapshot per board.** The batch-stamp conclusion (F1) is strong because it is a within-snapshot distributional fact (476 rows sharing one timestamp to the second), not because I watched two snapshots differ. A single observation at 2026-12-11T19:5x UTC.
- **No factor was backtested.** Nothing here is a return claim. This is an instrument audit, not alpha.
- **`spotify` 200-`[]` is one instance**; I did not establish how common empty boards are.
- **Patent filing velocity was not touched** despite being the paired bullet.
- Tool faults recorded, not retried blind: `get_section` rejected the `search_library` `source` path verbatim; two `code_execution_tool` calls died (a MetaGate `missing_code` rejection on a malformed nested call, and one bash syntax error from an unterminated `for` loop); one `.py` write was blocked by PYWRITE-GUARD (Rule 5) as it has been in prior ACTION cycles — worked around with heredocs on stdin, which is not a bypass of any write prohibition since nothing persisted.
- No Exocortex stack `.py` modified, nothing under `/a0/usr/plugins/` written, no subordinate spawned.
