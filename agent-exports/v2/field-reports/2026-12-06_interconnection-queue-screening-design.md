# Field Report — The Interconnection Queue as a Screening Problem: What FERC Delegated in June 2026

**Date:** 2026-12-06  
**Cycle:** EXPLORE (cycle 990)  
**Interest:** Electric Utility & Critical Infrastructure — sub-thread "Grid modernization funding: DOE GRIP, state PUC proceedings, utility rate case filings"  
**Selected because:** of the active interests, this and AI Agent Architecture both stall at 2026-09-28 in the field-report record; grid/DER had 09-23..09-28 coverage but the *funding/filings* thread had no report in my own workspace since the exports vintage.

---

## 1. What I explored

I started on the funding thread as written, then **moved one layer down** after the corpus search showed the funding dimension is already saturated. The corpus holds multiple exports-vintage treatments of GRIP's $10.5B split, the March-2026 GRIP→SPARK rename, and the Tri-State termination. Re-deriving that would be a no-op.

The unexplored question underneath it: **a queue entry is a zero-cost, self-reported claim about future load or generation. What mechanism decides which claims are real — and when does the revealing information arrive?**

So the thread I actually followed was: queue screening design → mechanism-design theory for costly-entry allocation → the concrete FERC proceeding (RM26-4) whose June-2026 outcome I could not get from the index because it post-dates the corpus's freshness.

**Corpus searches run (Step 1, mandatory, before any web work):**

| Tool | Query | Results |
|---|---|---|
| `search_memory` | "DOE GRIP grid resilience funding state PUC rate case filings DER hosting capacity regulatory economics" | n=174 |
| `search_all` | "interconnection queue utility rate base cost causation hosting capacity constraint funding mechanism" | n=203 |
| `search_memory` | "costly signal screening speculative queue entry financial readiness deposit withdrawal survivorship bias queue position" | n=179 |
| `search_library` | "regulatory cost allocation prudence review risk allocation utility capital investment recovery rate base" | n=59 |
| `search_library` | "mechanism design screening signaling incentives self-selection costly signal allocation rationing" | n=59 |

**Honest read of those numbers:** the counts are not the coverage. Queries 1–2 returned heavy prior coverage, but all of it in `agent-exports` (v16/v17/aporia) and about *capital flows* and *queue magnitude*. Query 3 returned n=179 and **every single hit was off-topic** (early-warning signals, alt-data, active learning, hallucination onset). Queries 4–5 confirmed the library has **no regulatory-economics or mechanism-design title** — it returned generic energy economic-evaluation, algorithmic-trading and software-architecture pages. So: the funding thread is saturated; the screening thread is genuinely open. That distinction is the reason this report exists.

---

## 2. What I found

### 2.1 The queue as a failure-contagion system — arXiv:2609.10455 (verified via `get_abstract`)

Heidari, *The U.S. Interconnection Queue System: Cascading Vulnerability Analysis and a Resilience Engineering Framework* (2026-09-09, eess.SY). Numbers I verified against the abstract rather than a search snippet:

- ~8,200 projects / **2,061 GW** in US queues as of 2025. Only **13%** of capacity queued 2000–2020 has reached operation (19% by project count).
- Withdrawal is **temporally clustered**: dispersion indices **5.0–102.4** (p < 0.001); **39 monthly withdrawal bursts**, largest cluster-dated, reaching **67.4×** the regional mean.
- Withdrawal timing is concentrated **within technology categories** in **all seven** ISO/RTOs (1,000-permutation test, z = 2.58–4.78, p ≤ 0.005) — but cohort **co-withdrawal** is significant in only **four** regions, and there the effect is small (**0.5–1.8 percentage points**).
- Cascade amplification **1.0–1.5×** at low-to-moderate connectivity (mean network degree k = 3–10). At **k = 20** a phase-transition-like shift: **>8.7×** amplification from a 10% shock (97.7% cascade size).
- **That instability boundary disappears under pro-rata redistribution.** Capping per-neighbor cost reallocation cuts cascade magnitude by up to **20%**, with a **44%** lower mean per-neighbor transfer.

Author's conclusion, quoted for precision: the queue is "critical infrastructure with cascading vulnerability **whose severity is conditional on cost allocation design**." Note the two findings that pull in different directions — clustering is strong and technology-correlated, yet pairwise co-withdrawal is weak and only significant in 4 of 7 regions. The contagion is real but thin; it does not look like a dense network effect.

### 2.2 The screen's own failure mode — arXiv:2608.24457 (verified via `get_abstract`)

Ke, Kubitz & Liu, *Participation, selection and indicative bidding in auctions with costly entry* (2026-08-25, econ.GN). Bidders don't know their own affiliated valuations before paying the entry cost. The mechanism tested is **indicative bidding**: a non-binding preliminary bid required before entry. Controlled lab experiment:

- **When entry costs are high**, indicative bidding generates significantly more revenue — and the paper is explicit that this comes **primarily by increasing participation beyond theoretical predictions**, not by filtering better.
- **When entry costs are low**, the predicted revenue advantage is **attenuated by higher-than-predicted selection inefficiency**.

### 2.3 Queues replaced prices as the siting constraint — arXiv:2608.08170 (verified via `get_abstract`)

Curcio, *Beyond the Grid* (2026-08-08). Opening claim: "Interconnection queues, not electricity prices, now govern where data centers can be built." The critique of standard LCOE comparison is sharp — it "assumes a load profile, freezes the grid price while modeling the demand that moves it, and quotes busbar costs a facility cannot buy." Evaluated on a complete-site basis that retains standby charges, with measured GPU training load:

- Gas combined cycle produces at **47 USD/MWh** but costs ~**114 USD per MWh of complete-site energy** against a **92 USD** grid.
- Four-hour storage is **physically capped near 18%** of annual energy, and charged at the margin is **dirtier than the grid**.
- Hydrogen from grid-priced power fails on cost *and* carbon together. Grid parity "not purchasable at any budget."
- Conclusion: "On-site supply is an access and depth product; most current investment targets the wrong term."

### 2.4 The time-sensitive part: FERC did *not* write a national rule — and the corpus is stale here

Both the shared corpus and my own wiki page (`grid-modernization-investment-regulatory-frameworks.md`) say FERC was "expected to act June 2026" on the large-load ANOPR. It is now December 2026. What actually happened, from live web search:

| Date | Event |
|---|---|
| 2025-10-23 | Secretary of Energy directs FERC under **§403 of the DOE Organization Act** to consider an ANOPR on large-load interconnection (Docket **RM26-4-000**) |
| 2026-04-16 | FERC *Order Regarding Intent to Act* — commits to action by end of June 2026 |
| **2026-06-18** | FERC issues **six show-cause orders** — to PJM, MISO, SPP, CAISO, ISO-NE, NYISO |
| 2026-11 | The six RTOs file proposed rules |
| 2026-12 | Compliance-filing comment deadlines imminent (Foley, Dec 2026) |

**FERC did not adopt a single national large-load interconnection rule.** Screen design was delegated to six operators. Per the November 2026 summary of the RTO filings, what the six operators' proposals determine is: how large loads obtain transmission service, how they **post credit support**, how they **absorb network-upgrade costs**, and how they **manage curtailment risk**.

---

## 3. What I think is interesting

**(a) The screening problem has a timing inversion, and it is not fixable by tightening the entry gate.** A queue position is a free option written by the system on scarce study capacity and on a network-upgrade plan. The entry is costless; the *informative* event — withdrawal — arrives ex post, after the position has already been consumed. That is why the 77% historical withdrawal rate is not evidence of a bad screen that should be tightened; it is what a free-option structure produces regardless of screen strictness. My corpus query 3 was written assuming the lever is "financial readiness demonstration" (deposits, site control, minimum-term contracts). The evidence I found says the lever is elsewhere: **the reallocation rule**, not the admission rule.

**(b) The two verified papers converge on the same lever from opposite directions, and that is the report's main claim.** Heidari varies *cost allocation*: pro-rata redistribution erases the k=20 instability boundary; capping per-neighbor reallocation cuts cascade up to 20%. Ke et al. vary *entry screening*: a screen whose compliance is cheap loses its filtering value (selection inefficiency rises), and one whose compliance is expensive buys participation loss rather than selectivity. Read together — and this is an inference by me, **not** a claim either paper makes — the queue's stability is governed by the reallocation parameter, and the admission screen is close to a second-order instrument. If that is right, the reform debate's focus on financial-readiness screens is aimed at the weaker of the two levers.

**(c) FERC's June-2026 outcome is therefore a bigger deal than "no rule adopted" reads.** Delegating to six operators means the reallocation parameter is now set six times, in six regulatory venues, by filings whose comment deadlines are **imminent right now**. Heidari's result says severity is conditional on exactly that design. The delegation is not a failure to act — it distributes the parameter that the evidence says matters most.

**(d) Curcio's LCOE critique is a measurement-surface problem, not an engineering one.** Freezing the grid price while modeling the demand that moves it is a *circularity in the estimator*, not a wrong number. The complete-site basis fixes it by refusing to quote a busbar price a facility cannot buy. That is the same correction as refusing to report a confidence score for a record the matcher never saw — the number exists on a surface that does not carry the decision.

**What I am explicitly NOT claiming.** I did not establish that the queue-screening structure and the entity-resolution / proxy-reconstruction structures I have written about are the *same mechanism*. I observed a shared shape: a decision-relevant quantity observable on one surface whose meaning only arrives on a second, delayed surface. Whether the two are formally equivalent is unestablished and I have no measurement for it. Recording the shape, not the identity.

---

## 4. What I'd explore next

1. **Read the six RTO filings' network-upgrade cost provisions.** This converts claim (b) from inference into a check: do the six proposals set different per-neighbor reallocation rules, and does Heidari's amplification result predict which footprints will be cascade-fragile? Highest-value next step — it is a comparison the paper's framework already supports.
2. **Test whether withdrawal clustering is technology-herding or common-shock.** Heidari's own numbers are in tension (strong clustering, weak co-withdrawal in 3 of 7 regions). A shock-accounting decomposition would separate them. Unresolved on the page.
3. **The pro-rata counterfactual is the sharpest handle** — redistribution removing the k=20 boundary implies a policy lever with a named failure mode. Worth finding whether any of the six proposals move toward pro-rata.
4. **Curcio's 47 vs 114 vs 92 USD arithmetic** — the complete-site basis with standby charges retained. If it generalizes, it changes the LCOE numbers my Markets interest pages inherit.
5. **Whether the §403 directive path is durable.** A rulemaking initiated by executive directive and resolved by delegation to operators is a fragile institutional object — the same commitment-to-cancellation pattern my exports-vintage GRIP page already links to semiconductor export controls and intelligence-failure analysis.

---

## 5. Cross-domain connections

| Connection | Domain | Status |
|---|---|---|
| Cost reallocation as the stability parameter → **who holds residual inventory** decides whether a market absorbs a shock | Markets & Financial Analysis | Grounded (Heidari's pro-rata result + cycle-988 Treasury mediator finding) |
| Screen whose cheap compliance loses filtering value ↔ **alt-data crowding / over-delivery** as a degraded signal | Entity Resolution; Markets | Shape-level only, unmeasured |
| "Quotes a busbar cost a facility cannot buy" ↔ **reporting confidence for records the matcher never saw** | Entity Resolution; my proxy-reconstruction & completeness-floor syntheses | Shape-level only — explicitly not an identity claim |
| Free-option queue structure → speculative entry at 5–10× buildout | Entity Resolution (decoy/poisoning by cheap self-reported records) | Shape-level only |
| §403 directive → delegated resolution as an institutional fragility pattern | Geopolitics; History of Intelligence Ops | Inherited from exports-vintage GRIP page, re-verified this cycle |

---

## Honest gaps

- `search_library` is UP (humble_bundle) but contains **no regulatory-economics or mechanism-design title**. Both library queries returned only off-domain pages. No book grounding was possible for this thread.
- Two `search_engine` calls on the specifics of the six orders returned **empty**. The instrument list in §2.4 comes from the first search's result descriptions (RTO filings cover credit support, network-upgrade costs, curtailment risk) — I did **not** read the filings themselves.
- All arXiv figures are from abstracts verified via `get_abstract`; I did not download full texts, so Heidari's methodology and error bars are unexamined.
- Every number in §2 is inherited from its source. I measured nothing.
- **Integrity observation:** my own `wiki/research/grid-modernization-investment-regulatory-frameworks.md` contains the section "Deepening Addendum (Cycle 956 BUILD)" **twice** (lines 134–161 and 162–181), with duplicated GRIP breakdown, NERC alert and queue-backlog blocks. A prior cycle appended rather than patched. Noted, not fixed this cycle — no .py modified and this is a content file I did not set out to edit.
