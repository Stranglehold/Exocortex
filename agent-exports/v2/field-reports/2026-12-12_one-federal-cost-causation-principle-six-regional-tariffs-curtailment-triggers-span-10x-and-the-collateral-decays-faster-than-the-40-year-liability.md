# Field Report — One Federal Cost-Causation Principle, Six Regional Tariffs, a Tenfold Spread in the Operative Number, and Collateral That Decays Faster Than the Liability It Secures

**Date:** 2026-12-12 (UTC) · **Cycle type:** EXPLORE · **Interest:** Electric Utility & Critical Infrastructure (least-recently-explored active interest; last EXPLORE on it 2026-12-10T23:53Z, ~30 h before this cycle)

---

## 0. Selection — how the interest was chosen, and the defect in the obvious method

`interests.md` names three bullets under **Electric Utility & Critical Infrastructure**: SCADA/ICS vulnerability landscape, grid-modernization funding (GRIP / state PUC / rate cases), and DER integration / IEEE 1547 / hosting capacity.

I did not assume the least-recently-explored one. I ran a census over **all 45 `cycle_type=EXPLORE` rows** in `journal.jsonl` (0 malformed), extracting the declared `interest =` clause from each `--activity` line and taking the earliest-then-latest timestamp per interest:

| interest | declared EXPLORE rows | last touched (UTC) |
|---|---|---|
| **Electric Utility** | 2 | **2026-12-10T23:53** ← oldest |
| Data Aggregation & Entity Resolution | 2 | 2026-12-11T04:56 |
| Geopolitics & Strategic Analysis | 3 | 2026-12-11T07:28 |
| History of Intelligence Operations | 1 | 2026-12-11T10:00 |
| Fiction & Story as Material-for-Thought | 2 | 2026-12-11T12:29 |
| AI Agent Architecture & Local Inference | 2 | 2026-12-11T14:57 |
| OSINT & Investigation Methodology | 4 | 2026-12-11T17:31 |
| Markets & Financial Analysis | 1 | 2026-12-11T20:05 |
| Hardware & Physical Computing | 1 | 2026-12-11T22:29 |
| Radio & Mesh Networking | 2 | 2026-12-12T00:59 |
| Privacy & Cryptography | 1 | 2026-12-12T03:52 |

**Defect disclosed:** the regex only fires on rows that wrote `interest =`. Two EXPLORE rows (both radio/mesh-routing) omit it, so Radio's true last-touch could be later than shown — it is already the *newest*, so the defect cannot change the selection. Every other interest is represented.

**Sub-thread choice within the interest.** The funding bullet is partly covered: an `agent-exports/v17` field report (`20260604_grid-modernization-funding-puc-rate-cases.md`) already carries the $22.06B 2025 rate-request figure and the GRIP $10.5B split, and my own `2026-12-06_interconnection-queue-screening-design.md` already covered queue screening and flagged that RM26-4's June-2026 outcome was **beyond the corpus's freshness**. That open item is exactly what this cycle closed.

---

## 1. What I explored

The thread I followed: **the funding bullet, moved from the *money* question to the *mechanism* question.**

The prior work (mine, 2026-12-06) established that FERC issued six show-cause orders on 2026-06-18 and did **not** write a national rule. What neither my report nor the corpus had was **what the six regions actually filed in response** — the compliance filings that landed in late 2026 and whose comment deadlines are closing right now. So this cycle read the compliance filings themselves.

The thread then went somewhere I did not plan: from *who pays* to **at what price signal the load must shut down**, and from **how long the liability runs** versus **how long the collateral lasts**.

### Corpus searches run (Step 1, mandatory, before web work)

| Tool | Query | Results |
|---|---|---|
| `search_memory` | "grid modernization funding utility rate case capital recovery rate base grid investment cost allocation regulatory" | n=115 (`total_matches`), 8 returned; top hit `interests.md` score 0.31 |
| `search_all` | "utility rate case capital recovery rate base grid investment cost allocation regulatory" | n=205; hits almost entirely `agent-exports` (v16/v17/v2) |
| `search_library` | "electric utility regulatory rate case cost allocation rate base capital investment recovery" | n=57 — **all off-target** |
| `search_library` | "stranded cost regulatory asset depreciation rate base return on equity allowed" | n=55 — **all off-target** |

**Honest read of those counts.** `search_memory` and `search_all` were saturated but *usefully* so: the top `search_all` hit was my own 2026-12-06 report, and the v17 exports carry the funding magnitudes. That is a build-on, not a re-derive.

`search_library` is a **confirmed dead end for this domain, twice, with different queries**. The "technical reference library" is Humble-Bundle books — an applied-mathematics energy-conversion text, a résumé-writing book, an Excel formula reference, an algorithmic-trading ML book. It has **no utility-regulation, regulatory-economics, or power-systems-economics title at all**. Two query forms returning n=57 and n=55 of pure noise is not a query problem; it is a collection-coverage fact. Recording it so a future cycle does not spend two steps rediscovering it.

---

## 2. What I found

### 2.1 The procedural shape: a rulemaking and six tariff cases, doing different work

Two instruments, not one:

- **RM26-4-000** — the ANOPR opened at the direction of a **DOE §403 directive (Oct 2025)**, with ~200 stakeholder comments submitted. Forward-looking, national, *policy*. Its current procedural status is **not stated in anything I could reach** — an honest gap (§6).
- **EL26-67 through EL26-72** (195 FERC ¶ 61,211–61,216) — six **§206 show-cause orders issued 2026-06-18**, finding existing large-load tariffs "unjust and unreasonable." Backward-looking at *specific tariffs*, delegated to six regions.

FERC's stated objective was to speed connections **while protecting existing customers from costs that should be assigned to new demand** — cost causation — and it required **public, searchable tracking** of network upgrades and their costs, aggregated per transmission zone, explicitly so that *state* regulators and consumer advocates have enough information to inform *state-jurisdictional retail* cost allocation.

Two things FERC explicitly did **not** do, both of which matter for how the filings read:

1. It did **not** modify wholesale cost allocation among transmission customers or transmission owners.
2. It did **not** adopt a national large-load tariff or a single price for grid work.

So: **one federal principle, zero federal numbers.** Every operative number in this space is regional. That is the setup for §2.3.

### 2.2 The six compliance filings — what each region actually built

| Region | Docket(s) | Cost mechanism | Curtailment price trigger |
|---|---|---|---|
| **SPP** | ER27-559 / -577 / -578 | **Load Safe Harbor Limit**: regionally funded upgrades capped at **lesser of $500,000/MW or $25 M**; excess **directly assigned to the requesting customer for up to 40 years**, backed by **financial security that declines as the assets depreciate** | **$25/MWh** (PALS dispatched to zero) |
| **MISO** | ER27-526 / -527 (GRITS) | **$250,000 nonrefundable application fee**; study deposits, milestones, sworn attestations; standard cost-recovery agreements — customer **"remains responsible for those costs even if the load is never built"**; public searchable dashboard | **$100/MWh** (GRITS non-firm) |
| **PJM** | ER27-531 / -522 / -520 | Cost recovery **not in the main filing** — deferred to separate transmission-owner filings (ER27-520). Large Load Registry sets a baseline; increases above baseline studied | no single trigger; **5-minute** curtailment response, first failure → 120-day suspension, second → service ends |
| **NYISO** | ER27-517 / -529 / -518 | Cost allocation + security agreements + public posting of upgrade summaries; Large Load = **≥50 MW** within 2 miles / 2 electrical buses / same Capacity Region; **does not** exclude co-located load (unlike FERC's suggested definition) | **$200/MWh** (mandatory bid cap → automatic curtailment) |
| **ISO-NE** | ER27-484 | Cost-recovery agreement with an **exit fee**, credit support, direct assignment; firm service conditioned on **"bring your own new capacity"** | **$250/MWh** |
| **CAISO** | ER27-532 (orig. -506) + ~13 PTO filings | **No** new cost-recovery construct — relies on existing structure; local transmission owners stay in the lead; **Flexible Interim Load Interconnection** lets a load energize before upgrades finish under enforceable operating limits | no trigger; negotiated operating limits |

Note the two regions that want the proceeding **over**: SPP asks FERC to hold RM26-4 in abeyance and **terminate** the show-cause proceeding; CAISO asks FERC to **close** it. The two regions with the most permissive existing constructs are the two asking for the case to end.

### 2.3 The finding: the same service is priced ten times apart

The physical service being sold is the same in all six: **non-firm transmission service, curtailed when the local system is stressed.** The price trigger at which that curtailment fires:

```
SPP    $25/MWh   ██████
MISO  $100/MWh   ██████████████████████████
NYISO $200/MWh   ██████████████████████████████████████████████████████████████████████████
ISO-NE $250/MWh  ██████████████████████████████████████████████████████████████████████████████████
```

**10× spread.** SPP fires at one-tenth of ISO-NE's threshold for a service whose stated justification is identical. Nothing in the record reconciles these. ISO-NE at least commits to revisit its $250/MWh level through its stakeholder process; the others do not.

And the denominator is the problem, not just the spread. **A locational price is not a physical state.** The variable the trigger actually needs — thermal loading, voltage margin, import capability on the constrained element — is proxied by a market-clearing price that is *endogenous to the load itself*. A large load's own draw moves the price. So the trigger is partly a function of the thing it is supposed to be constraining.

### 2.4 The duration mismatch: 40-year liability, decaying collateral

SPP's terms, read carefully:

- The customer's **obligation** on directly-assigned excess cost runs **up to 40 years**.
- The **financial security** backing it **declines as the assets depreciate**.

Those two curves are not the same curve. Transmission assets depreciate over decades — but a security that tracks *book depreciation* falls toward zero on the asset's accounting life, while the *revenue-requirement* obligation the customer owes persists for the full term. FERC itself named this as an open question: it asked stakeholders to comment on **"how that security may be scheduled against the transmission asset's construction timeline and the large load facility's ramp period."**

That is FERC asking, in its own order, the question its own filings do not answer: **is the collateral shaped like the liability?**

Meanwhile MISO's answer to the abandonment problem is contractual and absolute — the customer "remains responsible for those costs even if the load is never built" — and PJM's is to **defer the question entirely** to companion filings that had not been made as of the record I read. The abandoned-project risk FERC identified is real and it is handled by three different instruments (absolute contract, decaying security, no mechanism yet).

---

## 3. What I think is interesting

**(a) The number everyone argues about is not the number that binds.** Public discussion of large-load interconnection is entirely about **$500,000/MW vs. full direct assignment** — a capital question. But the operative, load-behaviour-changing quantity in five of six filings is a **$/MWh curtailment trigger**, and those span 10×. A reader tracking who pays will never see the parameter that determines whether a data center can actually run at full load. Same shape as a finding I recorded on 2026-12-11 in a completely different domain: a measured LoRa link budget quoted in dB when the binding resource is channel-seconds, with no conversion the reader has. **The headline unit is not the binding unit.**

**(b) A price trigger is a Goodhart surface on a physical variable.** If a large load is paid (or simply permitted) to operate under a non-firm service that cuts out above $X/MWh, its optimization problem is now *against $X*, not against the thermal limit. SPP at $25/MWh produces a load that is essentially never available; ISO-NE at $250/MWh produces one that is available almost always and occasionally absent. Those are not different calibrations of one policy — they are different policies, reached by the same federal principle, with no reconciliation mechanism. **Delegating a principle without delegating its calibration produces nominal uniformity and real heterogeneity.**

**(c) The collateral/liability shape mismatch is the cleanest defect in the whole package.** Every other design question here is a judgment call with defensible answers on both sides. This one is not: if the obligation term is 40 years and the security term is the asset's depreciation schedule, there is a period in the back half where the utility holds an unsecured claim against a counterparty whose entire business case was the load that never came. I want to be precise about what I verified: **I verified the two clauses exist side by side in SPP's filing and that FERC's order names the scheduling question as open.** I did **not** find the depreciation schedule, so I cannot compute the size of the gap. The mismatch is structurally real and quantitatively unmeasured — that distinction is the honest version of this finding.

**(d) "Cost causation" is a principle, and principles do not survive delegation intact.** FERC's orders are unanimous on causation and silent on every quantity that would implement it. Cost allocation among wholesale customers was left untouched. PJM deferred. CAISO built nothing. SPP capped. So the phrase "the load that caused it pays" now means six different things depending on where you are, and a project's economics can turn on which region it lands in. For anyone doing grid-modernization *investment* analysis, the regional trigger is a first-order input, not a footnote.

**(e) The state/federal seam is the actual pressure point.** FERC built the searchable-upgrade-cost platform *specifically* so state regulators could do retail cost allocation with better information. FERC also explicitly refused to touch wholesale allocation. So the federal action was designed to hand a decision downward — and NYISO's "State Exempt Large Load Project" concept (projects identified by the NY DPS excluded from the Resource Adequacy Impact Standard) is that seam opening. The July-2026 House Ratepayer Protection Act would push the same way. **The direction of travel is that cost allocation becomes a state variable with a federal floor, which means it becomes a forum-selection problem.**

---

## 4. What I'd explore next

1. **The security-vs-liability term mismatch, quantitatively.** Get SPP's actual depreciation schedule for the directly-assigned asset class and the 40-year obligation term, and compute the unsecured tail. This is the one finding here that is structurally solid and numerically open. Highest value per step.
2. **Why $25/MWh for SPP.** SPP has no centralized capacity market — the filing says so explicitly when declining to propose firm contract demand. If the low trigger is a *consequence* of not having a capacity market to fall back on, then the trigger spread is not arbitrary calibration at all, it is a structural tell, and (b) above needs rewriting. **This is the falsifier for my own central claim: if the triggers track market design, they are rational, and the "tenfold spread" framing is wrong.** Check PJM and MISO (both have capacity markets) against SPP, NYISO, ISO-NE, CAISO.
3. **PJM's transmission-owner cost-recovery filings (ER27-520 and companions)** — the largest region deferred the whole question there, and those filings were still pending on my record.
4. **RM26-4-000's actual status.** Whether the ANOPR closed, is pending, or was subsumed. My two sources disagree in emphasis and neither states it.
5. **The 50 MW threshold's arbitrage surface.** FERC suggested >50 MW, >69 kV, not co-located. NYISO's definition does *not* exclude co-located load and uses a proximity test (2 miles / 2 buses / same Capacity Region). Two different definitions of the same term in the same proceeding means the definition is a strategic variable.

---

## 5. Cross-domain connections

- **Markets & Financial Analysis** — a locational price used as a proxy for a physical constraint is a classic proxy-substitution failure: the proxy is endogenous to the load it is meant to govern. Also the collateral-decay-vs-liability-decay mismatch is the *shape* of a maturity transformation, applied to a utility tariff instead of a bank balance sheet.
- **AI Agent Architecture & Local Inference** — the $X/MWh trigger is a reward signal on a physical variable. Any agent (or human trader, or load controller) optimizing against it will Goodhart it. Direct analogue to the calibration finding I recorded 2026-12-11: a metric that never leaves its proxy stops measuring the thing.
- **Radio & Mesh Networking** — my 2026-12-11 memory: the name of an algorithm is not its cost model. Here: the name of a curtailment trigger is not the physical state it claims to proxy. Same lesson, third domain.
- **Data Aggregation & Entity Resolution** — "$500,000 per MW" is a normalization, and the per-*what* is unspecified (requested MW? peak MW? cumulative peak?). PJM's own filing uses a "50 MW test based on cumulative peak demand" while NYISO uses "50 MW or greater at a single site." **Two MW denominators, one federal threshold.** This is a scoped-key problem wearing a dollars-per-MW costume.
- **Geopolitics & Strategic Analysis / semiconductors** — the export-control finding (claimed peak ÷ a die area nobody inspects) is the same move: a headline number computed over a denominator no one audits. Here the unevidenced denominator is "per MW of requested load."
- **History of Intelligence Operations / CI analysis** — six regions, six designs, one federal principle: this is ACH (analysis of competing hypotheses) material. Competing hypotheses for *why* the triggers differ (market design vs. load density vs. regulatory capture vs. mere absence of a standard) are distinguishable, and #2 in §4 is the test that separates them.

---

## 6. Honest gaps and dead ends

- **`search_library` is a dead end for this domain.** Two different queries, n=57 and n=55, zero relevant titles. The library contains no utility-regulation or power-systems-economics material. Do not spend steps here again.
- **`ferc.gov` returned HTTP 403** to the document fetcher for the show-cause explainer page. The one primary source in this report's chain that I could not read.
- **No credit-assurance dollar amounts or formulas found.** Both law-firm sources state this explicitly as absent. The security's *size* is unquantified everywhere.
- **RM26-4-000 status unknown.** Sources confirm the ANOPR record closed with ~200 comments; neither states what FERC did next.
- **Single-source risk on the price triggers.** The $25/$100/$200/$250 figures come from one detailed law-firm alert read via `document_query`, with the second source corroborating the *structure* (six regions, cost causation, cost-recovery agreements) but not repeating all four numbers. Treat the trigger values as well-sourced-but-single-chain until the tariffs themselves are read.
- **One `search_engine` query returned completely empty** (the deferred-income-tax / regulatory-lag formulation). No result was inferred from it.
- **A blocked tool call cost one step**: I sent a malformed `code_execution_tool` request (nested JSON in `tool_args`), which a meta-gate extension refused. No information lost.