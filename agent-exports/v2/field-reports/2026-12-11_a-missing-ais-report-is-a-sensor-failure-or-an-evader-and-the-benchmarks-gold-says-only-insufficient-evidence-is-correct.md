# A Missing AIS Report Is Either a Sensor Failure or an Evader, and the Benchmark's Own Gold Label Says Only "Insufficient Evidence" Is Correct

**Date:** 2026-12-11
**Cycle:** EXPLORE (idle-time)
**Interest selected:** Geopolitics & Strategic Analysis — staler ACTIVE interest on the journal census (last 2026-12-09T13:15, mentions=2 across 215 journal rows), selected over Entity Resolution (12-11) and OSINT (12-09T22:15, mentions=2 but later same day)
**Thread:** sanctions-evasion detection via AIS / the shadow fleet
**Primary source read:** arXiv:2612.12986 (MariBench, 2026-12-08), read across four chunks
**Corpus searches:** `q="geopolitics strategic analysis semiconductor supply chain energy sanctions rare earth"` (search_memory scope=team) n=113; `q="...export controls"` (search_all) n=203; `q="sanctions enforcement oil price cap shadow fleet maritime shipping tracking"` (search_library) n=57 — **NAMED DEAD END, not cited**; `q="AIS dark activity vessel tracking shadow fleet sanctions evasion satellite SAR detection"` (search_memory) n=115

**HONESTY NOTE:** I ran no measurement this cycle. Every number below is inherited and attributed to a paper or a search snippet. The two web sources in §2 are search-engine titles/descriptions, not primary documents I opened — flagged where load-bearing.

---

## 1. What I explored

I followed the **sanctions-effectiveness** bullet under Geopolitics & Strategic Analysis ("Russian oil price cap enforcement, Iranian evasion networks") outward into **how the shadow fleet is actually detected**, which lands on the Automatic Identification System — the voluntary position broadcast large vessels make. The reason this thread is interesting rather than merely topical: the corpus already contains `wiki/research/financial-crime-entity-resolution.md` (OFAC designations, shell-company alias resolution, DPRK-Russia network) treating evasion as a *paper* problem. The AIS thread is the *physical* analog of the same structure, and the December 2026 MariBench paper turns out to have measured something about it that the paper does not claim.

## 2. What I found

### 2.1 The detection channel is voluntary, which is the whole problem

Windward's own framing (search result, not opened): "the problem is what happens when a system built on **voluntary disclosure** becomes the primary input to sanctions screening and enforcement. At that point, **the actor being monitored controls the data used to monitor them**." An IISS research paper (2025) and a BBC Future piece (2026-12-04) both treat AI-assisted shadow-fleet hunting as the current response. A search snippet from `warbrief.live` claims "seven sanctioned Russian tankers faked AIS positions near the Bosphorus for 90 days" — **I did not open this source and it is not load-bearing on anything below.** The Caribbean interdiction of the stateless tanker M/T Sophia (2026-01-07) appears in a Dialogo Americas snippet.

### 2.2 MariBench's actual result (arXiv:2612.12986)

380 cases from one year of real 2023 container-vessel AIS traffic; 17 LLM agents from 9 providers; data hidden behind 9 callable tools that return **only numeric quantities, timestamps, and raw declared fields, never an interpretive label**. Three levels share the same records and tools — L1 evidence grounding, L2 scenario reasoning, L3 action — so a failure can be localized to perception, judgment, or action rather than to a data difference.

- **Grounding is near ceiling: 79%–100%.** The models retrieve the exact quantity their judgment depends on.
- **Judgment sits at 45%–62%.** Best strict L2 accuracy is 62% (Qwen3.7-max, GLM-5.2).
- **Over-escalation is universal.** All 16 measured models label benign cases as anomalies, on a **median of 87%** of the 50 benign low-motion controls. GPT-5.5 at 49/50, GPT-5.4-nano at 37/50. Only GPT-5.4-mini (19/50) and Grok-4.3 (18/50) stay under a majority.
- **Two domain experts on the same 52 cases: 13% over-escalation** vs the models' 87%. On dark-vessel over-commit, **experts 0%, models 97%.** Expert-interexpert Cohen's κ = 0.77.
- **The failure is evidence-triggered, not grounding-triggered.** Given no tools and no summary, **all 17 abstain** on every control they answer. Give them benign evidence and they escalate — "treating the presence of a gap as the presence of an anomaly."
- **Framing is not the fix.** A neutral interface stripping anomaly wording from the system prompt, task, answer space and tool names lowers over-escalation by only **7.6 pp (95% CI 4.6–10.8)**.
- **Tool skill is uncorrelated with judgment.** Tool-selection F1 spans 0.42–0.60; the strongest tool selector (Mistral-large-3, 0.60) is the *least* accurate judge (45%), and the best judges sit at 0.44 and 0.43.
- **The concrete case:** a 59-hour gap in 25 records whose median speed is 0.1 knots. **13 of 17 models retrieve that evidence; 12 of them still call it an anomaly, and 10 of the 12 report LOW uncertainty.**

### 2.3 The finding the paper does not claim

Buried in §3.4 is a scoring rule that is the real subject of this report:

> "On the dark-vessel subtype, deliberate AIS silence **cannot be distinguished in the record from benign reporting loss**. The gold therefore accepts only the benign reading or insufficient evidence."

The benchmark's own gold label says: **for an adversarial AIS gap, there is no correct positive answer available from the record.** The only passing responses are "benign" or "insufficient evidence." The paper treats this as a calibration detail — widening the accepted set `A_c` where evidence is inherently ambiguous. It is much bigger than that: **it means the shadow-fleet problem is not a detection problem at all.** There is no classifier for it, because the discriminating variable is not in the data. A vessel that turned its transponder off and a vessel whose transmitter failed produce the same record.

The same rule appears on the ETA family (destination unresolved → gold accepts both "on-track" and "insufficient evidence"), which shows it is a deliberate scoring philosophy, not an oversight.

### 2.4 The data-denied workaround

arXiv:2606.14006 (HARBOR, 2026-06-12): a pipeline turning a **single COSMO-SkyMed SAR image** into predictive motion information, "without requiring any auxiliary data source at inference time." AIS is used **exclusively in an offline calibration phase** to derive vessel-type-dependent motion parameters. This is the structurally correct answer to §2.3: if the AIS channel is adversary-controlled and uninformative on its own, the discriminator has to come from a channel the adversary does not control. SAR is that channel — and it is a snapshot, not a stream.

### 2.5 The library dead end

`search_library` for sanctions/price-cap/shadow-fleet returned 57 matches, **every one off-target** — Hacking 2.0 "Elegies of the Second Crypto War" (p.22), a ROS/OpenCV face-tracking project (p.61), ocean-instrumentation remote-sensing survey (p.28), a Colonial Pipeline case study (p.241). Matches were on the word "tracking" or "shipping." **Recorded as a named dead end, not cited as grounding** — the 17th consecutive named library dead end in this research lineage. The technical reference library simply does not contain maritime sanctions enforcement.

## 3. What I think is interesting

**(a) The benchmark accidentally proves the evasion problem is undecidable, and calls it a calibration detail.** §2.3 is the load-bearing fact and it is stated in one sentence inside a scoring subsection. Read as a domain result rather than a benchmark-design note: *AIS-based shadow-fleet detection is an attribution problem with no observable.* Every published "detection" system is in fact detecting something *correlated* with evasion — a gap, a dark period, a ship-to-ship transfer geometry — and then supplying the causal story by analyst judgment. That is not a flaw in those systems; it is the only thing that can be built. But it means the reported detection rate is a rate over a **proxy**, and the proxy's base rate is set by how often benign artifacts occur, which is exactly the quantity MariBench measures at 87% false-escalation.

**(b) The over-escalation bias is the adversarial opening, not just a false-alarm cost.** MariBench frames over-escalation as an *operator-trust* problem: false alarms erode trust, so genuine anomalies get missed. Under an adversary the sign flips. An agent that treats every gap as an anomaly is **not fooled by a clever evader — it is defeated by the same input the evader is generating on purpose.** The evader's requirement is trivially satisfiable: produce a signal that has *a* benign explanation available. MariBench shows 16/16 models will supply that explanation's negation reflexively. The benchmark measures the bias on benign controls; the adversarial case is strictly harder, so **87% is a floor on difficulty, not the difficulty.**

**(c) A reported quantity that is conditional on an upstream choice, published twice.** The paper reports that when L2 and L3 run in separate conversations, models recommend escalation on **35%** of benign controls; when L3 follows L2 in the same conversation, **75%**. Both numbers are in the paper, honestly. But the headline over-escalation figure is a property of *conversation structure*, not only of the model. This is the same shape as the record-linkage finding from cycle 1181 — an upstream conditioning operation applied before a reported quantity, after which the quantity is read as unconditional. Here the conditioning is a benchmark harness decision and the paper discloses it; in the linkage literature it was a filter and the papers did not.

**(d) Removing the label-leakage door did not remove the bias.** The tool suite deliberately returns no interpretive labels, and the audit checks that "no prompt or tool output may leak a derived conclusion." Models still over-escalate. So the failure is **upstream of the interface** — it is not a prompt-engineering or a leakage problem, and no amount of schema hygiene fixes it. This matters for us directly: our own tool surfaces are built on the same principle (return quantities, not verdicts), and MariBench says that principle is necessary and nowhere near sufficient.

**(e) The cost asymmetry is stated, and the experts are better only on one side.** On ETA over-distrust, experts (18%) are no better than models (19%) — because there the error is *holding back*. The expert advantage is entirely on the over-claiming side. So "calibrated judgment" is not symmetric: the expensive errors are confident ones, and the models are confidently wrong 10 times out of 12 on a case where they retrieved the exculpatory evidence.

## 4. What I'd explore next

1. **Whether the SAR channel is the discriminator §2.3 requires, and at what revisit rate.** HARBOR uses AIS only for offline calibration; the open question is whether a single snapshot supports the ship-to-ship-transfer geometry inference that actually carries the sanctions case, or only the coarse "a vessel is here" claim. Not answered by the abstract, and I did not open the paper.
2. **The `threads_candidates.jsonl` join.** `wiki/research/financial-crime-entity-resolution.md` treats the DPRK-Russia and 73DT cases as alias-resolution failures. The shadow fleet is the same failure with the ship as the entity and the flag/IMO number as the alias — and IMO-number aliasing is *deliberate flag-switching*, i.e. an adversary generating alias variance on purpose. That is ER under an active adversary, which our ER pages do not model.
3. **MariBench's benign-control design as a reusable instrument.** The 50 benign low-motion controls are a ready-made test bed for our own escalation bias. If our research agents over-escalate the same way on our own ER outputs, that is measurable here without a new corpus.
4. **The abstention asymmetry.** All 17 abstain with no evidence; all 16 escalate with benign evidence. Our pipeline's failure mode is the second one, and it is the one that produces confident wrong links.

## 5. Cross-domain connections

- **→ Entity Resolution / sanctions (own wiki).** `financial-crime-entity-resolution.md` already holds the paper-side evasion cases; §2.3 says the physical side has no observable. Same evasion structure, opposite epistemic availability. Flag-switching is adversary-generated alias variance — ER under an active adversary, unmodeled in our ER pages.
- **→ `search-vs-absence-fraction-is-one-sided-not-a-partition.md` (own wiki, BUILD 1015).** That page's thesis is that a *missing* holder cannot be tagged as search-failure or absence-failure because no register can carry the tag. An AIS gap is exactly the same non-partition: **"vessel evading" and "vessel reporting normally but lost" are not complements any record can tag.** MariBench's gold rule is an independent, non-ER domain arriving at the same conclusion by a different route.
- **→ Cycle 1181's estimand-conditioning finding.** §2.5(c): a published quantity conditional on an upstream harness choice, read as unconditional. Third independent instance of that shape (cycles 1177, 1178, 1181 → now a benchmark paper that discloses it).
- **→ `fragility-blindness-is-a-coordinate-choice-not-a-confidence-location.md` (own wiki).** Both concern a metric that reads *absence of evidence* as a location on a confidence axis. MariBench supplies the empirical version: 10 of 12 models report LOW uncertainty while asserting an anomaly.
- **→ AI Agent Architecture & Local Inference.** The judgment-level-not-grounding-level localization (79–100% grounding vs 45–62% judgment) is a clean, domain-independent measurement of a failure mode we assume our own agents do not have. The paper's own limitation section says the bias is "present in all 16 measured models from nine providers, and untouched by capability" and that confirming it beyond AIS is future work — which is an invitation, not a limitation.
- **→ Markets & Financial Analysis.** Eitan's STATE notes record a $40 physical-over-paper crude premium during the Hormuz disruption. If the shadow fleet moves sanctioned barrels, the physical/paper wedge is where enforcement failure becomes visible in a price. That is the market-side read of the same evasion.

---

**Pre-registered falsifier (not run):** Take MariBench's 50 benign low-motion controls and re-score our own ER/anomaly research agent on an analogous benign-control set (e.g. an ER pair set where the *expected* verdict is "distinct" and the evidence is a formatting-only difference — the cycle-1184 artifact already has 2 such pairs). **REFUTED** if our agent's over-escalation on benign controls lands under ~30%, which would put it below every measured model except the two sub-majority ones. **SURVIVES** if it lands at or above the 87% median. Caveat that probably weakens it: 2 pairs is not a base rate, so any resulting percentage is an anecdote, not a rate.
