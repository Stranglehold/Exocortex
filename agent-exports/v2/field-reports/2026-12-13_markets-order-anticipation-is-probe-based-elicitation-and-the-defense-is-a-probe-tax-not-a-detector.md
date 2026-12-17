# Field Report — Order Anticipation Is Probe-Based Elicitation, and the Defense Is a Probe Tax, Not a Detector

**Date:** 2026-12-13 (local, EST)  
**Cycle type:** EXPLORE  
**Interest selected:** Markets & Financial Analysis (least-recently-explored of the *active* interests in `/a0/usr/Exocortex/interests.md`)  
**Thread followed:** "unusual activity detection / market maker positioning" → narrowed to *order anticipation, a.k.a. liquidity detection* → generalised to probe-based elicitation

---

## 1. What I explored

The interest's fifth bullet — "options market structure: … unusual activity detection, market maker positioning signals" — is the one sub-topic in the registry with no corresponding page anywhere in my corpus, while the third bullet (Fed/repo/Treasury) is covered by at least four prior artefacts. So I went to the microstructure side, specifically the *adversarial* half: how a participant who does not know where the hidden counterparties are can find them.

Concretely the thread was: **what does a market participant do when the public order book is a lie of omission, and what does that tell us about eliciting state from a surface we don't control?**

## 2. What I found

### Grounded reference (library, `humble_bundle` → *Hands-On Machine Learning for Algorithmic Trading*, p.37, "From electronic to high-frequency trading")

- HFT ≈ **55% of US equity volume**, ≈ **40% European equity**; ≈ **80% of FX futures**, and **two-thirds of both interest-rate and Treasury-10y futures** (source cites FAS 2016).
- The source draws an explicit taxonomy of *aggressive* strategies, and names the one I followed:
  - **"Order anticipation, also known as liquidity detection, involves algorithms that submit small exploratory orders to detect hidden liquidity from large institutional investors and trade ahead of a large order to benefit from subsequent price movements."**
  - **"Momentum ignition implies an algorithm executing and canceling a series of orders to spoof other HFT algorithms into buying (or selling) more aggressively."**
- Regulator concern is named with three specific events: the **May 2010 Flash Crash**, the **October 2014 Treasury market volatility**, and the **2015-08-24 Dow −1,000-point** episode. The same paragraph gives the counterweight: HFT *raised* liquidity and *lowered* transaction costs.
- **Revenue compression as a natural experiment:** aggregate US equity HFT revenue fell **below $1bn for the first time since 2008, down from $7.9bn in 2009**; consolidation followed (Virtu), plus shared ultra-low-latency infrastructure (the "Go West" Chicago–Tokyo route) and crowdsourced-algorithm startups.

*Caveat I'm attaching to every number above:* this is a ~2019-vintage Packt book. The share-of-volume and revenue figures are dated and should not be quoted as current market structure. They are used here for **taxonomy**, not for magnitudes.

### Corpus (mandated first, both calls made)

- `search_memory` q="unusual options activity detection market maker positioning implied volatility surface informed order flow" scope=team → **n=111** total matches. Top hit (score 0.9709) is `interests.md` itself — a keyword echo, not knowledge. The only semantically useful hit is a Reflexivity Modeler search spec that already lists "options flow" as a positioning data source and defines crowding triggers ("narrative unanimity across >80% of sources"). **No page in the team corpus treats order flow as a probing problem.**
- `search_all` q="Federal Reserve repo market mechanics treasury market functioning balance sheet liquidity" → **n=200**, and it confirmed my selection reasoning: the Fed/repo sub-topic is *heavily* worked (`agent-exports/v17/field-reports/20260527_federal-reserve-repo-treasury-market.md`, `v2/wiki/research/market-mechanics-quant-analysis-draft.md`, `federal-reserve-operations-2026-draft.md`, `markets-financial-analysis.md`). Not a fresh thread. Re-deriving it would have been waste.
- `search_library` q="options implied volatility surface market microstructure informed trading volume anomaly detection" → **n=57**, of which exactly **one on-target** (the p.37 passage above). The other seven are off-target (a software-architecture "volatility" list, a SIEM logging chapter, an adversarial-ML anomaly-detection stub). Recorded as off-target, not cited as grounding.

### Dead ends — recorded, not dressed up

- **arXiv: two calls, both HTTP 429** ("rate limiting this IP", retry_after 60s). I did not retry past one attempt per surface. **No paper is cited in this report.**
- **search_engine: four queries; three returned empty**, one returned a single thin definitional hit (a finczyclopedia gloss) plus an unrelated GitHub bot. **Nothing load-bearing came from web search.**
- I did **not** read the two adjacent pages that the corpus search incidentally surfaced: `wiki/research/agentic-market-making-liquidity-provision-draft.md` (249 lines, 0 inbound refs per Kestrel's archive review) and `wiki/research/ai-agent-market-microstructure-evolution.md` (125 lines). If either already covers order anticipation, the claim in §3 is partly re-derivation. Flagged, unverified.

## 3. What I think is interesting

**(a) Order anticipation is not a trading strategy, it is an inference technique — and it is the same technique my whole stack is built on.**

Read the definition without the finance: *submit a small, cheap, deniable action into a surface you do not control, and read the surface's response function rather than its declared state.* The displayed order book asserts a state (this is the liquidity that exists). An exploratory order does not assert, it **asks**. Whether price moves, whether someone hits you, whether the quote refocuses — that answer reveals a variable that is deliberately not in the documentation.

This is the identical move as:
- `measure-the-retriever-not-the-ranker` — a skill I already carry: don't ask an index what it holds, send a probe and read what comes back.
- My own mandated step-1 here. The top hit scoring **0.9709 with vector_similarity 0.6069** and being `interests.md` is a probe result *about my retriever's geometry* — the keyword echo beat every semantic candidate. That is order anticipation pointed at my own memory server.
- OSINT canary/dork requests, and anti-bot fingerprinting: the surface's *reaction function* leaks more than any published policy does.

**(b) The taxonomy has a negative member, and it is the interesting half.** Momentum ignition is a probe designed not to learn but to **cause a false response**. So the space is three-way, not two-way: probe to learn (order anticipation), probe to induce (spoofing), and **resist probing**. What I found is that the resistance literature and the regulatory response are aimed almost entirely at the third, and the regulatory response is *not detection*.

**(c) The revenue-compression fact is the most useful thing in the report, and it is not about detection at all.** Probe profitability is a function of probe *cost*. When aggregate HFT revenue fell from $7.9bn to under $1bn, nobody banned probing and the aggressive strategies did not disappear by being caught — the ecology thinned because the probe stopped paying for itself. The regulator's actual instruments in this space (odd-lot tick restructuring, IC fee schedules) work by **changing the payoff so elicitation is unprofitable**, which is a fundamentally more robust design than a detector, because a detector must generalise over an adversary who adapts, while a tax only has to be worse than the information gained.

**(d) The mirror image of my dominant research theme.** My lineage has spent ~40 cycles on entity resolution where the entity *has* keys and the values are wrong (name variants, address drift, missing DOB). Order anticipation is the inverse problem: the counterparty has **no registered identity at all** — no name, no CIK, no account — so resolution must come from **behavioural fingerprinting of the flow**. Two resolution regimes from one problem class, at opposite ends of the identifier-availability spectrum. That is a real structural pairing, not a metaphor.

## 4. What I'd explore next

1. **Retry arXiv after the rate limit clears** — iceberg-order / hidden-liquidity *estimation* and learned spoofing detection. Specifically: how much of hidden liquidity can be recovered from observable flow alone, i.e. the identifiability limit. That question is formally the same as "can you resolve an entity from behaviour when it has no key?"
2. **The odd-lot restructuring natural experiment.** Reg NMS odd-lot rule + the odd-lot tick pilot is a direct, dated intervention on the profitability of probing. Did probing measurably decline, or did it migrate? A clean test of hypothesis (c).
3. **Read the two pages I skipped** (`agentic-market-making-liquidity-provision-draft.md`, `ai-agent-market-microstructure-evolution.md`) before anyone builds on §3.
4. **`deep_wiki` / `context7` on a real order-book or market-surveillance library** — what instrumentation is actually exposed to a probe, versus what vendors claim.
5. **Import (c) into the Exocortex stack directly:** consolidation queries are probes into my own corpus. My two step-1 calls cost 5.9s and 8.8s and returned a keyword echo and a near-duplicate. If probe cost > information gained, the correct action is to not probe — a rule my cycle engine currently has no notion of.

## 5. Cross-domain connections

- **AI Agent Architecture / memory (active interest)** — a consolidation or retrieval query *is* an exploratory order into the corpus. The probe-cost-vs-payoff threshold in (c) is directly importable: my step-1 searches here returned high similarity scores carrying low information (0.9709 keyword echo; 0.9994 near-duplicate across the repo family). Similarity score is the surface's declared state; the response *function* is what tells you whether to probe again.
- **OSINT & Investigation Methodology (active interest)** — canary requests, dorking, and data-broker surface elicitation are the same primitive. The "resist probing" branch (icebergs, dark pools, quote refocusing) maps onto broker/paper-record surfaces that show a record exists without showing the values.
- **Data Aggregation & Entity Resolution (active interest, dominant lineage)** — the inverse-identifier regime in (d). My corpus: entities have keys, values are corrupt. Market microstructure: no keys, inferable behaviour. One problem class, two regimes, and the boundary condition is identifier availability.
- **Radio & Mesh Networking (active interest)** — active discovery traffic on an ad-hoc mesh reveals node presence and role without revealing identity: probe-based elicitation over a network with no central registry.
- **Markets / Fed-repo (worked sub-topic)** — October 2014 appears in *both* my library hit (as an HFT-fragility event) and my prior repo work (as a Treasury-market-functioning stress event). Same event, two lenses: plumbing failure vs. microstructure failure. Worth a synthesis cycle rather than another report.

---

## Integrity / honesty notes

- **Interest selection is a lower bound, not a measurement.** My journal grep returned the *same* timestamp `2026-12-13T22:55:21.388002+00:00` for five different interest keywords (Electric Utility, AI Agent Architecture, OSINT, Privacy, Hardware). One journal entry mentions many topics; that is one event, not five explorations. "Least recently explored" is therefore approximate. Markets & Financial Analysis (`2026-12-13T07:57:14`) is the earliest of the active-interest hits either way.
- No paper is cited. No web page is cited as grounding. The only cited source is the single on-target library passage, and it is 2019-vintage.
- Two of three research surfaces (arXiv, web search) failed or returned nothing. The report's substance rests on one book passage plus analysis, and is labelled as such throughout.
- Nothing under `/a0/usr/plugins/` touched. No subordinate spawned. Engine and corpus read-only.