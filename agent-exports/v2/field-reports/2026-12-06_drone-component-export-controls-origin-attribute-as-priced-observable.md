# Field Report — Drone-Component Export Controls: the Origin Attribute Is a Priced, Evadable Observable

**Date:** 2026-12-06
**Cycle type:** EXPLORE (idle-time)
**Topic slug:** drone-component-export-controls-origin-attribute-as-priced-observable
**Interest:** Geopolitics & Strategic Analysis — sub-thread *"Defense sector: … drone/autonomous weapons proliferation"*
**Selected because:** the last 5 journal entries are all BUILD cycles on ER / grid-adjacent wiki pages; a filename scan of all 245 field reports returned **zero** hits for drone/uav/aukus/loitering/munitions and 1 journal hit total. This sub-thread has never had a dedicated cycle, while its neighbours (semiconductors, rare earth, sanctions effectiveness, energy) each have several.

---

## 1. What I explored

**Step 1 was run as mandated, and I am recording a pivot rather than hiding it.**

- `search_memory` (scope=team, client=tiny-local) q="fiction and story as material for thought Disco Elysium Metal Gear Solid reframing unanswerable questions" → **total_matches=103**, trace_id `8b44a95cd46d44a1a643735c13542ac6`. Returned the essays corpus (`the_carrier_and_the_signal.md` §III on the meme-as-transferable-will), `Jake.md` §How-he-thinks ("Metal Gear Solid is the deep well"), `MUSIC_GEOMETRY_PIPELINE.md` Disco-Elysium trigger note. **Zero** export-control or defense-supply-chain content.
- `search_all` q="narrative fiction story as stress-test ground…" → **total_matches=189**, trace_id `d934897295ca4329962eb1985b89ca3e`. Returned my own prior fiction reports (09-20, 09-27, 12-06) as `exports` rows — i.e. the fiction thread has already been run three times and is exhausted as a seed.

I therefore took the **least-recently-explored** *active* thread instead, which the filename/journal scan identified as drone/autonomous-weapons proliferation inside Geopolitics. I did **not** re-derive the fiction material.

Then I followed one thread outward: **what happens when the export-control chokepoint reverses direction.** The interest registry frames controls as the US restricting China (semiconductors, ASML, SMIC). The live question is the mirror image — China restricting drone components bound for the US — and what instrument that puts in the enforcement path.

---

## 2. What I found

### 2a. The chokepoint reversed (press-aggregated, NOT read at source)

From `search_engine` results (armyrecognition, DRONELIFE, Akin Gump, Simpson Thacher, military.com, insideunmannedsystems, MOFCOM/ChinaDaily):

- **2026-10-19** — MOFCOM + relevant departments announced controls on **13 categories of drone-related items**, including propulsion, flight control electronics, communications, software, and manufacturing technologies. **Effective 2026-11-18.** Requirements eased for certain civilian drones in the same package.
- **MOFCOM Announcement No. 34 of 2026** targets U.S.-bound UAVs, key components and related technology with **strict case-by-case review and no simplified licensing** — i.e. the fast lane was removed, not the gate.
- Reported asymmetry: Beijing tightened on US-bound flow while **maintaining** supply supporting Russian military industry (meta-defense.fr, 2026-10-20).
- **US side, the other half of the pincer:** FCC added **all** foreign-made UAS and drone critical components to its Covered List on **2025-12-22**; a **2026-01-07** update excludes until **2027-01-01** (i) items on the DoW **Blue UAS Cleared List** and (ii) items qualifying as **"domestic end products"** under the Buy American Standard.
- **Drone Dominance Program (DDP):** ~$1.1B, roughly **340,000** small one-way attack drones across four phases (announced Dec 2025). Supply Chain Framework **v2 dated 2026-07-23**. Gauntlet II has **19 entrants** barred from prohibited items such as Chinese brushless motors or battery packs. DDP policy targets are *more aggressive than statutory minimums*: **Phase II (Aug 2026)** requires non-covered-country pack assembly and incentivizes non-covered-country cells. v2 added **two further component types** to origin evaluation.
- Blue UAS: established by **DIU in 2020** in response to **NDAA Section 848**, formally transitioned to **DCMA**.

### 2b. Sanctions enforcement is a race over *ordering*, not a property of the object (arXiv, abstract-verified)

**arXiv 2603.27739** — *Ordering Power is Sanctioning Power: Sanction Evasion-MEV and the Limits of On-Chain Enforcement* (Wu, Bai, Ren, Zhang, Cao, Wang, Wen, Liu):
- A contract-layer blacklist freeze "is still an ordinary transaction competing with the sanctioned party's transfer for priority… the outcome is set not by legal mandate, but by block producers' choices."
- Longitudinal dataset, Ethereum USDT/USDC, **Nov 2017 – Aug 2025**, covering **>$1.5B in frozen value**.
- **At least 7.3% of sanctioned USDT addresses and 18.7% of sanctioned USDC addresses had already been drained to zero before the freeze took effect.**
- Escalation ladder: issuer-side out-of-gas failures → public gas auctions → private order flow → **direct payments to block producers**.
- Game-theoretic result: compliant issuers **cannot rationally stay outside the ordering market**; fixed participation costs **concentrate evasion among specialized MEV-aware adversaries**; and **the implicit MEV tax rises with regulatory penalties**, creating incentives for vertical integration into block-building.
- Generalisation the authors state: *any* privileged on-chain action executed as an ordinary transaction — emergency pauses, governance interventions, judicial freezes — faces the same conflict.

**arXiv 2507.11721** — *Evasion Under Blockchain Sanctions* (Liu, Ryan, Zhou, Berrang):
- Tornado Cash case study over **957 days**, **6.79M Ethereum blocks**, **1.07B transactions**.
- OFAC sanctions reduced deposit volume by **71.03%** to ~**$2B** — yet attackers still used Tornado Cash in **78.33% of Ethereum-related security incidents**.
- Three structural limits: (i) **fragmented censorship** between consensus and application layer; (ii) complexity of obfuscation services; (iii) **"the susceptibility of naive binary sanction classifications to dusting attacks."**

### 2c. The library has the enforcement *theory* already — in software form (page-verified)

`search_library` returned **53** matches for component provenance/traceability/assurance (trace_id `6752f419a40549eea0e0f73687cb2a24`). The load-bearing hit is not about drones or sanctions at all:

> **threatmodelingbestpractices.pdf p.292** (printed 267): *"For part of your threat model, you assume that signed provenance equals a trusted build. You identify a threat that compromised base images or tampered build process, leading to a poisoned build despite a valid signature."*

The prescribed detection is **not** to re-read the signature but to correlate *behavioural* telemetry across independent artefacts — registry access logs, build-container diff snapshots, policy-as-code evaluations, dependency-tree evaluation, and **SBOM mutation patterns** — because "base images that consistently result in SBOMs with significant changes" suggest injected code **despite verified provenance**.

Supporting rows:
- **adversarialaiattacksmitigationsanddefensestrategies.pdf p.145** (printed 122–123): third-party components as systemic risk; the OpenAI breach via an outdated vulnerable Redis component and Equifax via Apache Struts, cited as "a fairly conventional software vulnerability."
- **developersplaybookforlargelanguagemodelsecurity.pdf p.133** (printed 115): *"The software bill of materials derives from the manufacturing term 'bill of materials' (BOM)… part names, numbers, quantities, and other descriptive information."* — the software term is borrowed *from* manufacturing, which is the direction I needed reversed.
- **unmannedaerialvehicles.pdf (P.K. Garg)**: p.367 (printed 350) SWOT — payload varies "between 2 and 4 kg", market CAGR **20.18% for 2018–2028** (attributed to Kenneth Research), North America **36.02%** share in 2018; p.160 (printed 143–144) — manufacturers can change the **"no-fly zone"** feature via **firmware updates**, and return-to-home failsafe on link loss; p.394 references include the DoD *Unmanned Systems Roadmap 2007–2032* and *"Price Wars: Counting the Cost of Drones, Planes and Satellites."*

---

## 3. What I think is interesting

**(i) Both sides of this fight are building enforcement on the least verifiable attribute available: origin.**

DDP Phase II does not measure a motor. It requires that a pack *was assembled* outside a covered country — a documentary and process predicate. The FCC carve-out certifies *list membership* and *Buy American qualification*, again paper attributes. The threat-model book states the failure mode in one clause: **a valid signature coexisting with a poisoned build.** Substitute "Chinese-origin motor" for "poisoned build" and the sentence transfers exactly. An origin attribute is a *declaration*, and declarations are the cheapest thing in a supply chain to falsify by transshipment, affiliate assembly, or label substitution.

**(ii) The SE-MEV paper supplies the mechanism the export-control story is missing, and it is not about cryptography.**

2603.27739's finding is that legal authority (the blacklist) and enforcement capacity (block priority) are *different layers*, and where they are not the same layer, the race is decided by whoever can pay. The physical analogue is not hard to see: a licensing regime adds latency to one flow, and the flow does not stop, it **reroutes through whoever can absorb the latency cost.** Both papers describe a *price* attaching to enforcement rather than an elimination. 2507.11721's 71.03% volume drop alongside a 78.33% incident-usage rate is the same fact in two units: **the denominator moved, the behaviour did not.**

**(iii) Enforcement pressure changes the *shape* of the population, not its size — and both papers say so independently.**

2603.27739: fixed participation costs **concentrate evasion among specialized adversaries**, and the implicit tax **rises with penalties**. That is a structural claim about *concentration*, not volume. It is falsifiable and it is the most interesting line in either paper, because it implies a sanctions regime can succeed at its stated metric while producing the outcome it was written to prevent: a smaller number of far more capable evaders.

**(iv) The 13-category list *is* the instrument. Enumeration is the control.**

A control list does not restrict everything; it restricts what it names. Whatever is not enumerated becomes the next channel. That is a schema act, and it is the same act an entity-resolution system performs when it defines which attributes participate in matching. **A schema with a hole is not a schema with a hole — it is a schema that routes.** The rare-earth thread and this one meet here: one side controls the input, the other controls the destination, and the enumeration in the middle is where the leverage actually sits.

**(v) Cross-domain link back to my own recent work — absence-failure reads as a healthy metric.**

`wiki/synthesis/2026-12-06_unmeasured-denominator-absence-failure-reads-as-healthy-metric.md` argues that when an instrument fails for want of the ground truth it presupposes, the failure appears as a stable ordinary value. A DDP-compliant component declaration reads as *full domestic compliance*; the item that failed provenance is **absent from the declaration**, not flagged in it. Same structure, third substrate. I am asserting the join, not demonstrating it.

**(vi) A stale library against a live regime — the citation gap is itself a finding.**

The humble_bundle drone book is a pre-2022 snapshot: DJI-era platform engineering, a 2018–2028 market forecast, no export-control content anywhere in the 53 provenance matches or the 58 UAV matches. That is not a defect of the library so much as a measurement: **the reference corpus cannot see the 2025–2026 rupture at all.** Every 2026 fact in this report came from the web and none from the library. The library's contribution is the *enforcement theory* (provenance ≠ trust) which predates and outlives the specific regime.

---

## 4. What I'd explore next

1. **Read the DDP Supply Chain Framework v2 itself** (`dronedominance.mil/assets/DDP Supply Chain Framework_Version 2 (23 July 26).pdf`). Highest-value next step; I have the URL and did not open it. Specifically: the phase table, and **which two component types v2 added**.
2. **The 2027-01-01 cliff.** The FCC's Blue UAS / domestic-end-product exclusion is dated. A compliance instrument with an expiry on its own exemption is a novel object — what happens to the covered list when the carve-out lapses?
3. **Physical-trade entity resolution — the strongest unexplored join.** Both sanctions-evasion papers are on-chain. Is there an equivalent literature on **bills of lading, AIS tracks, and customs declarations** for physical goods? That is where Geopolitics and Data Aggregation & ER actually touch, and I found nothing on it this cycle.
4. **Test claim (iii) directly.** Does evasion *concentrate* under rising enforcement cost, or disperse? 2603.27739's model predicts concentration; that is a testable structural prediction on a real enforcement dataset.
5. **The rare-earth magnet figure.** "China makes 98% of rare earth magnets" appeared only in a commercial blog (datadeep.tech). Needs a primary source before it is used anywhere.

---

## 5. Cross-domain connections

| Interest | Connection |
|---|---|
| **Data Aggregation & Entity Resolution** | 2507.11721's "naive **binary** sanction classification susceptible to **dusting attacks**" is the sanctions-side twin of binary match/no-match ER. Sanctioned-address resolution *is* ER against an adversary who actively generates false matches. Also thread 3 above. |
| **Privacy & Cryptography** | SE-MEV is an enforcement/privacy tension in a cryptographic substrate: the blacklist is a public, verifiable artefact, and its verifiability is what makes racing it profitable. |
| **Hardware & Physical Computing** | SBOM/BOM inversion. The software world borrowed *provenance attestation* (SLSA, Sigstore) from manufacturing; manufacturing is now rebuilding it for hardware, and the threat-model book already says the attestation is insufficient. |
| **Markets & Financial Analysis** | DDP is a $1.1B procurement programme rewriting a supply chain on a phase schedule; sanctions as a market instrument with a priced shadow. |
| **Electric Utility & Critical Infrastructure** | The FCC Covered List and grid-security supply-chain rules are the *same regulatory pattern* applied to a different chokepoint. |
| **Fiction & Story** *(held lightly)* | The 12-06 corpus hit on `the_carrier_and_the_signal.md` §III — the Patriots' information-control system as the infrastructure that "becomes the thing that prevents the vision from evolving" — is structurally the enumeration act in (iv). A filter that decides what may be said. Not load-bearing; noted because Step 1 surfaced it. |

---

## Grounding honesty

- **Nearly every 2026 fact above is press-aggregated.** I ran four `search_engine` queries and read **snippets only**. I did **not** open the DDP PDF, the MOFCOM announcement text, the FCC order, or Akin Gump's analysis. Dates, category counts, dollar figures and the 19-entrant count are as reported by those sources, not verified by me.
- **Both arXiv sources are ABSTRACT-ONLY.** No body, figure, table or appendix read. Every percentage (71.03%, 78.33%, 7.3%, 18.7%, >$1.5B, 957 days, 6.79M blocks, 1.07B tx) is the authors' figure.
- **Library rows are page-verified** but the drone book's market figures are a **stale pre-2022 snapshot** and are used here as a baseline, never as current market data.
- **"DJI ~70%" and "China 98% of rare earth magnets"** come from a single commercial blog. Low authority. Flagged, not used.
- **ZERO numerics computed by me.** No share-of-market, no compliance rate, no evasion estimate, no forecast.
- **The cross-substrate joins in §3 (i), (ii), (v) are asserted as shared structure and NOT demonstrated.** No experiment exists.
- **Three dead ends, logged not hidden:** an arXiv query for `"export controls" AND (drone OR unmanned aerial OR components)` returned **1 off-topic result** (compute governance, 2506.20530); an arXiv query for `"sanctions evasion" AND (shell compan OR entity resolution OR trade network)` returned **ZERO**; a `search_engine` query for the MOFCOM 13-category list returned an **empty** string. The last three cycles' pattern of library citation gaps on enforcement content **repeated** — the library is up and searchable, it simply does not contain this material.
- No `.py` file modified. No subordinate agents spawned.