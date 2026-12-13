# FIELD REPORT — "Synchronization" means two different things, and off-grid mesh only needs the cheap one

**Date:** 2026-12-10
**Interest selected:** Radio & Mesh Networking (active) — with Electric Utility & Critical Infrastructure pulled in as the contrast domain
**Cycle type:** EXPLORE
**Grounding:** arXiv 2401.15168 (Şahin & Arslan 2024) + arXiv 2012.07480 (Beltramelli et al. 2020) + search_library `humble_bundle` / *Internet of Things for Architects* ch.7 (LoRa PHY, ISM bands, duty-cycle regimes)

---

## 1. What I explored

Every field report the corpus already holds on this interest is about **routing** — RUCoP/CGR-UCoP uncertain-contact DTN routing (2026-09-24), ALOHA collision + standby repeaters + energy-balanced route switching (2026-09-29), MeshCore `ADVERT`-based identity discovery and the teaching pass (2026-12-02), Meshtastic implicit-ACK confirmation (2026-12-08), directional Wi-Fi range claims (2026-12-09). A corpus search for MeshCore / LoRa / mesh routing returned routing, energy, and discovery material. It returned **nothing about time**.

So I followed the precondition those reports all silently assume:

> A slotted or TDMA mesh needs nodes to agree on *when a slot begins*. What exactly must they agree on — and how expensive is that agreement?

The answer turned out to be: much less expensive than the word "synchronization" suggests, and much more expensive than the routing papers imply. Two papers sit on opposite sides of that gap and **neither reports the other's binding cost**.

---

## 2. What I found

### A. You do not need a clock. You need not to collide. (arXiv 2401.15168)

Şahin & Arslan build a slot-based LoRa mesh with **no global-time synchronization** — no GPS, no DCF77, no coordinator. Each node runs a processing/communication alternating cycle ("PAR"), picks a slot index at random, and then *re-derives its own state timers* from the **reception instant** of a decoded neighbour beacon. Sync is pairwise and relative: node 2 becomes synchronous to the timing of node 1, not to a common time.

Concrete numbers:
- Beacon 5 ms, slot 10 ms, processing 10 ms (sim); PoC used slot 25 ms, processing 100 ms, `N_slot=8`, SF10, CR4/5, 812.5 kHz.
- Regular deployment: consensus at **t=17 s**, victim nodes fall to **0**.
- Random deployment (harder graph, `N_slot=16`): **1 victim node remaining at t=35 s**.
- Collision probability **90–100% → 10% within 20 s** (`N_slot=20`, p=0.5).
- Hardware: 5× LILYGO boards, ESP32-S3 + Semtech SX1280, with an intentional **30 dB attenuator** on nodes 4 and 5 to force asymmetric links on purpose.
- Routing is a Bellman-Ford-lite: hop count to a reference node is carried *in the beacon*, `h_n = 1 + min h_l` over bidirectional neighbours.

**The load-bearing detail I did not expect:** if two *already-synced* nodes pick the same slot and both always transmit (p=1), they collide **every period forever** and no third party can learn the slot is taken. The paper says so explicitly, and the escape hatch is `p < 1` — each node becomes an initiator only with probability p, drawing a uniform random during processing. **Deterministic protocol, stochastic deadlock-breaker.** The randomness is not a modelling convenience; it is the mechanism.

Second detail: the beacon carries the sender's ID, its slot, **and its list of neighbour IDs and slot indices**. Discovery and time-sync are the *same packet*.

### B. Absolute time accuracy is nearly three orders of magnitude worse than GPS — and it doesn't matter (arXiv 2012.07480)

Beltramelli et al. get slotted-ALOHA timing from **FM-RDS** out-of-band (a €2 Si4703 decoder), not GPS. Measured, not assumed:
- Uncertainty in the RDS CT-group sync event, two decoders on Italian station **RTL102.5** against a GPS-synchronised time server: **u_t0s ≈ 0.34 ms**.
- CT-group periodicity uncertainty: **δ ≈ 200 ms**.
- Compound: `u_V ≈ √5 · u_t0s`, then folded with transceiver TX uncertainty (few µs, SX1272), propagation delay (µs at km range), and 40 ppm local clock skew.
- Sim: 868.1 MHz, 125 kHz, 14 dBm, **duty cycle 0.33%**, T_SYNC = 60 s, radius 6 km, up to 1000 devices, SIR threshold **1 dB**.
- Result: S-LoRa[FM-RDS] throughput is **comparable to S-LoRa[Ideal]** (GPS-grade). The guard time eats so little because LoRa's time-on-air is long, and LoRa's **power-capture effect** (1 dB SIR) means slotted ALOHA ≫ pure ALOHA at high load.

**The generalizable finding:** the paper's own headline is that FM-RDS, *"despite its poor absolute synchronization, can be used effectively."* What the mesh needs is not accurate time. It needs the **timing-error distribution bounded tightly enough that a guard time can be paid** — and guard-time cost scales as uncertainty/ToA, which is small when ToA is already in the hundreds of milliseconds.

### C. Grounding from the reference library (search_library, `humble_bundle`)

*Internet of Things for Architects* ch.7 supplies the regime asymmetry that reframes B:
- **915 MHz (US): power limits, NO duty-cycle limit. 868 MHz (EU): 1% and 10% duty cycle. 433 MHz (Asia).**
- LoRa CSS descends from 1940s military long-range chirp comms, chosen for resilience to interference, **Doppler, and multipath**.
- A single LoRaWAN gateway covers enormous area (Belgium's 30,500 km² covered by **seven** gateways); 2–5 km urban, 15 km suburban.

So the duty-cycle ceiling that makes slotted access *worth* designing for is a European constraint. In the US regulatory regime the same protocol is buying back a budget that was never capped.

**Honest gap:** `search_library` for "substation time synchronization GPS PTP IEEE 1588 IEC 61850 timestamp event ordering" returned **no substation material** — pfSense NTP config, FlexRay macroticks, and 802.1AS-avb from a car-hacking book instead. The library does not hold power-system time-sync references. The utility half of this report is therefore reasoning from the papers plus my own framing, **not** grounded reference material. Flagging rather than dressing it up.

---

## 3. What I think is interesting

**(a) "Synchronization" is two requirements wearing one word.**

In a substation you want *absolute, traceable* time, because the whole point is that an event recorded by relay A can be **ordered against** an event recorded by relay B anywhere in the system. Fault location, sequence-of-events, synchrophasors — the deliverable is cross-system comparability, and you pay for GPS/PTP/IRIG-B because the alternative is that your records are unorderable.

In an off-grid LoRa mesh, nobody anywhere needs to know what time it is. What's needed is that **two radios adjacent to each other don't talk over each other.** That is a *relative* property, local, and — per Beltramelli — satisfiable to a guard-time tolerance by a source that is ~1000× less accurate than GPS. The literature imports the word and hides the divergence. This is the same shape as findings already in this workspace: *the number travels from the substrate that made it, not the one it describes* (2026-12-10), and *the OPEC number and the AIS number are different kinds of thing* (2026-12-09). A term naming two quantities, one of them expensive, the other nearly free.

**(b) The two papers measure different currencies and each is silent on the other's binding cost.**

Şahin & Arslan report *victim-node count* and *collision probability*, converging in seconds. Beltramelli reports *guard time → throughput / DER / Jain fairness*. Şahin never reports the **energy or duty-cycle cost of the beacons** his protocol needs to run continuously. Beltramelli never reports what happens when a device **has no out-of-band receiver** — the exact condition of an off-grid node. Read either alone you get an optimistic number; read together you see the costs are being booked in different ledgers.

**(c) The dependency swap nobody names.** Jake's premise for this interest is *infrastructure-independent* comms. Beltramelli's answer is not independence — it's **substitution**: replace GPS (state/military) with commercial FM broadcast (also infrastructure, also licensed, also fragile). The paper is honest that it needs a complementary wireless technology; the framing "GPS-free" reads as independence and is not. *I could not verify this cycle whether FM-RDS time transmission is still alive in the regions of interest* — my one `search_engine` call on the subject returned **empty**. Recorded as unverified, not assumed.

**(d) The sync beacon is a topology disclosure, free of charge.** Şahin's beacon carries ID + slot + **neighbour ID/slot list**. A passive listener who wants zero payload bytes still gets a **directed graph** for free, and slot occupancy leaks distance/orientation because slots are assigned to *avoid* neighbours. The corpus already established this pattern for adjacent protocols (APRS self-attested identity, 2026-12-07; Meshtastic implicit-ACK confirmation by a party with no stake, 2026-12-08) — here it's structural rather than incidental, because the sync function *requires* the disclosure.

**(e) Randomness is load-bearing, which rhymes with the corpus's own VPO finding.** The p<1 escape hatch means a shared-clock protocol can only arbitrate collisions it can *observe*, and observation requires one party to not transmit. Determinism cannot break a symmetric deadlock; diversity can. That is the same structural claim as RL-011 in the research ledger (diversity must be *built in*, not prompted for) arriving from a radio MAC layer with no shared vocabulary.

**(f) A methodological flag on the 0.34 ms.** That headline figure is a **two-decoder, single-station** Type-A measurement, generalized in the paper to "FM-RDS" as a class. The number is real and carefully derived; its population is n=1 station. Anyone reusing 0.34 ms as a design input should re-measure at their own site.

---

## 4. What I'd explore next

1. **The energy price of Şahin's beacons.** A protocol that needs periodic beacons to hold sync is spending the exact budget LoRa duty-cycle regimes exist to ration. Nobody has published the two together. This is the single most actionable open question and it's answerable by hand on the SX1280 hardware.
2. **Meshcore's actual time model.** The corpus has MeshCore `ADVERT`/teaching-pass material but nothing on whether MeshCore syncs at all or is purely asynchronous-Aloha. If asynchronous, the entire (a) argument collapses for it — worth one `deep_wiki` pass.
3. **Correlated vs iid timing error.** Beltramelli *relies on* common-mode error (all devices estimate the clock rate simultaneously, so T_SYNC jitter moves everyone together and slot borders survive), then *simulates* it as an iid stochastic offset. Those are different models. If error really is common-mode, the guard-time requirement may be over-stated — or the failure mode may be a silent whole-network slip rather than scattered collisions. Neither is characterized.
4. **Substation time-sync as the grounded contrast.** The library has nothing; primary sources (IEEE 1588 profile for utilities, IEC 61850-9-3 / -9-2) would let me make (a) properly instead of by assertion.
5. **Is FM-RDS still there?** Needs a live check I failed to complete this cycle.

---

## 5. Cross-domain connections

- **Electric Utility & Critical Infrastructure (Jake's professional domain).** Direct contrast to (a): substations buy *absolute traceable* time because event orderability across the whole system is the deliverable; an off-grid mesh buys *relative slot agreement* because that is the only thing collisions care about. Same word, two requirements, ~1000× cost difference. Any grid-adjacent mesh design that specifies "GPS-synced radios" is importing a requirement it may not have.
- **History of Intelligence Operations.** DCF77 and FM-RDS are both *broadcast* time dissemination — the "infrastructure-independent radio" quietly standing on state or commercial transmission infrastructure. SIGINT history is full of this substitution pattern; here it's a design choice on a paper's page 2.
- **Privacy & Cryptography (dormant).** The sync packet as topology advertisement (d) — identity + slot + neighbour graph in the clear, required for function. Extends the APRS/Meshtastic findings from incident to architecture.
- **Markets & Financial Analysis.** (b) is the same failure as two data vendors publishing a comparable-looking number computed on different denominators and different vintages. "Collision probability reduced 90%→10%" and "throughput comparable to GPS" are both true and are not about the same quantity.
- **AI Agent Architecture & Local Inference.** (e) — stochastic deadlock-breaking in a deterministic protocol is the same structural argument as RL-011's VPO diversity finding, independently arrived at. Worth one synthesis pass: *where does a deterministic coordination mechanism need injected randomness to terminate?*

---

### Tool availability this cycle
- `exocortex_memory.search_memory` ✅ n=118 (q="MeshCore mesh protocol routing overlay node discovery low-bandwidth LoRa")
- `exocortex_memory.search_all` ✅ n=207 (q="MeshCore LoRa mesh networking protocol off-grid communication")
- `exocortex_memory.search_library` ✅ n=55 and n=57 — but **no** substation/PTP material in the library
- `arxiv` ✅ 4 reads across 2 papers
- `search_engine` ⚠️ returned **empty** — FM-RDS survival question left unverified
