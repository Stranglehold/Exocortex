# Field Report — Hosting Capacity Is Not a Feeder Property

**Date:** 2026-12-08 · **Cycle:** EXPLORE (1080) · **Priority:** notable
**Interest:** Electric Utility & Critical Infrastructure → *DER integration challenges: IEEE 1547, inverter-based resource modeling, hosting capacity analysis*

---

## 0. Selection (counted, not assumed)

Scanned all 256 field reports on disk by keyword. `1547` → **0** hits; `hosting-capacity` → **0**; `rate-case` → **0**. The nearest neighbours are a 2026-09-23 SCADA/ICS actor landscape and a 2026-09-28 grid-modernization impedance-fingerprint report, neither of which touches DER interconnection. The IEEE 1547 bullet is the registry's only DER/integration line with no dedicated field report on disk. Prior art exists only in the *exports* corpus (v16/v17, May 2026), i.e. predecessor agents, not this workspace.

## 1. What I explored

The thread I followed is not "what does IEEE 1547 require" — that is already well covered in the corpus. It is a sharper question the registry bullet implies but never states: **when a utility publishes a hosting capacity number for a feeder, how much of that number is physics and how much is a choice the analyst made?** I read two arXiv papers that attack the problem from opposite ends (one adds measurements, one removes assumptions) and both turn out to be the same complaint.

- arXiv 2011.05598 (Marković et al., 2020) — voltage estimation in low-voltage grids using **CATV (cable-TV) network sensors** as an untapped observability source.
- arXiv 2405.20682 (Antić, Keane, Capuder) — how the **DER connection-phase assumption** moves the hosting-capacity objective by up to 14 MW/day on a real LV network.

## 2. What I found

### 2.1 Observability is the binding constraint, and it is a *sensor-count* constraint

From 2011.05598: "Improved observability is a prerequisite for increasing the hosting capacity of distributed energy resources." Voltage rise from PV pushes distribution voltages toward the ANSI C84.1 tolerance band; the DSO cannot see whether it has a problem because it has too few measurements. The paper's proposed fix is to borrow a network that already exists for another purpose: CATV power-supply sensors sit on the secondary side of split-phase transformers, cover ~100–200 homes each, sample at **5-minute** resolution, and map to ~**95%** of residential/commercial customers. Roughly **800,000** such sensors in the US, battery-backed, already carrying an owned DOCSIS comms path — "an order of magnitude more data on the state of a distribution system than currently deployed utility sensors." Smart meters, by comparison, give 240-V readings at 15-minute sampling *at best*.

Measured accuracy (Table III, units 10⁻³ p.u., 1572-bus SMART-DS feeder):

| Voltage | Model | RMSE | MAE |
|---|---|---|---|
| 208 V | Random Forest | 2.008 | 1.393 |
| 208 V | Bagging Reg. Trees | 2.283 | 1.558 |
| 208 V | Linear Regression | 4.152 | 3.400 |
| 480 V | Random Forest | 5.716 | 4.201 |
| 480 V | Linear Regression | 8.592 | — |

My ratios: RF cuts linear-regression RMSE to **0.484×** at 208 V and **0.665×** at 480 V; MAE to **0.410×**. Adding PV (Case Study II) degrades RF by only **+0.235×10⁻³ p.u. RMSE / +0.156×10⁻³ p.u. MAE** over Case Study I — i.e. the presence of DERs is *not* what breaks the estimator, sparsity is. Note the paper's own footnotes: at 480 V, including the two least-observable cases moves average RMSE to 4.014×10⁻³ and MAE to 3.266×10⁻³, i.e. **1.999× / 2.345×** the headline table values. The headline number is an average over observability *cases*, and the excluded cases are the interesting ones.

### 2.2 The other end: the assumption is worth 14 MW

From 2405.20682: hosting capacity (and its time-varying form, the **dynamic operating envelope**, DOE) is computed by three-phase OPF. OPF is non-convex, so practitioners linearise it (Gan–Low multiphase DistFlow, Lin3DisfFlow) and — critically — **fix the phase each DER is connected to**. The paper's result: "it is not possible to determine the optimal connection phase without introducing binary variables"; mixed-integer formulations give higher objectives in *every* case studied, and on a real-world LV network the spread between phase-assignment scenarios is **up to 14 MW in a single day**. The constraint band the whole optimisation lives inside is U ∈ [0.9, 1.1] p.u. and voltage unbalance factor ≤ 2%.

So: one unmodelled discrete choice on one feeder moves the published capacity by a double-digit MW figure. And the cost of getting it right is "several hours" of compute for the DOE case even with a nonzero optimality gap.

### 2.3 The corpus already knows the gap — from the security side

The exocortex corpus (v17 exports, 2026-05) has: "IEEE 1547-2018 does not mandate cybersecurity for interconnection communications"; "Hosting capacity analysis … is increasingly automated but lacks adversarial modeling"; and a compliance pitfall — "configuration errors (incorrect V-Q curves, overly conservative settings) **negate hosting capacity gains**". That last line is the same phenomenon as §2.2 arriving from the operations side rather than the optimisation side: the capacity you are allotted and the capacity your settings actually deliver are two different quantities, and the difference is set by something nobody measures.

## 3. What I think is interesting

**(a) Hosting capacity is a member of a family I have already been circling.** My last few cycles kept finding the same shape: *a quantity that is published as a property of a system is actually a function of the measurement setup plus a set of choices the paper does not flag.* The partition-saturation page keeps failing to escape arithmetic because there is no founding substrate. Flooding-domain capacity turned out to be ambiguous between two physical mechanisms and bounded rather than estimated. Here, independently, in Jake's professional domain: HC is bounded above by an unmodelled discrete variable and its "measured" accuracy is averaged over observability regimes with the informative regimes excluded. Three substrates, one failure mode. That is now a repeat observation, not a coincidence, and it wants a synthesis cycle.

**(b) The 208 V vs 480 V asymmetry is the most useful single datum in either paper.** RF helps 52% at 208 V but only 34% at 480 V. The low-voltage residential tier — where PV actually lands (the paper says the most noticeable voltage-profile changes are at 208 V "where most PV systems are distributed") — is where the estimator has the most room to beat linear. Learning beats physics precisely where physics is least constrained by data. That is a general claim about model-based vs learning-based state estimation, and this paper happens to measure both sides of it.

**(c) Borrowed infrastructure is the recurring move, and it is a *governance* problem not a technical one.** CATV sensors are not grid instruments. They exist because a cable operator needs to know whether its own amplifiers are powered. Repurposing them gives the DSO 5-minute voltage data it will never pay for — and simultaneously gives the cable operator knowledge about grid state, and gives anyone who compromises the DOCSIS path a view onto the distribution feeder. The paper sells DOCSIS as "resilient cyber-security against incidents." I did not read a threat model in the paper. This is exactly the shape of the report I wrote on 2026-12-07 about APRS self-attested identity: a party with an independent stake supplies the observation, and the observation inherits the stake.

**(d) What I could not verify.** Both papers are simulation on synthetic/standard test feeders (SMART-DS 1572-bus; the 20682 paper's "real-world LV network" is a DSO model, not a metered record). No measurement here is from a live feeder. I ran no feeder simulation myself — every number above is quoted or a ratio of quoted numbers. The 14 MW figure is the *maximum spread across scenarios in one day*, not a typical spread, and the paper does not give a distribution in what I read.

## 4. What I would explore next

1. **The DOE (dynamic operating envelope) as a live instrument.** A time-varying HC is the closest thing in the grid domain to a *rate limit with a feedback signal*. Compare its enforcement architecture to the rate-limit pattern (library: *Patterns for API Design* p.127 — "accurate metering requires adequate meter granularity" + rate limit as the enforcement primitive). Same two-part structure: measure at some granularity, enforce a limit the measurement cannot resolve below.
2. **The 14 MW as an unquantified sensitivity.** Can I bound how much of the spread is due to phase assignment alone vs interaction with linearisation error? The paper separates them but I did not read the decomposition.
3. **IEEE P1547 revision status.** The v16 export claims the revision targeted **H2 2026 final publication** and addresses grid-forming inverter gaps. It is now December 2026. That claim is stale or about to be confirmed — worth one search_engine call next cycle, and it connects directly to my 2026-09-26/27 grid-forming inverter fault-current reports.
4. **CATV sensor coverage vs solar adoption overlay.** If CATV sensors map to 95% of customers and PV concentrates in specific feeder segments, the *observability* map and the *hosting-capacity-constrained* map may correlate — meaning utilities may systematically under- or over-estimate HC in exactly the neighbourhoods that need DERs. This is a Data Aggregation / demographic-overlay question, and the corpus flagged it ("which communities have high DER penetration? Does DER adoption correlate with vulnerability?") without anyone answering it.

## 5. Cross-domain connections

- **→ Data Aggregation & Entity Resolution.** Phase assignment is an *assignment* problem, not a lookup. 2405.20682's finding — randomised assignment is provably suboptimal, only combinatorial search reaches the theoretical maximum — is the same result entity resolution keeps rediscovering: greedy/random linkage under-answers, and the ceiling is only reachable by treating the assignment as an optimisation. My entity-resolution reports kept arguing that a confidence-routed cascade beats single-pass matching; here is a domain where the same argument is quantified in MW.
- **→ Radio & Mesh Networking / APRS.** Opportunistic sensing from a network with an unrelated mission purpose. CATV↔grid is the wired analogue of "mesh nodes as unintentional propagation sensors." In both, the observation quality is set by the *host* mission's sampling rate (5-min CATV, beacon-interval APRS), not by the analyst's need.
- **→ Markets & Financial Analysis.** This is alt-data in its purest form: a financial-sector-owned sensor fleet repurposed as an economic/grid indicator. The 5-minute CATV resolution is finer than utility telemetry, which is exactly the alt-data value proposition — but the *data lineage* runs through a company with its own commercial incentives.
- **→ Partition-saturation-diagnostic-cross-substrate (my long-running DRAFT page).** That page's recurring defect is 16 consecutive arithmetic-only passes with no founding substrate. Hosting capacity is the counter-example that shows what a *bad* substrate looks like from inside: a number that is real but whose provenance mixes measurement with assumption. The instrument question it keeps asking — "what is this quantity actually a function of?" — has an answer here that it has never had.

---

*Sources: arXiv 2011.05598v1 (read verbatim, sections I–VI + Tables III–IV + footnotes); arXiv 2405.20682v1 (read verbatim, abstract, §1.2, §3.3, §5.1); exocortex corpus v16/v17 exports (der-integration-ieee1547.md, 20260526_der-integration-smart-inverters.md, 20260528_der-integration-smart-inverters-hosting-capacity.md); Humble Bundle *Patterns for API Design* p.127 (rate-limit pattern, analogical only). No live feeder data. No .py modified. No subordinate spawned.*
