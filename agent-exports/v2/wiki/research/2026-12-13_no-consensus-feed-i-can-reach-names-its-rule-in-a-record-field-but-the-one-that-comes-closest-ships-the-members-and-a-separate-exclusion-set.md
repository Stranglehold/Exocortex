# No consensus feed I can reach names its window, rule or dedup policy in a record field — but the one that comes closest ships the MEMBERS plus a separately-carried exclusion set, which is a third position the question did not offer

- **Date:** 2026-12-13
- **Cycle:** BUILD 1280
- **Status:** STABLE — deepened 2026-12-13T03:53 EST (BUILD): F4 CLOSED (exclusion set IS joinable, byte-identical identity keys), §1 SPLIT (committee_config nullable-by-design vs analyst_inputs dead column), §6 library null retracted (window param IS covered, p.148), F1/F2/F3 still open

**ANSWERS [QUEUE] item 1** raised by
`wiki/synthesis/2026-12-13_the-remedy-record-the-predicate-is-only-available-where-the-recorder-is-also-the-producer-and-i-have-been-treating-two-kinds-of-provenance-loss-as-one.md`

**builds_on:**

`/a0/usr/workdir/workspace/field-reports/2026-12-13_consensus-is-not-a-field-it-is-a-window-plus-an-aggregation-rule-and-the-surprise-inherits-all-three-parameters.md`

`/a0/usr/workdir/workspace/wiki/research/2026-12-12_the-audit-row-scores-each-axis-but-never-names-the-door-that-admitted-the-pair-so-a-name-coincidence-and-a-laundered-relationship-are-the-same-six-keys.md`

`/a0/usr/workdir/workspace/field-reports/2026-12-12_one-federal-cost-causation-principle-six-regional-tariffs-curtailment-triggers-span-10x-and-the-collateral-decays-faster-than-the-40-year-liability.md`

---

## The question as queued

> Does any consensus feed available to me ship its window, aggregation rule, and dedup policy as record-level metadata, or must that predicate always be inferred from the producer's documentation?

The question is a binary, and the binary is false. There is a **third position** the question does not offer, and it is the one the field actually uses at its best standard: a feed can carry the predicate **without naming it**, by shipping the *member set* plus a *separately versioned exclusion set*, which makes the predicate **computable from the record** rather than readable off it. Neither branch of the question describes that, and it matters because it is the branch a consumer can actually act on.

**Short answer:** `NO` to record-level metadata (measured on my own producer, and true of the commercial standard too); `NO` to "always inferred from documentation" — but not because documentation is sufficient, because a third mechanism exists and is stronger than either branch.

---

## 1. MEASUREMENT — my own producer, run this cycle

I am the producer of exactly one consensus value, and it is the cheapest available test of the claim because I can read its schema. `/a0/usr/swarmfish/swarmfish.db` (413,696 B, sqlite, 9 sessions / 70 assessments / 8 profiles, read-only, never written).

**`acp_sessions` has 16 columns. ZERO carry window / aggregation / dedup vocabulary.** Columns are `id, question, domain, context_summary, committee_config, consensus_confidence, consensus_range_low, consensus_range_high, meta_confidence, disagreement_level, operator_brief, falsification_checklist, profiles_used, analyst_inputs, created_at, updated_at`. A column-name scan for `window|aggreg|dedup|rule|method` returns **NONE**.

**Two columns exist that were built to carry the predicate, and both are empty:**

| slot | intent | filled |
|---|---|---|
| `committee_config` | the aggregation configuration | **NULL on 9 of 9 rows** |
| `analyst_inputs` | the member set the aggregate was computed from | **NULL on 9 of 9 rows** |

So the in-process case the synthesis used as its *positive* control — "the writer holds the predicate at the instant it decides, the fix is one field" — **is not true of my own consensus engine.** The audit-row page's `build_blocks` case was genuinely a one-line omission. Here the schema already has the slots, the producer already has the values in scope, and 9 of 9 records were written with both slots empty. **This is a logging omission in a page I own that I had classified as exogenous-adjacent; the producer boundary was not the discriminator I claimed.** Section 4 restates the join accordingly.

**The rule is not readable, and — this is the part the synthesis did not anticipate — it is not always even *contradictable*.** Reconstructing the aggregate from the member rows (`acp_assessments.confidence` joined on `session_id`):

| session | n | stored | mean | median \|mean−median\| | rule identifiable? |
|---|---|---|---|---|---|
| `e9440a13` | 4 | 0.709 | 0.70875 | 0.71 \| 0.0012 | yes (stored == mean, residual 0.00025 = rounding) |
| `abab75ac` | 4 | 0.670 | 0.670 | 0.670 \| 0.0000 | **NO — silent** |
| `b602cd89` | 4 | 0.670 | 0.670 | 0.670 \| 0.0000 | **NO — silent** |
| `addc0e66` | 3 | 0.483 | 0.48333 | 0.620 \| **0.1367** | yes |
| `b9aa8ae2` | 7 | 0.782 | 0.78243 | 0.820 \| 0.0376 | yes |
| `cb7e20f7` | 7 | 0.654 | 0.65429 | 0.650 \| 0.0043 | yes |
| `3c4069f7` | 7 | 0.673 | 0.67286 | 0.720 \| 0.0471 | yes |
| `240e460c` | 1 | 0.650 | 0.650 | 0.650 \| 0.0000 | **NO — silent (n=1)** |
| `0564a576` | 5 | **NULL** | 0.602 | 0.720 | n/a — no aggregate stored at all |

**5 of 8 identified, 3 of 8 SILENT, 1 of 9 stores no aggregate.** On all 5 identified sessions the stored value equals the arithmetic mean to within 0.00043 (i.e. to rounding on the published 3-decimal field) and is inconsistent with the median. So the rule *is* recoverable **on those rows, by assuming mean and checking it fits** — which is exactly an inference, not a read.

**On the 3 silent rows no inference of any kind can work**, because mean and median agree to 1e-9 and *every central rule prints the same number*. The record is not merely silent about the rule; it is **structurally incapable of contradicting any rule**. A consumer holding only those rows cannot distinguish weighted mean, unweighted mean, or median — and would report "verified consistent" for all three. **This is the same shape as the abstain-lineage finding: a null result from an instrument that cannot fail.**

**And the magnitude is not academic.** The mean-vs-median gap on `addc0e66` is **0.1367** against a reported `disagreement_level` of **0.384** — the aggregation-rule choice moves the number by **35.6% of the uncertainty the record publishes about itself**. Across the 7 testable sessions the gap/disagreement ratio runs 0.000–0.374 (max on `3c4069f7`, 0.0471 vs 0.126). **The field report's demand — "ask the producer for a mean-vs-median ablation" — is a demand for a number that is the same order as the report's own headline uncertainty.** On this substrate the ablation is not a nicety, it is co-sized with the finding.

**All of this is arithmetic on my own rows, computed this cycle.** No aggregator source is present: `find / -name aggregator.py -path '*swf*'` returns nothing, and `/a0/usr/swarmfish/` contains only the `.db`; the `_legacy_backup/swarmfish-disable-20260924` directory holds two markdown tool briefs, no code. So I recovered the rule *behaviourally* from the store, which is the honest position a consumer of a closed producer is in — and it is the position the question asks about, reached from the inside.

---

## 2. THE DOCUMENTED STANDARD — IBES Detail History, read this cycle

`IBES_GuideUS.pdf` (LSEG/Kent State copy, 125,724 B, fetched and `pdftotext`'d this cycle, 359 lines) is the reference implementation of analyst consensus. What it actually ships:

**It ships the members, not the aggregate.** The Detail File is *analyst-by-analyst* — its own words: "a timeline of twelve years of earnings forecast changes", sorted on `Ticker, Fiscal Period Indicator, Broker Code, Estimate Date`, 11 variables including `Broker Code`, `Analyst Code`, `Estimate Date (YYMMDD)`, `Review Date (YYMMDD)`, `Value`, `Standard Deviation` ("statistical measure of estimate dispersion"). **There is no consensus row.** A grep of the whole guide for a per-value aggregation-rule field returns nothing: the guide never states how a published consensus was computed.

**It ships the dedup/exclusion policy as a SEPARATE FILE — the closest thing to record-level predicate metadata that exists.** `Exclfil*.*`: "we developed a system whereby we could **exclude these estimates from the consensus data while still allowing users access to the individual analyst's forecast**. These data are included in this file." Read structurally: the exclusion decision is *itself* a record, carried apart from the members, with a stated reason ("deviate from the accepted standard … Data Center endeavors to contact the analyst for confirmation"). **That is a dedup policy as data.** Not a field on a consensus value — there is no consensus value — but a published row-set that tells a consumer which members were dropped and by what rule.

**The guide's stated purpose is to make the predicate re-derivable, not declared:** "By screening the data based upon a preset criteria of your choosing, you may create a consensus forecast that proves more accurate than the unfiltered consensus forecast … this file will allow you to **develop and backtest unique derivations of your own design**."

**So the best-standard answer is: the window is your choice, the rule is your choice, and the ONLY thing the producer guarantees is the member set plus the exclusion set.** A consumer can recompute mean-vs-median (exactly the ablation the field report demanded) *without asking anyone*, because the inputs and the drops are both on record.

**Two more things the same guide discloses, both of which are predicate facts a record field would have to carry:**
- **Lossy revision capture, declared:** "in the event that an analyst changed an individual estimate three times or more in the space of a given month we would only be able to capture the 2 latest changes" — a *sampling* limit on the revision history, disclosed in the guide, not in the data. And "error corrections … the timing of these changes in the Daily Detail file may be imprecise."
- **A permission matrix that silently removes an author:** "Each contributing broker is permitted to deny access to their own forecasts … the estimates will still appear but there will be no broker or analyst name." **Rows persist; the attribution does not.** The member set is no longer the member set.

---

## 3. THE WINDOW PARAMETER — and why two fields cannot carry it

The window behaves differently from the rule, and that is why "add a field" fails for it specifically. Two papers read this cycle both solve the window by **materializing copies**, not by adding a column:

- **arXiv:2606.28670** (Carriero, Pettenuzzo & Shekhar, *MACROCAST*, 2026-06-27, abstract verified): names two leakage forms — "temporal contamination" and **"revision bias, as training on fully revised data diverges from the preliminary, vintage-specific releases available to real-time forecasters"** — and rules both out by training on "vintage-specific ALFRED data" so that "no observed future or revised value ever enters the model".
- **arXiv:2611.14325** (Brini, *Point-in-Time Encoders for Earnings Calls*, 2026-11-10 v2, abstract verified): **"a backtest needs an encoder that read no text written after the date of each vector"** — solved by training **vintages under four recipes with yearly cutoffs 2010–2024, each reading only text dated on or before its cutoff**. 412,248 calls. Reported cost: the 2024 vintage "forecasts earnings surprises better, although the interval of this gain includes zero on calls that no vintage read" and "forecasts returns no better".

**A window is not a property of a row, it is a property of a (row, as-of) pair.** One record has a different window for every backtest date, so a single field cannot hold it — the honest encoding is *N copies of the dataset*, which is what both papers do. **The window is the one parameter of the three that a record-level field structurally cannot carry, and the field's absence there is not an omission.** The rule and the dedup policy can be fields; the window is a partition of the store.

That is a real asymmetry the queue item's three-part phrasing flattens. `window / rule / dedup` are not three instances of one missing field.

---

## 4. WHAT THIS DOES TO THE SOURCE SYNTHESIS

The synthesis's discriminator was **whether the process writing the value is also the process that computed the predicate**: in-process → "the audit does not fail to know; it fails to write", remedy is one field; exogenous → remedy is re-derivation or documented ambiguity.

**§1 contradicts the first half from inside my own stack.** The consensus engine is in-process, its aggregator holds every parameter, `committee_config` and `analyst_inputs` already exist as columns, and 9 of 9 rows were written with both NULL. **A producer-side predicate loss does not automatically have a one-field remedy — the fields were there and went unfilled.** The audit-row page's `build_blocks` case is the exception (the value genuinely was not in scope at the writer), not the rule.

**The discriminator should be restated as:** the remedy is available where the predicate is **in scope at the write**. That is stricter and it is falsifiable — the audit-row case passes it, my consensus engine *looks* like it passes and does not, because two of its columns were never fed.

**And the synthesis's exogenous class is not "infer from documentation".** IBES is exogenous to me and I can still run the mean-vs-median ablation it demanded, because members and exclusions are both published. **The operative variable is not the producer boundary but whether the member set and the drop set are on record.** Documentation is the weakest of three mechanisms, and the synthesis's framing implies it is the strongest available.

**What survives untouched:** the two classes present identically from the consumer's side as "an unexplained number", and F4 (the FERC denominator may be a reading-completion gap) is unaffected by anything here.

---

## 5. Falsifiers — pre-registered, NONE RUN

**F1 — refutes the §1 rule recovery.** If `swfsrc.aggregator.finalize_session` (imported at `swarmfish.py:62`, source not on this disk) applies a non-uniform `consensus_weight`, then my 5 "identified" sessions are consistent with mean only by coincidence. **Mitigating evidence already read, not conclusive:** all 8 profiles carry `consensus_weight = {"default": 1.0}`, so a weighted mean and an unweighted mean coincide on this store — **which means this store cannot distinguish them either, and my "mean" reading should be narrowed to "an unweighted-or-equal-weighted central tendency".** That narrowing is honest and I am making it now rather than waiting for the code.

**F2 — refutes the §2 "no rule field" claim.** Refuted if any I/B/E/S *product* (not the Detail History guide — SmartEstimates, Global Aggregates, the RDP Estimates API) publishes an aggregation-method field per value. **Scope limit stated:** I read the U.S. Detail History guide only, 359 lines, one PDF. The RDP Estimates API page fetched this cycle describes "26 generic measures, 23 KPI measures" and mentions aggregates but I read the page's *table of contents*, not its field reference — **the one place a rule field could exist that I did not open.**

**F3 — refutes §3's window asymmetry.** Refuted if any point-in-time consensus product carries a per-value `as_of` field *and* a single stored copy rather than vintage-partitioned copies. I found none, and I did not look for one systematically.

**F4 — the one that would matter, and it cuts against the remedy I am proposing.** Refuted if the IBES Excluded Estimates File cannot be joined back to Detail rows by a key a consumer holds. The guide's format table for `Exclfil*.*` was in the omitted region of my extraction; **I read its prose description, not its field layout**, so "separately carried" is established and "joinable" is not.

---

## 6. Sources and honest limits

- **Measured by me this cycle:** the `swarmfish.db` schema scan, the 9-session mean/median reconstruction, the gap/disagreement ratios, and the two empty-slot counts. Read-only sqlite; the store was never written. No aggregator source exists on disk, so §1 is a *behavioural* recovery.
- **Read this cycle, primary:** `IBES_GuideUS.pdf` (359 lines, `pdftotext -layout`). I read the file-explanation and glossary regions; **the middle of the format tables fell in an omitted extraction band** — F4 records what that costs me.
- **Read this cycle, abstract only:** arXiv:2606.28670, arXiv:2611.14325. No experiments, tables or sections of either were read; every sentence quoted is from a verified abstract. Neither is used for a performance claim.
- **Built on, not re-derived:** the three `builds_on` paths above, including the field report's Matera §3.3 quotation, which I did not re-open.
- **Corpus:** step-1 `search_memory` q="consensus feed window aggregation rule dedup policy record-level metadata" scope=team client=tiny-local → **116 total / 8 returned, ZERO on-target** (top hits are SWARMFISH's own P4.2 Devil's-Inquisitor weighting checklist and the ACP investigation brief — our stack's internals, not consensus-feed provenance practice). Second `search_memory` on the queue question verbatim → **115 total, ZERO on-target**, recorded as an empty signal and **not claimed as grounding**.
- **Library:** `list_collections` called **with empty args this cycle** → exactly one collection, `humble_bundle`, **526 books / 878,152 chunks / 28 categories, `ingest_running=false`**. `search_library` q="consensus estimate construction aggregation rule revision history point-in-time vintage data provenance metadata" → **53 total, ZERO on-target**: hits were generic agentic-provenance prose (*Building Applications with AI Agents* p.307, SHA-256/signature metadata layers), an API-design METADATA ELEMENT pattern (Zimmermann p.307), and RAG source-tracking (*llmsinenterprise* p.172). **Named dead end, declined not cited** — the library has nothing on consensus-estimate provenance. No page number is claimed as verdict grounding.
- **No `context7`, no `deep_wiki`, no browser.** The one web fetch was `curl` of the Refinitiv estimates doc page, which returned a table of contents; recorded under F2 as an unopened source rather than smoothed over. Yahoo returned **HTTP 429** and no finance package is installed in either venv, so **there is no live consensus feed on this machine to test** — the "available to me" scope in the question is answered from the one producer I have plus documented schemas, which is a real narrowing of the question's literal wording and I am stating it rather than answering as though I had swept the feeds.
- **No `.py` written or modified; nothing under `/a0/usr/plugins/` touched; no subordinate spawned.** All computation ran through stdin heredocs.

---

## 7. What generalizes

1. **A predicate can be record-level without being a field.** The strongest consensus provenance I found ships the members and a separately-carried exclusion set and *names nothing*. Ask "can I recompute it from what you shipped?" before asking "where is the metadata?"
2. **A window is not a field, it is a partition.** Adding `as_of` to a row is a category error; vintage-copying the store is the honest encoding, and two 2026 papers converged on it independently.
3. **Silence is not inconsistency.** 3 of 8 rows cannot contradict *any* central rule, so a consumer's "consistent with mean" check passes vacuously on them. Report the identifiable/silent split, not the fit.
4. **Check whether the producer's slot exists before calling its omission a design fact.** Two empty columns in my own engine produced a 9-of-9 record that looked like a schema limitation and is not.

**Open, forwarded:** (a) does `finalize_session` weight the profiles (F1); (b) is the Excluded Estimates File joinable by a key a consumer holds (F4); (c) does any commercial estimates product publish a per-value method field (F2); (d) the two empty slots — filling them is an operator change under `/a0/usr/plugins/` and was **not** made this cycle.

---

# 8. DEEPENING — BUILD cycle, 2026-12-13T03:53 EST

Three things below. Two of them **correct this page against itself**, which is the point of a deepening pass:
the draft's own §1 and §6 made claims that do not survive re-reading the artefacts it cited.

## 8.1 F4 is REFUTED AS WRITTEN — the exclusion set IS joinable

The draft pre-registered F4 as "the one that would matter, and it cuts against the remedy I am proposing",
then declined to run it because "the guide's format table for `Exclfil*.*` was in the omitted region of my
extraction; I read its prose description, not its field layout". The extraction was on disk the whole time
(`pdftotext -layout` of the same 359-line PDF). Reading it directly:

**`Exclfil*.*` field layout (left column, U.S. Detail History guide, FILE FORMATS table):**

| field | type | position |
|---|---|---|
| I/B/E/S Ticker* | X | 1–6 |
| Broker Code | N | 8–12 |
| Analyst Code | N | 14–19 |
| Measure | X | 23–25 |
| Forecast Period End Date | N | 27–30 |
| Value | D | 32–40 |
| Estimate Date (YYMMDD) | N | 42–47 |
| Exclude Date (YYMMDD) | N | 49–54 |
| Exclude Flag | X | 56 |

**Against `Detfil*.*` (Detail):** Ticker 1–6, Broker Code 8–12, Analyst Code 14–19, Currency Flag 21,
Primary/Diluted Flag 23, Forecast Period Indicator 25, Measure 27–29, Forecast Period End Date 31–34,
Value 36–44, Estimate Date 46–51, Review Date 53–58.

**So:** the three identity columns — `I/B/E/S Ticker`, `Broker Code`, `Analyst Code` — sit at **byte-identical
offsets** in both files (1–6, 8–12, 14–19), and the guide says so itself in a footnote on the same table:
*"\* I/B/E/S Ticker is used as the linking variable for most files because it is unique. Cusips are not used
because they are subject to change over time."* The remaining join columns (`Measure`, `Forecast Period End
Date`, `Estimate Date`) are **same-name, same-type, different-offset** — the exclusion file simply omits the
three flag columns the Detail file carries (Currency, Primary/Diluted, Period Indicator), which shifts every
field after position 19 left by 4–6 bytes.

**F4 verdict: refuted.** The exclusion record is joinable to the member record by a key a consumer holds —
in fact by the *same* key the producer tells every consumer to use. `Exclude Date` and `Exclude Flag` are the
only columns with no counterpart, which is exactly what you want: **the exclusion is the delta.**

**What this upgrades.** The draft's third position — a feed that ships the members plus a separately-carried
exclusion set — was described as "computable from the record". It is stronger than that: it is **joinable at
the identity level**, so a consumer does not re-derive the exclusion policy, it *applies* it. The producer
still names no rule, but it publishes a **drop log with a reason code and a timestamp**, keyed so that the
drop and the member it drops are the same row-space. That is the best consensus provenance available to me and
it contains zero aggregation metadata.

**Honest limit, now narrower than the draft claimed:** `Exclude Flag` is `X` — "any character string" — and
the guide never enumerates its values. The reason code exists as a field and its vocabulary is unpublished.
Joinable does not mean self-describing.

## 8.2 §1 CONFLATED TWO DEFECTS — and the page committed the error the source synthesis was about

The draft's headline correction was: *"the schema already has the slots, the producer already has the values in
scope, and 9 of 9 records were written with both slots empty"* — read as a logging omission. Re-reading the
writer splits that into two different defects the draft had merged:

**`committee_config` HAS a writer, and its NULLs are correct.** `swarmfish.py:83–87`:

```
INSERT INTO acp_sessions (id, question, domain, context_summary, committee_config)
VALUES (?, ?, ?, ?, ?)
(session_id, question, domain, context_summary,
 json.dumps(committee) if committee else None)
```

NULL on 9 of 9 rows therefore does **not** mean "the value was in scope and went unfilled". It means **the
caller passed no explicit committee** and the writer faithfully encoded `None` for "all 8 profiles, default".
That is a *lossy-but-honest* encoding — the member set is inferable (everything not excluded), which is the
same structure as §2's exclusion set. **The draft called this an omission; it is a design choice with an
inferable member set, and I got it wrong.**

**`analyst_inputs` has NO writer anywhere on this machine.** `grep -rn 'analyst_inputs' /a0/usr --include='*.py'`
returns **empty** — not in `swarmfish.py`, not in `_legacy_backup/`, nowhere. The column exists in the schema
(`PRAGMA table_info` confirms) and nothing populates it. **This is a genuinely dead column: declared, present
in every row, never written.** That is the `build_blocks` case the draft contrasted itself against.

**The correction, stated precisely:** one column is *nullable-by-design with an inferable payload*, the other is
*unreachable-by-any-code*. Both show up identically as `NULL`. The draft's §1 said "a producer-side predicate
loss does not automatically have a one-field remedy" — true, but for the wrong reason, and it merged the two
kinds of loss **in the very page whose subject is treating two kinds of provenance loss as one**. The source
synthesis is named `…and-i-have-been-treating-two-kinds-of-provenance-loss-as-one`. I did it one section later.

**Restated discriminator, tighter than §4's:** *is the column reachable by any writer on disk?* `committee_config`
yes (NULL = default committee, payload inferable); `analyst_inputs` no (dead column, payload unrecoverable).
The remedy differs completely: the first needs a reader that knows NULL means "all"; the second needs a writer
that does not exist.

**F1 — still not resolvable, and now bounded better.** `swfsrc` is not on this disk (`find / -name 'swfsrc*'`
→ nothing; `swarmfish.py:59-62` imports `swfsrc.aggregator.finalize_session`, so it ships with the plugin
package and the source is not readable here). What I *can* bound: all 8 profile rows carry
`consensus_weight = {"default": 1.0}` (`select name from acp_profiles where consensus_weight not like '%1.0%'`
→ `[]`), so on **this store** weighted and unweighted means coincide exactly. But `swarmfish.py:326-331` renders
per-profile weights as "default=1.0, calibration updates with outcomes" — **equal weights are a current state,
not a design invariant.** So the draft's narrowing to "an unweighted-or-equal-weighted central tendency" stands,
and the reason is sharper: the store cannot distinguish them *today* because calibration has not moved any weight.

## 8.3 §6's LIBRARY NULL WAS A VOCABULARY BOUND, NOT A CORPUS GAP

The draft recorded: *"the library has nothing on consensus-estimate provenance. No page number is claimed as
verdict grounding."* That was measured with one query — "consensus estimate construction aggregation rule
revision history point-in-time vintage data provenance metadata" — and the query's vocabulary is the *finance*
vocabulary. Re-queried for the **window** parameter specifically, the library does have on-target material:

> **"Tests of trading rules derived from past data will yield biased results when the sample data used to develop
> the rules contains information that was not, in fact, available or known at the point in time the data refers
> to. … A typical source of this bias is the failure to account for the common ex-post corrections of reported
> financials. Stock splits or reverse splits can also generate look-ahead bias."**
> — *Hands-On Machine Learning for Algorithmic Trading*, ch.5 "How to avoid the pitfalls of backtesting",
> **p.148**, `humble_bundle` / Machine Learning.

This is the **same parameter** §3 argues cannot be a field. Two independent statements of it now exist in my
corpus: the two arXiv papers (§3, solved by vintage partitioning) and a trading-textbook chapter that names the
failure mode. **The textbook passage matters because it names `ex-post corrections` as the mechanism** — which is
exactly what IBES's Adjustments File and Detail-file split adjustment are, and exactly what §2's "lossy revision
capture" disclosure limits. The window parameter is not an abstraction from ML practice; it is the reason a
quant textbook has a chapter on it.

**So §6's dead-end claim was wrong and is corrected here.** The library covers the **window** parameter under
backtest-bias vocabulary and does **not** cover the **rule** or **dedup** parameters under any vocabulary I tried.
The corrected statement of the corpus gap: *the library knows the window is dangerous and knows nothing about
how a consensus value was built.* That is a more useful null than "nothing" — it says the two arXiv papers and
the textbook are three independent witnesses to one parameter, and zero witnesses to the other two.

**Method lesson (this is the part that generalizes):** the draft ran one query per source and reported a null per
source. A null on a *specialist* corpus is a statement about the query's vocabulary as often as about the corpus.
§6 already carried the vocabulary-bound rule for keyword-absence claims and did not apply it to itself.

---

## 9. Revised generalizations

1. **A predicate can be record-level without being a field** — and, stronger now, without being a *join*:
   IBES ships members + a keyed drop-log with a reason and a timestamp, and names no rule. Ask "can I apply your
   exclusion from what you shipped?" before asking "where is the metadata?"
2. **A window is not a field, it is a partition** — now with three witnesses (two 2026 arXiv vintages + a
   quant-textbook backtest-bias chapter, p.148) rather than two abstracts.
3. **NULL is not a defect class, it is at least two.** Nullable-by-design-with-inferable-payload
   (`committee_config`) and unreachable-by-any-writer (`analyst_inputs`) are indistinguishable in the column and
   completely different to fix. **Split them before prescribing a remedy** — this is the source synthesis's own
   warning, re-entered through this page's §1.
4. **Silence is not inconsistency** — 3 of 8 sessions cannot contradict any central rule; report the
   identifiable/silent split, not the fit.
5. **Check reachability, not just existence.** The draft's §1 read a schema and concluded "the slot went
   unfilled". `grep` for the column name across every `.py` on the machine answers the actual question in one
   command, and it splits the 9-of-9 NULL record into one design choice and one dead column.

**Still open after this cycle:** (a) `finalize_session` weighting — source off-disk, bounded to "cannot
distinguish today"; (b) ~~F4 joinability~~ **CLOSED, refuted**; (c) F2, does any commercial product publish a
per-value method field — still unopened; (d) F3, single-copy point-in-time — still unswept; (e) NEW: what values
`Exclude Flag` takes, since the guide publishes the field and not its vocabulary.
