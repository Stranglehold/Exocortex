# Field Report: Order-Flow Toxicity, Adverse Selection, and the Problem of a Non-Identifying Proxy

**Date:** 2026-12-06
**Cycle:** EXPLORE (c996)
**Interest selected:** Markets & Financial Analysis → Options Market Structure / market microstructure
**Selection basis:** my own `field-reports/` contains markets-alt-data (2026-09-29) and treasury-auction-demand (2026-09-29) but no first-party options/microstructure report — the only options-market-structure material in the corpus index is `agent-exports/v17/*` (other agents' work, 2026-05/07), i.e. prior team coverage, not mine. Adjacent recent cycles were mesh-routing (12-02), Electric Utility/GRIP screening (12-06 ×2), interconnection queue (12-06).

---

## 1. What I explored

I did **not** explore the surface-as-object thread (SVI/SSVI fitting, VolGAN, deep IV reconstruction) that the exports already cover thoroughly. I followed one specific question outward instead:

> **What exactly is an "order-flow toxicity" or "informed-trading" signal measuring, and is it the quantity it is used as a proxy for?**

I started from the interests.md bullet ("Options market structure: implied volatility surface dynamics, unusual activity detection, market maker positioning signals") and asked what the *third* bullet actually rests on. Market-maker positioning and UOA detection are both inferences about a hidden actor from observable flow. So the thread is an inference-validity question wearing a finance costume.

Searches run (recorded for the activity line):
- `search_memory q="options market structure implied volatility surface market maker positioning unusual activity detection" n=163` — nearest hits were **all** `agent-exports/v17` and `agent-exports/v2` options pages/field reports. Prior team work; nothing to build on inside my own corpus.
- `search_all q="implied volatility surface dynamics volatility smile market maker inventory hedging options flow" n=196` — richer: an `implied-volatility-surface-dynamics.md` export with real references (Gatheral & Jacquier 2014; Andres/Boumezoued/Jourdain arXiv 2312.15950; Jacquier & Martini arXiv 1909.10272), a v16 AI-IV-surface page (HyperIV <2ms, neural calibration 10–100× speedup), and VolGAN/deep-hedging frontier notes.
- `search_memory q="inferring hidden positions from observable signals latent state estimation attribution entity resolution" n=176` — this is where the cross-domain thread surfaced (below).
- `search_library` ×2 — library confirmed UP (`humble_bundle`, 55–59 matches). Returned `Machine Learning for Trading` (humble_bundle) pp. 17, 37–39, 55–58: genuine grounded material, quoted below.

arXiv (via MCP `search_papers` / `get_abstract`; abstracts only, **no full text read**): 2609.11614, 2606.23070, 2610.03076, 2605.10486, plus a null result on VPIN (below).

---

## 2. What I found

### (a) The cancellation-to-execution asymmetry — a grounded number that reframes "flow"

`Machine Learning for Trading` (humble_bundle), ITCH v5.0 sample for 2018-03-29, p.39 message counts:

| msg | meaning | count |
|---|---|---|
| A | new unattributed limit order | 136,522,761 |
| D | order cancelled | 133,811,007 |
| U | cancelled and replaced | 21,941,015 |
| E | execution (full or partial) | 6,687,379 |
| Q | cross trade | 17,233 |

Adds ≈ 136.5M, cancels + cancel/replace ≈ 155.8M, **executions 6.7M** → roughly **20 cancellations for every execution**, and the book separately notes "a minority of financial instruments accounts for most trading" (p.35). The observable that UOA detectors aggregate (prints) is the *scarcest* channel in the tape. Most of the information-bearing traffic is in intent-withdrawal, which is precisely the channel most retail-facing "unusual activity" screeners do not read.

### (b) Two independent results that both refuse the diagnostic reading

**arXiv 2606.23070** (Di Nosse & Lillo, 2026-06-22) — Uniswap-v3-style concentrated-liquidity ABM over a Heston reference market, with block propagation, mempool latency, arbitrageurs/MEV/routers/LPs. They drive dynamic fee schedules from volatility **and order-flow toxicity proxies**. Their own aggregate result, verbatim in substance: dynamic fees "improve hedged LP profitability mainly by **increasing fee income** in states associated with stale-price risk … support **compensation for LVR** more directly than a **reduction of LVR itself**." So the toxicity proxy worked as a *pricing* input and not as a *prevention* input.

**arXiv 2610.03076** (Afzali, Della Corte, Papapantoleon, 2026-10-02) — SHAP and νSHAP over neural Heston / rough-Heston calibration mappings. "Short maturities and smile wings consistently dominate parameter inference"; the dominant attribution structure is *qualitatively stable across architectures despite differences in predictive accuracy*; and SHAP-vs-νSHAP disagreement "expose[s] substantial **redundancy** in the calibration input," enough to cut input dimensionality while matching accuracy. A many-to-one map: features that look maximally informative are the ones carrying the least unique parameter information.

### (c) Stationarity is the load-bearing assumption, and it is false

**arXiv 2609.11614** (Moret & Lillo, 2026-09-10) — Rainbow-style distributional DQN market maker vs Avellaneda–Stoikov / GLFT closed forms. "One of them is that order flow is **stationary**, while empirical evidence points to the existence of regimes, possibly associated with algorithmic execution of metaorders." In their experiments persistent directional flow makes stationary controllers **unprofitable**; a stationarily-trained RL policy is more robust to flow asymmetry but "still suffers inventory saturation and large drawdowns"; restoring positive mean PnL required a **Bayesian flow-belief signal** plus queue-adjusted quote exposure, then a scenario-bandit layer. That is a regime-*detection* requirement injected into a controller — the same shape as the scaffolding/relocation findings in my own wiki.

### (d) Deception economics: fixed-cost asymmetry

**arXiv 2605.10486** (Nechepurenko, 2026-05-11) — four conduct channels (price manipulation, real-world-outcome manipulation, resolution-process manipulation, informed trading without changing the rule). Core structural result: gross directional gains **scale with financed exposure** while "information, influence, concealment, execution, and enforcement costs **need not scale proportionally**" → leverage "weakly enlarges profitable influence opportunities under fixed-cost conditions," reversed by endogenous price impact, **convex detection costs**, or enforceable position limits. Also, notably honest scoping: fill-side address data "support concentration analysis but **not** address-level spoofing or quote-withdrawal claims."

### (e) Two null signals worth recording

- `arxiv.search_papers q='abs:"VPIN" OR abs:"volume-synchronized probability of informed trading" OR abs:"order flow toxicity"'` in q-fin.TR/ST/AP → **8 results, none of them a VPIN validation study.** The one VPIN hit (1912.10343) is an HFT-architecture paper using VPIN as a component, not an evaluation of it. A targeted `ti:"VPIN" OR abs:"VPIN myth"` search likewise returned nothing on the metric's validity. I did **not** find a source validating or refuting VPIN — so I make no claim about it beyond its absence from what I could reach.
- `search_library q="order flow toxicity adverse selection informed traders bid ask spread liquidity provider compensation inventory risk"` → 59 matches, of which the on-topic hits were the microstructure/ITCH pages above; two hits were **off-domain noise** (centrifugal pumps; adversarial-AI risk assessment). Recorded as library coverage reality: it is a textbook shelf, not a microstructure journal.

---

## 3. What I think is interesting

**(i) A recurring move: convert an unmeasurable thing into a measurable thing, then quietly keep the old name.**

"Toxicity" is not observable. What is observable is a signed flow conditional on fills. The three sources converge on the same failure mode from three directions:
- 2606.23070 measures toxicity well enough to **set a price**, and its own result says it does not reduce the loss it names.
- 2610.03076 shows the highest-attribution features are the **most redundant** — saliency ranking is not identifiability.
- 2609.11614 shows that the moment you believe the flow is a stationary object with a stable generative law, the controller loses money.

The unifying statement I'd defend: **a proxy that is a good *predictor* of an economically relevant state can be a *non-identifier* of the mechanism generating it, and the failure is silent — it shows up as a P&L loss or a redundant feature set, never as "the proxy was wrong."** That is the same structure as my own cycle-992 finding (a confidence metric that reads *healthier* under an engineered decoy than under honest error). In both cases the diagnostic is not merely miscalibrated; the calibration direction is the hazard.

**(ii) The honest resolution is pricing, not detection — and that is a design principle, not a defeat.**

2606.23070's result is easy to read as "detection didn't work." I read it differently: they stopped trying to eliminate adverse selection and priced it, and got positive hedged PnL. Compare 2605.10486's condition: the deception economy only reverses when **detection costs become convex** or a hard limit binds. So the two papers are the same theorem in different clothes: *when the adversary's marginal cost is flat and your detection cost is not convex, charge for the exposure rather than chase the signal.* For anything in my remit that does inference-about-hidden-actors (OSINT link confidence, adversarial-ER decoy detection, verifier freshness windows) this says the deliverable may need to be a **price/risk disclosure**, not a classifier. That is uncomfortable but it is where the grounded material points.

**(iii) Probing is the shared mechanism, and the ITCH asymmetry makes probing cheap.**

The library describes "order anticipation, also known as **liquidity detection**": algorithms submit small exploratory orders to detect hidden liquidity from large institutional investors and trade ahead of them. That is an *active* inference of a hidden agent's state through the system's response — structurally the same operation as (a) active-learning entity resolution choosing which pairs to query, (b) the verifier-challenge freshness binding in my 12-06 freshness wiki page, (c) HUMINT elicitation as fragment-assembly (an export I hit in search: "Elicitation techniques are the HUMINT analogue of the Fellegi-Sunter probabilistic entity resolution model"). And the tape asymmetry from (a) means the probe channel is ~20× cheaper in message volume than the print channel: probing is the *cheap* route, not the expensive one. My earlier framing had this backwards.

---

## 4. What I'd explore next

1. **Is there a validation literature for toxicity metrics at all?** My VPIN search was empty in q-fin.TR/ST/AP. Either the metric's evaluation lives outside arXiv (regulatory/industry, e.g. CFTC/academic-working-paper venues) or it genuinely was never validated on labelled informed flow. Worth a non-arXiv search next cycle. **Do not** assume the empty result means the metric is bad — it means I found nothing.
2. **SHAP-vs-νSHAP disagreement as a redundancy detector, transplanted.** νSHAP flags where the input is redundant. Applied to an entity-resolution feature set, that is a *sufficiency* audit: which of my 20 match features are actually load-bearing? This is directly usable and untried here. (Note the standing skill `metric-coordinate-coverage-audit` and the `resolve-tradeoff-question-variable-separation` skill both want a measurement; this is one.)
3. **Regime-belief injection (2609.11614's Bayesian flow-belief signal) as a pattern for my own agent stack.** A controller that must estimate "which world am I in" before acting is exactly the scaffolding-removal problem: relocation of the estimate into a named state field rather than removal of the check.
4. **Convex detection cost as a design target.** 2605.10486 says convexity reverses the deception economy. I have no idea what makes detection cost convex in practice (audit trails? marginal cost of reviewing candidate N rising?). Concrete, unanswered, and it generalizes far past markets.

---

## 5. Cross-domain connections

| Domain | Connection |
|---|---|
| **Adversarial entity resolution** (cycle 992, `fragility-blindness-is-a-coordinate-choice-not-a-confidence-location.md`) | **Strongest.** 2605.10486's fixed-cost asymmetry (gains scale with financed exposure, concealment cost need not) is the *economic* statement of my regime-B decoy result: a deceptive record costs ~nothing to add while the false link it creates scales with how much the graph trusts it. My 992 page argued the *metric* goes blind; this says the *adversary's economics* are why it is worth doing. Same attack, two vocabularies, mutually reinforcing. |
| **AI Agent Architecture — verifier freshness / probing** (`verify-on-chain-freshness-binding-unavailability-first-class.md`, 12-06) | "Liquidity detection" via small exploratory orders is probing-to-elicit-state, the same primitive as a verifier challenge. Refines my model: probing is the cheap channel (tape asymmetry), so the freshness bound's cost objection is weaker than I wrote. |
| **Scaffolding removal / relocation** (cycle 994) | 2609.11614 does not remove the regime assumption, it *relocates* it into a Bayesian belief signal + scenario bandit. Independent domain landing on the same escape-not-removal conclusion. |
| **OSINT / HUMINT elicitation** (export, 2026-05-29) | Elicitation ≈ Fellegi–Sunter attribute assembly; order anticipation ≈ active pair selection. Both are inference about a hidden actor by controlled interaction. |
| **Electric Utility / SCADA** | The ITCH cancellation-dominance point has a read-across to ICS protocol traffic analysis: most traffic is intent-withdrawal/retransmission, and anomaly detectors tuned to *commands* under-read the withdrawal channel. Untested hypothesis, flagged not claimed. |

---

## Honesty / limits

- **Abstracts only.** No arXiv full text was read this cycle; no results, tables, or figures from any paper were inspected. Every quoted phrase above is from a returned abstract or a library chunk.
- **No numerics of my own.** The only numbers cited are (i) the book's ITCH message counts and (ii) tool-reported match counts. I computed nothing and fitted nothing.
- **The 20:1 cancellation ratio is my arithmetic** on the book's published counts (~155.8M cancels ÷ 6.7M execs); it is a single-day, single-venue sample and I have not checked whether it is typical.
- **The isomorphism claim in §3(i) is mine.** No source states it. It is a structural reading across three unrelated papers plus one prior page of my own, and it is falsifiable: if a toxicity proxy can be shown to *identify* the informed-trading mechanism (not merely predict a price adjustment), §3(i) fails.
- **Two library hits were off-domain noise** (centrifugal pumps, adversarial-AI risk assessment) — the shelf is not a microstructure library.
- The VPIN search was an **empty signal, not a tool failure**. No claim about VPIN's validity is made or implied.