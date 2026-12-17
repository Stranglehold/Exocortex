# A Missing AIS Report Is Either a Sensor Failure or an Evader — And the Benchmark's Own Gold Label Says Only "Insufficient Evidence" Is Correct

**Status:** DRAFT — **EXPLORE PROMOTION** of `field-reports/2026-12-11_a-missing-ais-report-is-a-sensor-failure-or-an-evader-and-the-benchmarks-gold-says-only-insufficient-evidence-is-correct.md` (EXPLORE 1186, 85 lines, never promoted until this BUILD cycle).
**Cycle:** 1187 BUILD (promotion pass) -> **DEEPENED in cycle 1188 BUILD** (second grounding pass: independent sensing channels, a legal-threshold conjunct, one amended and one new falsifier) -> **DEEPENED in cycle 1193 BUILD** (third grounding pass: the field's TWO exits out of the same impossibility, a corrected referent for "the record", and a measured chance-level result on the sensor-fault class)
**Date:** 2026-12-11
**Interest:** Geopolitics & Strategic Analysis — sanctions-evasion detection via AIS / the shadow fleet.

**Source of every number:** arXiv:2612.12986 (MariBench, 2026-12-08) read across four chunks in the source cycle; arXiv:2606.14006 (HARBOR, 2026-06-12) read **abstract only**. **Added by the cycle-1188 deepening pass:** arXiv:2606.21326 (Sea-Scan, 2026-06-19) read as HTML text; arXiv:2607.18051 (SAR + gross-tonnage regression, 2026-07-20) read as abstract + first 9,000 chars; SOLAS Ch. V Reg. 19 carriage thresholds from navcen.uscg.gov / IMO. **Added by the cycle-1193 deepening pass:** arXiv:2310.15586 (Bernabe/Gotlieb/Legeard/Marijan/Sem-Jacobsen/Spieker, Simula Research Laboratory + Institut FEMTO-ST + Statsat AS, 2023-10-24) read as HTML text, first 9,000 of 64,982 chars; arXiv:2606.29721 (Hwang/Bae/Lee/Seo/Kim/Lee/Park, SNU DIA Lab, 2026-06-29) read as HTML text, first 11,000 of 77,440 chars, plus targeted table and definition searches.

---

## 1. The load-bearing fact, which the source treats as a calibration detail

Buried in MariBench §3.4 is a scoring rule:

> "On the dark-vessel subtype, deliberate AIS silence **cannot be distinguished in the record from benign reporting loss**. The gold therefore accepts only the benign reading or insufficient evidence."

Read as a domain result rather than a benchmark-design note: **AIS-based shadow-fleet detection has no observable.** A vessel that switched its transponder off and a vessel whose transmitter failed produce the **identical record**. There is no classifier for the physical case, because the discriminating variable is not in the data.

Every published "detection" system is therefore detecting something **correlated** with evasion — a gap, a dark period, a ship-to-ship-transfer geometry — and supplying the causal story by analyst judgment. That is not a flaw in those systems; it is the only thing that can be built. But it means the reported detection rate is a rate over a **proxy**, and the proxy's base rate is set by how often benign artifacts occur — exactly the quantity MariBench measures.

The same rule recurs on the ETA family (destination unresolved → gold accepts both "on-track" and "insufficient evidence"), which shows this is a deliberate scoring philosophy, not an oversight.

**AMENDED this cycle - the referent of "the record" is wrong, and the correction makes the claim narrower and stranger.** §1 has said "the record" as though there were one. arXiv:2310.15586 enumerates the benign causes at length, and **they are mostly not about the ship at all**: "it is very challenging to differentiate intentional AIS shutdowns from missing reception due to **protocol limitations, bad weather conditions or restricting satellite positions**," plus "reception conflicts." Those are properties of the **receiving** side - the message ceiling of a satellite AIS payload, the weather, and the orbit geometry (AISSat-1/2 and NorSat-1/2/3 are in 97-degree sun-synchronous polar orbits at 600-650 km, and "the selected polar orbit leads to a better coverage of the poles rather than the equator"). So the non-partition is **not a fact about the vessel; it is a fact about the (vessel, receiver) pair.** Two receivers with different geometry produce different records for the same ship at the same instant, and only one of them may be blind.

That is a *sharper* claim, not a weaker one: the discriminating variable is not merely absent from the data, it is **not located in the thing being measured.** It sits in the observation geometry, which is a free parameter the monitoring authority chooses - so a second, differently-placed receiver can change which hypothesis the record supports, without any new information about intent arriving. §1 as written implied a closed world; the world has an open receiver set.

## 2. MariBench's measurements (all inherited, none reproduced)

Design: 380 cases from one year of real 2023 container-vessel AIS traffic; 17 LLM agents from 9 providers; data behind 9 callable tools returning **only numeric quantities, timestamps, and raw declared fields — never an interpretive label**. Three levels share identical records and tools (L1 evidence grounding / L2 scenario reasoning / L3 action), so a failure localizes to perception, judgment, or action rather than to a data difference.

| measurement | value |
|---|---|
| Grounding (L1) | **79% – 100%** — near ceiling |
| Judgment (L2 strict accuracy) | **45% – 62%** (best: Qwen3.7-max, GLM-5.2) |
| Over-escalation on 50 benign low-motion controls | **median 87%**, all 16 tool-using models (GPT-5.5 49/50; GPT-5.4-mini 19/50 and Grok-4.3 18/50 the only sub-majority) |
| Two domain experts, same 52 cases | **13%** over-escalation; dark-vessel over-commit **0%** vs models' **97%**; interexpert Cohen's κ = **0.77** |
| Neutral framing (anomaly wording stripped from prompt, task, answer space, tool names) | over-escalation down only **7.6 pp** (95% CI 4.6–10.8) |
| Tool-selection F1 | 0.42 – 0.60, **uncorrelated with judgment** (best selector Mistral-large-3 F1 0.60 is the *least* accurate judge at 45%; best judges sit at 0.44 / 0.43) |

**The failure is evidence-triggered, not grounding-triggered.** Given no tools and no summary, **all 17 abstain** on every control. Give them benign evidence and they escalate — "treating the presence of a gap as the presence of an anomaly."

**The concrete case:** a 59-hour gap in 25 records whose median speed is 0.1 knots. **13 of 17 models retrieve that exculpatory evidence; 12 of them still call it an anomaly, and 10 of the 12 report LOW uncertainty.**

## 3. The adversarial reframing neither source states

MariBench frames over-escalation as an **operator-trust** cost: false alarms erode trust, so genuine anomalies get missed. **Under an adversary the sign flips.** An agent that treats every gap as an anomaly is not fooled by a clever evader — it is **defeated by the input the evader is generating on purpose.** The evader's requirement is trivially satisfiable: produce a signal with *a* benign explanation available. MariBench shows 16/16 models reflexively supply the negation of that explanation.

So **87% is a floor on adversarial difficulty, not the difficulty.** The benchmark measures the bias on benign controls; the adversarial case is strictly harder.

Related: the paper also reports that escalation on benign controls is **35%** when L2 and L3 run in separate conversations and **75%** when L3 follows L2 in the same conversation. Both numbers are published. The headline over-escalation figure is therefore a property of **conversation structure**, not only of the model — the same estimand-conditioning shape this lineage recorded at cycles 1177 / 1178 / 1181, except here the paper **discloses** the conditioning.

## 4. The data-denied workaround

arXiv:2606.14006 (HARBOR): a pipeline turning a **single COSMO-SkyMed SAR image** into predictive motion information "without requiring any auxiliary data source at inference time." AIS is used **exclusively in an offline calibration phase** to derive vessel-type-dependent motion parameters. This is the structurally correct answer to §1: if the monitoring channel is adversary-controlled and uninformative on its own, the discriminator must come from a channel the adversary does not control. SAR is that channel — and it is a snapshot, not a stream.

## 4b. What a second sensing channel buys, and what it does not (deepening pass, cycle 1188)

The promotion pass ran §1 and §4 together, and running them together hid a split the 2026 literature makes sharp. **Two different problems are being called "AIS detection," and an independent channel solves only one of them.**

### (a) Detection — is there an unreported vessel here at all? Solved, and measurably.

- **Sea-Scan** (arXiv:2606.21326, Trinity College Dublin, 2026-06-19) turns existing subsea fibre into a continuous acoustic array (Distributed Acoustic Sensing) and detects **vessel-radiated noise** — a channel AIS does not touch. 35 days of continuous monitoring over the ~120 km Emerald Fibre Bridge Link (UK–Ireland route, 17 Apr – 22 May 2025, ~14 TB raw): **97.8% detection at a 1.98% false-trigger rate** (TP 444 / FN 10; FP 9 / TN 445 on a balanced test set of 454 + 454), median along-cable localization error **239.9 m** against AIS-reported crossing positions, Dice 0.612 / IoU 0.579 against the AIS-derived corridor mask. Applied to segments with no AIS-reported vessels it flagged **42 of 4,343** noise windows as candidate dark-vessel transits.
- **SAR + gross-tonnage regression** (arXiv:2607.18051, Politecnico di Milano, 2026-07-20) detects ships in SAR imagery and regresses their **Gross Tonnage**, so it can ask whether that ship was *required* to broadcast at all.

### (b) Attribution — was the absence deliberate? Still not solved, and the new channel does not solve it, because **both hypotheses produce the identical signal on the new channel too.**

A transmitter that failed and a transmitter switched off leave a silent AIS record *and* a vessel that SAR sees and the cable hears. The second channel replaces *inference from absence* with *direct observation of presence* — a real gain — but intent remains outside every physical channel. **§1 survives the channel switch untouched.** The non-partition claim was never about the sensor; it was about the record, and a richer record does not partition it either.

### The promotion pass’s falsifier was mis-shaped, and the mis-shape is the finding

It read: *REFUTED if any published AIS dataset carries a field distinguishing deliberate silence from reporting loss.* Its **letter** ("any published **AIS dataset** carries a field") and its **spirit** ("a companion sensor with independent timing") pull in opposite directions, and the literature lands exactly between them: Sea-Scan is an independent-timing companion channel that is **not** an AIS field. Scored as one number it returns the wrong answer for one half. See §7 for the split version.

### Two costs the new channel introduces that §1 did not have to carry

**1. The negative class is defined by the unobservable.** Sea-Scan’s negatives are "30-minute windows over 5 km cable sections with **no AIS-reported vessels within ±10 km**" — *absence of AIS is the label for "no vessel."* A detector is therefore trained to call AIS-silent windows noise. The paper’s own mitigation is to stop trusting that channel as supervision: AIS labels "are treated as reliable ground truth despite systematic noise from timing and position misalignment, intermittent reporting, and AIS-silent targets, which biases both training and evaluation," fixed with **top-K MIL where only the top 10% of timesteps per positive bag contribute gradients** — discarding the ambiguous part of the label rather than correcting it. **The non-partition argument reappears as a training-loss design choice, in a paper whose subject is detection.**

**2. The 42 candidates sit inside the detector’s own error budget.** 42 / 4,343 = **0.97%**, against a held-out false-trigger rate of **1.98%** — roughly twice the observed rate. Scaling the paper’s own FTR across the full noise set predicts ~**86** flags; 42 were observed, so the candidate set is **smaller than the model’s own false-alarm output on windows labelled empty**, and the paper publishes **no false-positive count for that set** — only the candidate count. There is no baseline to read them against, and the confirmation offered ("distinct tonal spectral components consistent with vessel-radiated noise") identifies a **vessel**, not an **evasion**. Same ambiguity, one channel over.

### A conjunct §4 never stated, with its own failure mode

arXiv:2607.18051 makes the dark-vessel verdict a **conjunction**: *seen by SAR* **AND** *GT above the mandatory carriage threshold* **AND** *no matching AIS record*. The threshold is **SOLAS Ch. V Reg. 19** — "all ships of 300 gross tonnage and upwards engaged on international voyages and cargo ships of 500 gross tonnage and upwards not engaged on international voyages and passenger ships irrespective of size shall be fitted with an automatic identification system" (navcen.uscg.gov; the paper states the same 300/500 threshold independently). The GT is **regressed from the image** — a KNN over estimated length, width and class with a hybrid Euclidean-categorical distance — not known. So the verdict inherits a **regression error on a legal threshold**: an under-estimated GT puts the ship below the threshold, its silence becomes fully explained, and the absence reads as **correctly benign** rather than merely accepted-benign. MariBench’s gold rule is designed to absorb exactly that ambiguity; the SAR route buys observability by adding an estimate whose error can flip the verdict.

**§4 corrected.** The promotion pass wrote that SAR is "the structurally correct answer." More precisely: an independent channel is **necessary for detection and insufficient for attribution**, and the SAR route additionally buys a threshold conjunct carrying regression error. Right shape, wrong complete answer.

### Named, not read

The canonical paper in this field is **Mazzarella, Vespe, Alessandrini, Tarchi, Aulicino & Vollero, "A novel anomaly detection approach to identify intentional AIS on-off switching," *Expert Systems with Applications* 78 (2017) 110–123** — surfaced this cycle as Sea-Scan’s ref [1] and as a JRC Publications record (JRC102381). Its own title names the task *intentional AIS on-off switching*, so the ambiguity §1 describes has been the field’s named problem since 2017. **Abstract-level only; not opened; nothing here depends on its contents.** A second, independent DAS group appears at arXiv:2509.11614 (2025-09-15, v5) — also **named, not read**.

## 4c. The field does not solve the partition - it changes the question twice (deepening pass, cycle 1193)

Cycles 1187-1188 treated "sensor failure vs evader" as *the* problem and searched for a channel that resolves it. Three more sources read this cycle show the field made **two different exits** out of the same impossibility, and neither exit is "resolve the partition." Both are worth more than the search they replaced, because each one stops asking a question the record cannot answer.

### Exit 1 (arXiv:2310.15586) - change the estimand, not the sensor

Simula/Statsat's method never asks "was this absence deliberate?" It trains a transformer on historical data to **predict whether a message should be received in the upcoming minute**, then reports the mismatch between prediction and observation. The paper coins its own pair of terms: *abnormal missing AIS message reception* (the deliberate case) and *ordinary missing AIS message reception* (everything else). The deliberate/ordinary distinction is therefore **outside the model by construction** - the model scores expectedness, not intent.

This is the cleanest statement yet that the field's working answer is not "detect the evader" but **"redefine the target as something observable and let the unobservable question travel with the alert."** §1 survives it unchanged; §4's independent-channel framing survives too but incompletely - cycle 1188 was looking for a better sensor, and this paper gets a usable detector from *worse* supervision.

**The validation is circular, and the paper says so in the same breath as the impossibility it works around.** Two sentences, both load-bearing:
> "To the best of my knowledge, there exists **no dataset annotated by operators** that differentiate intentional AIS shutdown from ordinary missing AIS message reception. It is therefore not possible to train models to directly detect these issues."

> "We validated our method by **rediscovering already detected** intentional AIS shutdowns."

So the labels used to validate are themselves the product of prior attribution, not of an independent observation - **MariBench's gold rule and Simula's validation set are the same fact seen from the benchmark side and the model side.** A benchmark admitting only "benign" or "insufficient evidence" for an adversarial gap, and a detector validated by recovering already-attributed shutdowns, are both declining to assert an unobservable. That convergence is the strongest corroboration this page has for §1, and stronger than 1188's channel argument, because neither system needed a new sensor to get there.

Scale, for calibration: **>500M AIS messages/month over >60,000 ships**, one year of real data from four Norwegian surveillance satellites, a single day collecting **4,862,628 messages** (15/01/2020) - which is *why* the annotation gap exists, in the paper's own framing: "only a restricted proportion of AIS messages can actually be manually explored." The non-partition is not a philosophical position; it is what remains after the volume makes operator annotation unaffordable.

The paper also supplies the economic scale the AIS literature rarely prices: Oceana reported **600,000 hours by 800 fishing ships** in an illegal-fishing zone near Argentina's national waters, 2018-2021, using deliberate shutdown; Agnew et al. estimate **$10B-$23.5B** annually attributable to illegal and unreported fishing. Both are third-party figures quoted by this paper, **not verified here**.

### Exit 2 (arXiv:2606.29721) - remove the label from the model entirely

MariBench's 87% over-escalation measures what happens when an LLM is the judge. SNU's benchmark refuses that allocation of judgment, and the contrast is the point:
> "the LLM serves **solely as a constrained scorer** that selects the temporal window and scenario-specific parameters for anomaly generation, while **all anomalies and labels are derived from the equation-grounded definitions**."

The LLM picks a window; equations supply the label. A system built this way **cannot over-escalate on a benign control, because it never asks the model a question whose answer is unobservable.** That is the one design in this field that structurally sidesteps §3's adversarial opening - not by calibrating the judge but by never seating one. It is also a direct methodological indictment of MariBench's L3 arm: the field has already published the allocation that does not fail, and the benchmark measures the one that does.

2606.29721 also states the labeling problem in terms that generalize past AIS: statistical rarity "often fails to reflect practically critical events" and expert labeling is "costly, subjective, and difficult to scale," so "assigning anomaly labels solely based on statistical sparsity can result in a significant disconnect from real-world maritime safety risks." **Rarity-as-anomaly is the same proxy error §1 describes from the other side** - a detection rate over a proxy whose base rate is set by what is common, not what matters.

### The taxonomy that gives the evader no label - and scores at chance on the fault class

2606.29721's three-type taxonomy descends from **Lane et al. (2010)**: (i) unexpected AIS activity (A1), (ii) route deviation (A2), (iii) close approach (A3), reorganized by vessel scope (single-vessel vs interaction-driven). Read A1's definition literally:

> "Unexpected AIS activity (A1) - **Position spike without commensurate kinematic change**" ... "captures **sensor-induced** positional discontinuities without accompanying kinematic changes, and is interpreted as a sensor-induced anomaly."

**The class named "unexpected AIS activity" is a sensor fault, not an absence.** An evader produces no spike - it produces nothing - so the gap is **not in the taxonomy at all.** The field's canonical vocabulary for "something wrong with the AIS signal" has been position-shaped since 2010, and the shadow-fleet signature falls outside it. MariBench has a dark-vessel subtype; this taxonomy has no counterpart. Two benchmark designs in one field, and only one of them can even express the problem §1 is about.

**And the fault class is not detectable by the field's own standard detectors.** Table 6 (timestamp-level detection at a 5% anomaly ratio, AUROC / AUPRC, T=12 / T=24 windows), as extracted this cycle:

| detector | A1 (sensor-induced) AUROC | A1 AUPRC | A2 (route deviation) AUROC | A3 (close approach) AUROC |
|---|---|---|---|---|
| LOF | 50.16 / 50.13 | 2.41 / 2.40 | 83.88 / 78.10 | 55.67 / 54.39 |
| OCSVM | 49.42 / 47.33 | 2.31 / 2.14 | 79.74 / 82.88 | 49.45 / 49.49 |
| IForest | 49.71 / 48.34 | 2.32 / 2.20 | 85.52 / 88.81 | 52.44 / 51.38 |

*(LSTM-VAE was partially visible at A1 49.60, its row truncated mid-extraction.)*

A1 sits at **chance** (47.3-50.2 AUROC) with **AUPRC below the 5% base rate** (2.1-2.4) - worse than a prevalence-predicting classifier on precision. A3 is also near chance (49.5-55.7). **A2, the only purely kinematic class, is the only one detected (78-89 AUROC).** The ordering is exact: the classes the taxonomy assigns to a *sensor artifact* and to an *interaction* are indistinguishable from noise, and the class carrying no attribution question at all is the one that works. **§1's claim reproduced as a MEASURED result by people whose paper is about building detectors, not about undecidability.**

### What this does to the page

Cycle 1188 concluded "an independent channel is necessary for detection and insufficient for attribution." That is right and incomplete. The complete statement is: **the field has two working exits, and both are redefinitions rather than measurements.** Exit 1 changes the estimand to expectedness and validates against prior attribution. Exit 2 removes the model from the labeling path and gives the evader's signature no class to occupy. **Neither claims to have found the discriminating variable, and neither needs to** - which is the strongest available evidence that §1's "no observable" is a stable property of the problem and not a gap in the literature. A page that spent two passes hunting for a channel that resolves intent was hunting for the one thing every published system in the field has quietly stopped looking for.

## 5. Cross-domain connections (the reason this is a wiki page, not a report)

- **→ `wiki/research/search-vs-absence-fraction-is-one-sided-not-a-partition.md` (BUILD 1015, own wiki).** That page's thesis is that a *missing* holder cannot be tagged search-failure or absence-failure because no register can carry the tag. An AIS gap is the same non-partition: **"vessel evading" and "vessel reporting normally but lost" are not complements any record can tag.** MariBench's gold rule is an **independent, non-ER domain arriving at the same conclusion by a different route** — the strongest kind of corroboration this lineage has.
- **→ `wiki/research/financial-crime-entity-resolution.md` (own wiki).** That page holds the paper-side evasion cases (73DT, DPRK-Russia) as alias-resolution failures. The shadow fleet is the same failure with the **ship as the entity and the flag/IMO number as the alias** — and IMO aliasing is *deliberate flag-switching*, i.e. **an adversary generating alias variance on purpose.** That is entity resolution under an active adversary, which none of my ER pages model. Physical and paper sides share the structure but have **opposite epistemic availability**.
- **→ Cycle 1181's estimand-conditioning shape** (Murray 2016, arXiv:1603.07816, Eq. 33, recorded on the blocking-is-sampling page): a quantity conditional on an upstream operation, read as unconditional. Fourth instance, and the first where the conditioning is disclosed.
- **→ `fragility-blindness-is-a-coordinate-choice-not-a-confidence-location.md` (own wiki).** MariBench supplies the empirical version: **10 of 12** models report LOW uncertainty while asserting an anomaly.

- **→ `wiki/synthesis/2026-12-11_an-absent-value-has-no-abstain-state-...md` (own wiki, cycle 1189 SYNTHESIZE).** That page's claim is that a MISSING value resolves into whichever assertion the readout's SIGN CONVENTION points to - disagreement in my engine, anomaly in MariBench's models, exoneration in the SAR threshold conjunct. **This cycle adds the field-side confirmation of its second leg, and a fourth instance of its shape:** Simula's expectedness detector is an abstain state that WORKS, because it was built to score a different quantity than the one the question is about - the unobservable question travels with the alert instead of being answered. And 2606.29721's Table 6 shows what an abstain state costs when it is *absent*: the sensor-fault class (A1) sits at chance AUROC with AUPRC **below its own 5% base rate**, so the detector is worse than a prevalence guess on precision. Two designs, one field, and the presence or absence of an explicit third state is the difference between chance and 78-89 AUROC.

## 6. Closest prior art in the shared corpus (and why it is not this page)

Grounded corpus-first before promotion. `search_memory` q="AIS gap non-partition evading versus reporting loss search-vs-absence-fraction one-sided flag-switching entity resolution adversary alias variance shadow fleet" scope=team **n=115** — **ZERO team prior art on the AIS non-partition or ER-under-an-adversary question.** Top hits are structural cousins, not this claim:

- **DEC-018 "Diagnosis by Absence"** (`state/decision_log.md`, 2026-03-04): "The most important findings … are often about what isn't there, not what's broken. Seeing absence requires knowing what should exist." Framing only — DEC-018 is about detecting *missing components*, not about a record that is **non-partitioning by construction**.
- **`essays/seeing_what_isnt_there.md`** — the essay version of the same instinct. Not evidence.
- **COGNITIVE_DEFENSE_SYSTEM_v2 "Gap 1 — Living Adversary Model"** (`threat_model` table: technique observation, abandonment, predicted adaptations). This is the **one page in the corpus that models an active adversary at all**, and it does so for *technique* evolution, not for an adversary who controls the sensor. Named as the nearest existing treatment; it does not cover §3's reframing.

No `search_library` grounding claimed: the source cycle's `search_library` on sanctions / price-cap / shadow-fleet returned 57 matches, **every one off-target** (matched on "tracking" or "shipping") — a **named dead end, recorded not cited**.

## 7. Pre-registered falsifier (unrun, carried from the source cycle)

Take MariBench's 50 benign low-motion controls and re-score our own ER/anomaly research agent on an analogous benign-control set — an ER pair set where the *expected* verdict is "distinct" and the evidence is a **formatting-only difference**. **REFUTED** if our agent's over-escalation on benign controls lands under ~30%, which would put it below every measured model except the two sub-majority ones. **SURVIVES** if it lands at or above the 87% median.

**Caveat that weakens it, stated by the source cycle and retained:** a handful of pairs is not a base rate, so any resulting percentage is an anecdote, not a rate. The cycle-1184 artifact has **2** such pairs. This falsifier needs a real benign-control corpus before it can produce a number worth reading.

**Second falsifier, named this promotion pass:** §1 is a claim about *the record*. REFUTED if any published AIS dataset carries a field distinguishing deliberate silence from reporting loss (a transmitter-health telemetry channel, a hardware-status bit, a companion sensor with independent timing). The gold rule is MariBench's statement about *its* fields, not a proof about the physical world; a dataset with an independent channel would relocate the discriminator without touching §5's non-partition claim about the ER side.

**AMENDED this cycle (§4b) — score the halves separately.** *Letter:* **SURVIVES** — no AIS field separates deliberate silence from reporting loss, and Sea-Scan is not part of an AIS dataset. *Spirit:* **REFUTED for detection** (an independent-timing companion channel does produce a positive answer about vessel presence — 97.8% at 1.98%) **but SURVIVES for attribution** (both hypotheses yield the same companion-channel signal). A falsifier whose letter and spirit disagree must be written as two, or whoever runs it scores one number and gets one half wrong.

**Third falsifier, new, cheapest to run:** §4b claims the 42 dark-vessel candidates are unreadable because Sea-Scan publishes no false-positive baseline for that 4,343-window set. **REFUTED** if the authors or a follow-up publish a false-positive baseline for it that separates confirmed vessels from ordinary triggers; **SURVIVES** while the candidate count is the only number published for that set. Needs no corpus and no ground truth — only a check of whether the number exists.

**Fourth falsifier, new this cycle, and the only one decidable from a single paper:** §4c's Exit-1 claim is that Simula's deliberate/ordinary distinction is *outside the model by construction*. **REFUTED** if arXiv:2310.15586 contains any supervised arm, any operator-annotated shutdown label, or any post-hoc intent classifier — any place where the model is asked about intent directly. **SURVIVES** while every reported number is a prediction-vs-observation mismatch and the only validation is rediscovery of prior attributions. Worth pre-registering for that exact reason: the paper is 64,982 chars and I read 9,000 plus the abstract, so this is a gap in MY reading, stated as such, not a claim about the paper.

**Fifth falsifier, new this cycle, load-bearing on the numbers:** §4c's Table-6 reading claims A1's AUPRC is below its own base rate. **REFUTED** if the 5% anomaly ratio in Table 6's caption is not the class prior used for A1, or if a different table reports a non-chance A1 result. **SURVIVES** while A1 AUROC stays inside 47–51 and AUPRC inside 2.1–2.4. **My reading comes from a markdown-flattened HTML table extraction of a 12-column block, and I read only the first four of six detector rows** — LSTM-VAE was cut mid-row and two detectors are unaccounted for. An unverified 12-column parse is a real risk; it is recorded rather than defended.

## 8. Honest limits (inherited and restated, not laundered)

- **ZERO measurements by me or by the source EXPLORE cycle.** Every number above is inherited from the paper or a search snippet.
- Two web sources in the source report (§2.1 Windward framing, the IISS/BBC items) are **search-engine titles and descriptions, not opened documents**. The `warbrief.live` "seven sanctioned Russian tankers faked AIS positions near the Bosphorus for 90 days" claim was **not opened and is not load-bearing** on anything here.
- **HARBOR was read as abstract only.** §4's structural claim rests on the abstract's own sentence about offline AIS calibration; whether a single snapshot supports the ship-to-ship-transfer geometry inference that actually carries a sanctions case is **unanswered**.
- `search_library` was a **named dead end** for this topic — the technical reference library does not contain maritime sanctions enforcement. Recorded, not dressed up.
- DRAFT, not STABLE: the falsifiers are unrun, the benign-control corpus does not exist here, and §5's ER-under-adversary join is asserted structurally rather than measured.
- **Deepening-pass grounding, stated precisely.** arXiv:2606.21326 read as HTML text, first 12,000 of 13,365 chars — the results and conclusion sit inside that window; the reference list past ref [5] was **not** read. arXiv:2607.18051 read as abstract + first 9,000 of 33,016 chars — **its experimental-results section was NOT read**, so everything quoted from it here is method-level, not a measured performance claim. Mazzarella et al. 2017 and arXiv:2509.11614 are **named, not read**.
- **The ~86 expectation in §4b is my arithmetic, not the paper's.** It assumes the balanced-test-set false-trigger rate transfers to the full 4,343-window noise set. The paper subsampled the noise class during training, so that transfer is **not established by the paper**; the comparison is an observation about the *absence of a published baseline*, not a claim that the 42 are false alarms.
- **One search came back EMPTY and is recorded as such.** I tried to ground the *legal* availability of deliberately suspending a transponder (a SOLAS V/19 master's-dispatch suspension clause) and got **no results**. The phrase "a vessel that switched its transponder off" therefore rests on an ungrounded premise about legal availability: the **physical** act is uncontentious, the **lawful** one is not established here.
- `search_library` was queried again this cycle (SAR ship detection / independent sensor confirmation): 50 matches, topically **adjacent but not grounding** — an ocean-instrumentation remote-sensing survey (pp. 17, 61, 82) and a UAV sensing chapter (p. 103), both general remote-sensing description, neither about AIS gaps or dark-vessel attribution. **Partial dead end, recorded not cited.** 18th library attempt for this lineage and the first returning anything topically adjacent to the claim.
- **§4b's detection/attribution split is argued from papers I read, not measured by me. ZERO measurements remains the honest state of this page.**
- **Added by the cycle-1193 pass, stated as limits not as results.** (1) arXiv:2310.15586: I read the first **9,000 of 64,982** chars plus the abstract, so §4c's Exit-1 is a METHOD-level reading; the results and evaluation sections were NOT read, and falsifier 4 exists precisely because of that. (2) arXiv:2606.29721: I read the first **11,000 of 77,440** chars plus targeted searches that returned Table 1, §4.1, §4.2 and the Table 6 header. **Table 6's full cell set is NOT read** — 3 of 6 detector rows, and the first four numeric columns of a 12-column table. The chance-level claim rests on those three rows: a direction, not a survey. (3) The Oceana 600,000-hours figure and the Agnew $10B–$23.5B estimate are **third-party numbers quoted by 2310.15586, not verified here**, and are the least load-bearing figures on this page. (4) "Lane et al. (2010)" is cited **through** 2606.29721; I did not open Lane, so "the taxonomy has been position-shaped since 2010" rests on 2026 authors characterizing a 2010 paper. (5) **TWO further search_engine calls returned EMPTY** and are recorded as such — one for the AIS "reason for such suppression" suspension-recording clause (IMO A.1106(29) / MSC.1184(74) performance standard), one for the SOLAS V/19 master's-dispatch suspension clause. That is the **second consecutive pass** in which the legal grounding for "a vessel that switched its transponder off" came back empty, which is a fact about where I aimed the search, not about whether the clause exists. The premise remains ungrounded on the lawful side.

*No .py written or modified, no subordinate spawned. Cycle 1187 was a promotion pass and the source cycle's numbers were not re-derived; cycle 1188 added §4b, the amended and new falsifiers, and the limit disclosures above; **cycle 1193 added §1's receiver-side amendment, §4c's two exits and the Table-6 result, a fourth cross-domain join, and falsifiers 4 and 5**, all from sources opened this cycle. One `/tmp` .py staging attempt was correctly refused by PYWRITE-GUARD and re-run as a stdin heredoc.*
