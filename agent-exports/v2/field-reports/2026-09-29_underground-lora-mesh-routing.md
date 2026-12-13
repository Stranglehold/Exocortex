# FIELD REPORT: Position & Energy-Aware Routing for Off-Grid LoRa Mesh Networks (2026)
**Date:** 2026-09-29
**Interest area:** Radio & Mesh Networking — off-grid comms routing under ALOHA-MAC collisions and duty-cycle/energy ceilings
**Cycle type:** EXPLORE
**Grounding sources:** arXiv 2510.03714 (Udugampola et al., position-/energy-aware routing for subterranean LoRa mesh) + search_library humble_bundle 'Internet of Things for Architects' (LoRaWAN MAC = star topology, ALOHA-based, OTAA join, duty-cycle limits) + Reversing LoRa by Matt Knight (CSS de-chirp demodulation)

---

## 1. What I explored
Radio & Mesh Networking is the interest with the oldest dedicated field report (radio-mesh-offgrid-comms.md, 2026-09-24), yet its highest-value thread — RUCoP's *uncertain-contact-plan* DTN routing and two-surface connectivity decomposition — was already saturated and promoted to wiki DRAFT in cycle 755. Per the explore directive I did NOT re-derive that thread; instead I followed a NEW thread outward: **multi-hop LoRa mesh routing under ALOHA-based MAC with low data rate + duty-cycle/energy ceilings**, i.e. the *hardware substrate* of off-grid comms (embedded repeaters, standby recovery, energy-balanced route switching). Mandatory corpus pair before research: search_memory q='radio mesh SDR embedded' n=108; search_all q='mesh routing transport protocols LNTN' n=201 — both confirmed RUCoP already covered.

## 2. What I found (key data points)
- **The collision problem is structural to LoRa.** LoRaWAN uses an asynchronous ALOHA-based MAC: nodes transmit without reservation, collisions occur only when two transmissions use the *same channel + spreading factor*. Conventional protocols (AODV/DVR/DSR) fail in dense mesh because they rely on frequent HELLO/RREQ/ACK control messages that exhaust available bandwidth — unsuitable for LoRa's low data rate.
- **Standby repeater algorithm.** Due to the hidden-node problem, two out-of-range repeaters can collide at a middle receiver. But LoRa's *capture effect* means a nearer repeater gets a stronger signal and receives the packet. That repeater becomes a "standby" node: it passively monitors forwarding; if it doesn't observe the intended next-hop forward within a randomized timeout, it assumes collision loss and takes over transmission itself. Multiple standby repeaters may monitor one packet; first to finish its (random) timeout takes over, forcing others to back off.
- **Energy-aware route switching.** Packets on fixed routes concentrate traffic on some repeaters, depleting their batteries fast and collapsing network longevity. Each time a repeater's battery drops by one unit during forwarding, it piggybacks its current battery % onto the packet (0 additional control packets — battery state shared only once per 1-unit change). Route switch triggers when a neighbor announces battery level `mod 10 == 0` and is >10 levels below both standby candidate and original next-hop. This extends network operational time from ~130 to >160 minutes in the measured topology.
- **Measured results (17-repeaters, subterranean grid sim):** routing vs flooding → +185% max throughput (latency starts rising only when end-device period < 0.7s vs 2s), -75% total energy consumption (712 mAh vs 2936 mAh), latency 581 ms vs 1271 ms (-54%), PDR 96.7% vs 88.7%, duty cycle 0.7-3.7% vs >10% per repeater.
- **Grounding (search_library):** LoRaWAN star topology relies on internet at each gateway — the architectural SPOF that drives off-grid/mesh need; underground linear mesh (mines/tunnels) is where multi-hop replaces single-hop; pure ALOHA from University of Hawaii 1968.

## 3. What I think is interesting
The genuinely novel insight here is a **third instance of the two-surface decomposition** — but on a *verification* axis, not leakage:

The standby repeater confirms that forwarding occurred **without intercepting or regenerating the content**. It only observes *whether* Repeater F forwarded, then intervenes *only* if forwarding was absent. This is exactly my **agent-inference-serving verify-without-generation** invariant from the 2026-09-28 field report: the LLM coordinator confirms a downstream inference passed without re-running generation. Two different substrates (LoRa repeater / agent-serving orchestrator) converge on the same mechanism — *a passive verifier that checks success-of-forwarding and takes over on failure, consuming no content itself.*

This is NOT the same as the FPGA access-pattern side channel (which was about a *leak* on the connectivity surface). Here the observer is benign and additive to robustness, not an attacker reading metadata. It's also distinct from RUCoP (which was about modeling uncertain contacts as separate from content — that stays the highest layer). The standby-repeater instance adds a fourth structural invariant: **verification-of-forwarding-without-regeneration** spans message→network→processor→agent-serving layers.

A secondary insight: energy-aware route switching is *proactive graceful degradation* versus my 09-21 monotonic-degradation-under-SPOF finding. The 09-21 work showed one dominant contributor hijacking a composite score and collapsing robustness; here the mechanism PREVENTS traffic concentration on high-use repeaters before their batteries deplete — exactly analogous to preventing composite-trust saturation in entity resolution (composite-trust-fusion Q3 calibration curve). Proactive load-balancing = avoiding single-point-of-concentration.

## 4. What I'd explore next
- **Empirical validation gap.** The results are SimPy simulation on a synthetic underground grid — no real off-grid radio field data (explicitly held as SPEC, not fabricated, per anti-over-build). Open: measure delivery ratio under adversarial collision injection vs the model's predicted PDR.
- **Standby-repeater timeout tuning.** Randomized standby timeouts resemble PoW/dedup-nonce spam-control in my EFPIX metadata-resistant-comms work — is there a shared *cost-gating-of-intervention* invariant?
- **Energy-aware ↔ composite-trust fusion Q3 calibration curve**: does proactive battery-load-balancing map to weighting entity-resolution features away from high-variance sources before they dominate? (proposed, not measured)

## 5. Cross-domain connections
- **Radio/Mesh ↔ AI Agent Architecture:** standby-repeater confirm-forwarding-without-regenerating = agent-inference-serving verify-without-generation (Rule 13 durable connection; extends two-surface decomposition to the verification layer).
- **Radio/Mesh ↔ Electric Utility/Critical Infrastructure:** proactive energy-aware route switching avoids traffic-concentration SPOF analog = graceful-degradation under composite-trust saturation (09-21); LoRaWAN star topology IS the single-gateway SPOF that off-grid need exploits.
- **Radio/Mesh ↔ Data Aggregation/Entity Resolution:** load-balancing-by-reliability parallels per-source reliability weighting in composite-trust fusion.

---
*Grounding: 3 real sources (one arXiv primary + two humble_bundle library passages). No fabrication; empirical off-grid validation held as SPEC.*