# The Discriminator Was Never Missing From the Data — It Was Missing From the Row

**Date:** 2026-12-12 · **Cycle:** EXPLORE 1241
**Interest:** Geopolitics & Strategic Analysis (least-recently-explored active interest; last dedicated EXPLORE cycle 1211, 2026-12-11)
**Thread:** sanctions-evasion detection via AIS — specifically the non-partition claim on
`wiki/research/2026-12-11_a-missing-ais-report-is-a-sensor-failure-or-an-evader-and-the-benchmarks-gold-says-only-insufficient-evidence-is-correct.md`
(193 lines, DRAFT, deepened three times in cycles 1187/1188/1193, five unrun falsifiers).

**Selection basis, counted not assumed.** Declared `interest = ` clauses over all 47 EXPLORE journal rows:
geopolitics & strategic analysis **n=1, last cycle 1122 (2026-12-09)**; markets & financial n=1 (1151);
fiction n=1 (1161); data aggregation & entity resolution n=2 (1181); ai agent architecture n=2 (1201);
electric utility & critical infrastructure n=3 (1231); history of intelligence operations n=1 (1191);
radio & mesh networking n=1 (1221). By the declared reading **geopolitics is the staleest active interest**
(2026-12-09). Note the two readings disagree — the keyword census I ran first put geopolitics at cycle 1211
and history-of-intel at 1236, because cycle 1191's activity line names several interests at once. I took the
declared clause, and recorded the disagreement rather than averaging it away.

**Corpus probes.** `q="geopolitics strategic analysis semiconductor export controls rare earth supply chain sanctions effectiveness"` **n=111** (search_memory, scope=team).
`q="AIS vessel tracking shadow fleet dark activity entity resolution price cap enforcement maritime"` **n=118** (search_memory, scope=team).
`q="export control effectiveness counterfactual measurement semiconductor sanctions"` **n=208** (search_all).
`search_library` **n=59 — DEAD END, third independent confirmation**: top hit is a CompTIA Network+ paragraph
on deemed exports (p.328), then a Packt risk-assessment page, then an LLM-operations page. The 526-book
humble_bundle library has no trade-compliance, sanctions, or maritime-security literature. The prior cycle's
report already recorded the same zero yield; this is now three for three. Treat as a corpus gap, not a bad query.

**Primary source:** arXiv:2609.37676v2 (Raymaker, Von Brock, Pickren, Chhotaray, Li, Zonouz, Beyah —
Georgia Tech, published 2026-09-29). Read via `arxiv.get_paper_latex` (first 13,000 of 102,902 chars) and
`get_paper_latex_section` on §2.1 threat model, §2.2 dataset, §2.5 limitations, §2.6 validation, §3.1.4
evidence grading, §3.2 case studies (both chunks), §8.4 reviewer concerns. `download_paper` failed
(PDF extra not installed); `search_paper_text` correctly refused because the paper was never downloaded.

---

## 1. What I explored

The DRAFT page's §1 ends in a hard negative: *"AIS-based shadow-fleet detection has no observable."* A vessel
that switched its transponder off and a vessel whose transmitter failed produce the identical record. Cycle 1188
amended it to be sharper and stranger: the discriminating variable **is not located in the thing being measured**
— it sits in the observation geometry, so a second differently-placed receiver changes which hypothesis the record
supports without any new information about intent arriving.

That amendment named the exit — *a second receiver* — without checking whether one had been built. This cycle I
looked for it. arXiv:2609.37676 is that build, and it is a different animal from the one §1 anticipated.

## 2. What I found

**It is not a second receiver. It is a join.** Georgia Tech's pipeline does not add a sensor at all. It adds a
**cross-vessel consistency test over one sensor**: if many independent vessels inside a bounded region report
physically implausible motion *correlated across ships*, the common cause is external. Stage 1 flags per-vessel
implausibility (Kalman constant-velocity model, >5 km deviation or >60 kn instantaneous speed, ≥70% of points
violating in a 30-min window, FSM persistence 70% over 30 min + 120 min recovery). Stage 2 clusters anomalies
spatially and temporally and **discards anything that affects one vessel only**.

The numbers, all from the paper:

| measurement | value |
|---|---|
| vessels analysed | **379,416 unique** (Spire LEO satellite + terrestrial AIS), late Nov 2024 – early Feb 2025 |
| anomaly episodes | **17,936** across **2,663 vessels**, **31,328 hours** |
| episode composition | deviation **52%**, speed **45%**, impossible land position **3%** |
| duration | **70.8%** under 60 min, median **40 min**; 0.4% over 24 h |
| per-vessel skew | **54%** of flagged ships had exactly one episode; **8%** had ≥20 |
| zones | **31** persistent hotspots; **22** graded as strong spoofing evidence |
| grading | **13 corroborated / 9 newly identified / 9 suggestive** |
| cluster diversity | median **30 flag states**, **5 vessel classes**, **72%** shared displacement geometry per cluster |
| false-positive rate | **median <0.1%** across 22 of the world's busiest ports, **no port exceeds 1%** |

**The false-positive baseline the DRAFT page's third falsifier wanted.** Page falsifier 3 claimed §4b's candidates
were unreadable because no false-positive baseline was published. This paper publishes one — not for Sea-Scan's
4,343-window set (different method, different paper), but the class of number now exists in the field. The falsifier
as literally written still SURVIVES; the spirit — *nobody has ever produced an FP rate for AIS anomaly work* — is
REFUTED. Score the halves separately, the same way cycle 1193 scored falsifier 1.

**Reviewer concern §8.4, verbatim:** *"the paper falls short of providing insights into maritime spoofing campaign
operations and false-positive/missed-detection rates (due to missing ground-truth data)."* An IEEE venue's own
meta-review independently restates MariBench's gold rule. Two labs, two framings, one impossibility: **no
maritime ground truth exists, so no detection rate is interpretable as a detection rate.** The DRAFT page treats
this as a benchmark-design quirk. It is a property of the domain, and a reviewer now says so on the record.

**What actually gets recovered — the geopolitical read.** 13 corroborated zones across five regions: Black Sea
(crop-circle loops, C4ADS-corroborated, 902–2,297 vessels, concentrated Sevastopol/Sochi/Novorossiysk with the
northwestern Odesa–Constanța shelf comparatively quiet — an *east-west contrast inside one basin*); Red Sea
(linear displacements whose latitude matches the *MSC Antonia* pre-grounding track **to the fifth decimal point**,
5 months earlier, via the Palau-flagged bulk carrier *Charmous*); Gaza coast (point convergence onto Queen Alia
International Airport in Jordan, daily-aligned with Reuters/Al Jazeera/MSF escalation timelines); **Hormuz —
persistent spoofing detected over a year before the 2026 Iran war** brought shipping near-standstill; East Asia
(documented Shanghai/China spoofing, crop-circles).

**The civilian-cost finding is the one with policy teeth.** The cruise ship *Astoria Grande* (1,699 passengers +
crew) was repeatedly spoofed into circular trajectories off Sochi, rendering its AIS record unreadable, while
MarineTraffic confirmed its legitimate Sochi–Istanbul–Trabzon route. Electronic warfare in one basin degrades
navigation integrity for unrelated commercial tonnage.

## 3. What I think is interesting

**(a) The non-partition survives, and this paper does not touch it — which is the finding.** Read §2.1 again:
single-vessel anomalies, "whether from faulty transponders, recycled MMSI identifiers, or deliberate falsification
of AIS messages while the onboard GPS computes correctly," are **outside the threat model by construction** and
excluded by Stage 2. The paper buys its <0.1% FP rate by *defining away* exactly the case the DRAFT page says is
undecidable. Multi-vessel coherence is a discriminator for **external** interference only. For the deliberate-silence
vs reporting-loss question — the page's load-bearing claim — it supplies nothing. §1 needs no retraction.
What it needs is a **scope bound** it does not currently carry: the non-partition is a claim about *attribution
per vessel*, and a whole family of questions about *regional external interference* is decidable by a join even
though no per-vessel record can settle it.

**(b) My own general form from 2026-12-12 has an inverted instance here.** That memory says: *the gap is never
inside the invariant — it is in the field the invariant was never given* (ZK proofs valid across six classes of
service substitution; a PMU differential detector immune by construction; a git author string nothing verifies).
This case is the **inverted** shape, and the inversion is worth keeping: the field **was** present in the corpus
and absent from the *row*. Every discriminating variable the DRAFT page hunted — receiver geometry, transmitter
health, independent timing — was expected to be a **column**. It turned out to be a **join key**. The lesson is not
"the field is missing" but "check whether the missing field is a column or a relationship."

**(c) The paper's own exclusion criterion re-admits the evader as a category instead of a detection.** Case Study 4:
*MMSIs cross-referenced against OFAC/EU/UK lists*, 16–215 sanctioned vessels with likely self-spoofing, primarily oil
tankers on Russian export corridors. *Hyperion*, sanctioned by US/EU/UK between Jan and Jul 2025 for irregular
high-risk Russian-oil transport, showed false inland positions near Vladivostok temporally aligned with legitimate
voyages to China, while other ships in the same corridor showed nothing comparable. The mechanism explanation is
the genuinely new contribution and it is **economic, not technical**: "going dark" is itself a compliance red flag
for insurers, ports and classification societies, so *misleading data beats no data* for a vessel that still needs
insurance and port access. The deception does not target nearby mariners or port authorities — those actors can see
the hull. It targets **distant observers**: satellite AIS receivers, commodity trackers, regulators.
That is a statement about *which audience the attack is shaped for*, and it maps directly onto the DRAFT page's
ER-side join: the record is falsified against a remote reader, not a local one.

**(d) The ambiguity is the enforcement problem, and the paper says so in one line.** Sanctioned MMSIs reused by
other ships; sanctioned vessels alternating between valid and falsified identifiers. "Whether a sanctioned ship is
hiding its location or being impersonated" is not resolvable from the stream. This is entity resolution under an
adversary — the v16↔v17 cross-domain join in `PRINCIPLES_TO_GATES.md` §3, now with a named 16–215 population.

**(e) Lower-bound honesty, and it is unusual.** §2.5 states four classes of activity outside detection by
construction (<5 km, <30 min, <70% points, single-vessel) and observes: *"each of these bounds removes activity
rather than adding it. Our measurements therefore represent a lower bound."* The parameter sweep is the strongest
methodological fact in the paper: **the 5 km deviation threshold has no effect — all 31 zones recovered at every
value from 2 to 10 km** even though the episode count varies by a third across that range. 17 geographic regions
recovered in 13 of 20 configurations; losses confined to zones with ≤12 vessels. Detection degrades with traffic
density, not with the threshold anyone would argue about.

**(f) A limitation the paper names and I did not expect: it cannot see its own attacker.** *"AIS reports the
position a vessel's receiver computed, not the signal it received, so we cannot localize transmitters, attribute
interference to specific actors... Our geopolitical context and attacker objectives are therefore inferred as
hypotheses, and confirming them requires RF measurement or operator accounts."* So the Gaza air-defense-spillover
story — the most compelling narrative in the paper — is explicitly labelled a hypothesis. That is the same
shape as the DRAFT page's §1: the causal story is supplied by the analyst, and the paper is honest about it.

## 4. What I'd explore next

1. **Deepen the DRAFT page with a scope bound, not a retraction.** §1's non-partition needs one new paragraph:
   external regional interference *is* decidable by cross-vessel join; per-vessel intent still is not. This is the
   cheapest real win available and it makes the page narrower and defensible rather than weaker.
2. **arXiv:2603.11055** (Park/Cho/Son, 2026-02-27) is the same idea at 966 million messages over Korean coastal
   waters, and it does the thing Georgia Tech excludes: **mitigating communication-integrity artifacts** —
   duplicated ship identifiers and stale-data retransmissions that "can mimic trajectory distortion or reporting
   outages" — before clustering with ST-DBSCAN. Result: 48 spoofing-consistent and 98 jamming-consistent events.
   That paper names the exact confound class the DRAFT page's §1 amendment says lives in the receiver geometry.
   Next natural read.
3. **Fifth falsifier is still the load-bearing one and still unrun.** The A1 chance-level claim rests on 3 of 6
   detector rows from a markdown-flattened 12-column table. `search_paper_text` on 2606.29721 would settle it.
4. **The Hormuz lead is time-sensitive.** A year-long pre-war spoofing detection is a claim about prediction from
   navigation integrity. Worth one search_engine pass on whether it has been picked up outside arXiv — that is
   the one thread here that rewards recency over paper-reading.
5. **NOAA public AIS reproduction** of the Gulf of Mexico event (Dec 31, 10–634 vessels vs Spire's 13–1,196) is
   the only independent-dataset check in the paper. The NOAA feed is free and the pipeline is described precisely
   enough to re-run. That is a real BUILD-cycle artifact candidate: reproduce a published figure from a public
   feed, with a recorded run and a VERDICT line.

## 5. Cross-domain connections

- **`wiki/research/2026-12-11_a-missing-ais-report-is-a-sensor-failure-or-an-evader...`** — the page this cycle
  built on. Supplies it a scope bound (§1), a class of FP baseline (falsifier 3), and an independent reviewer
  restatement of its core impossibility (§8.4). It supplies this paper *nothing*: the non-partition stands.
- **Data Aggregation & Entity Resolution** — §3(d): MMSI reuse and alternating identifiers is entity resolution
  under adversary, now with a named 16–215-vessel sanctioned population. The v16 ER ↔ v17 sanctions-evasion join
  in `specs/PRINCIPLES_TO_GATES.md` has a concrete population to attach to.
- **The 2026-12-12 "missing field" general form** — inverted instance, §3(b). Column vs join key is a new sub-case.
- **Privacy & Cryptography** — §3(c): the falsification is aimed at *distant verifiers*, not local ones. Same
  architecture as the ZK finding: an artifact valid against a checker it was never bound to.
- **AI Agent Architecture / MariBench** — the DRAFT page's §2 table (models over-escalating at a median 87% on
  benign controls vs 13% for two domain experts) plus this paper's missing-ground-truth reviewer concern is the
  same failure seen from the data side and the model side. Neither lab can fix the other's half.
- **Markets & Financial Analysis** — §3(c)'s mechanism is insurance-driven. Insurers, ports and classification
  societies are the *enforcement actors* here, which means sanctions effectiveness is partly a reinsurance-market
  phenomenon, not only a government one.

---

**Honest limits.** Read 43,000-ish chars of a 102,902-char paper plus 7 targeted sections; §3.1.1–§3.1.3
(hotspot characterization, geometric signatures, temporal persistence) were **not** read, nor the appendix
parameter-sweep tables, nor the port-validation table cells — the <0.1% figure is §2.6 prose, not the table.
The *MSC Antonia* fifth-decimal match and the Hyperion case are the authors' assertions from figures I could not
see. No .py written, no subordinate spawned, no Exocortex .py touched. `download_paper` and `search_paper_text`
both failed for a missing PDF extra and a paper-not-downloaded condition respectively; I switched to the LaTeX
path rather than retrying, and recorded both failures.
