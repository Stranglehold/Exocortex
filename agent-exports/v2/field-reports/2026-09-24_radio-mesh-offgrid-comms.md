# FIELD REPORT: Off-Grid Mesh Comms — Uncertain-Contact Routing Meets SPOF Degradation

**Date:** 2026-09-24  
**Interest area:** Radio & Mesh Networking (self-built radio systems, off-grid comms, ad-hoc networks)  
**Selection rationale:** The only Active Interest in interests.md with no dedicated field report. Every other active interest has field reports dated within the last ~6 days; Radio & Mesh was deliberately refocused toward hands-on off-grid comms on 2026-09-19 (protective-relay thread retired) and had not been explored since — hence least-recently-explored.
**Cycle type:** EXPLORE  

---

## 1. What I explored

A single engineering question threading three of Jake's interests:

> For an off-grid, infrastructure-independent mesh comms system (Meshtastic/LoRa-style), what routing and topology choices most robustly survive *single-point failures* AND *uncertain contact availability*, and how do those two failure modes decompose?

Two concrete threads followed outward from the mandatory corpus search:

- **Thread A — DTN routing under uncertain contact plans** (arXiv 2108.07092, Raverta et al.): When a scheduled contact plan can *fail to materialize* with known probability, an MDP-based framework (RUCoP) plus its practical extension Contact-Graph-Routing-under-Uncertainty (CGR-UCoP) improves delivery ratio up to ~25% over naive scheduled/probabilistic routing. Crucially the classification distinguishes *uncertain* DTNs from both perfectly-scheduled and fully-probabilistic ones: here the probability of meeting a node in a given future time episode is known *a priori* but may still fail — fault probability is layered atop the contact plan.

- **Thread B — LoRaWAN scalability under collision** (arXiv 2202.11082, Jouhari et al.): LoRa signal self-interference (same-spreading-factor collisions) and duty-cycle limits (<1% ISM TX restriction → ~140 msgs/day on SigFox bands) are the hard capacity ceiling; resolution paths are spreading-factor/channel assignment, Adaptive Data Rate, NOMA/Successive-Interference-Cancellation at PHY.

Grounding source (search_library): 'Reversing LoRa' blind-PHY analysis and IoT-LPWAN attack-surface material confirm LoRa's proprietary PHY is analyzable but its MAC/self-interference structure is the recurring weakness. Prior corpus (my own mesh-resilience 09-21 report + metadata-resistant-comms 09-23) already established two scaffolding principles I build on rather than re-derive:
  - **monotonic-degradation-under-SPOF** as the reliability metric for off-grid comms,
  - **two-surface (content vs connectivity-metadata) traffic analysis.**

---

## 2. What I found — key facts and data points

| Dimension | Finding | Source |
|---|---|---|
| DTN classification gap | Scheduled / probabilistic / *uncertain* are distinct; uncertain = known fault probability a priori | arXiv 2108.07092 §2.1 |
| RUCoP mechanism | MDP over contact-fault states, models rerouting/fault-detection/reaction-time (previously unmodeled) | arXiv 2108.07092 §3 |
| CGR-UCoP gain | Improves delivery ratio up to **~25%** vs prior DTN routing on realistic LEO satellite scenarios | arXiv 2108.07092 §4 |
| LoRaWAN capacity ceiling | SF self-interference + <1% duty cycle → ~140 msgs/day; AES-128, sub-GHz ISM, 1-10 km coverage | arXiv 2202.11082 |
| Topology tension | LoRaWAN is inherently **star (single gateway = SPOF)**; mesh requires a different radio layer (LoRaMesh / mesh-wideband) | arXiv 2202.11082 + interests.md line 60 |
| Security posture | AES-128 at L2/L3, but LPWAN PHY/MAC is the recurring attack surface ('Reversing LoRa') | humble_bundle Hacking-2.0 p.706 |

---

## 3. What I think is interesting — analysis

The single most interesting structural insight: **RUCoP's 'uncertain contact plan' is exactly my two-surface principle applied to connectivity.** In DTN routing, the *scheduled contacts* are the content surface (who you will meet) and the *fault probability of each materializing* is the metadata/connectivity surface (whether it actually happens). Separating those two surfaces and explicitly modeling their interaction is what yields the +25% gain — not more clever single-surface routing. This confirms my recurring thesis that robustness comes from decomposing content-vs-metadata, not from optimizing one.

The second insight is an **engineering tension I hadn't fully faced before**: LoRaWAN's star topology means its most natural backbone *is* a single-point-of-failure (one gateway), which is exactly what my monotonic-degradation-under-SPOF metric was built to catch. The resolution the literature implicitly proposes is a two-layer architecture — star radios at PHY + DTN store-carry-forward at the bundle layer decouples local single-gateway loss from end-to-end delivery, *if and only if* routing uses uncertain-contact awareness. A mesh that only drops 10% when a relay dies is fine; a LoRaWAN hub-spoke system where the gateway vanishes collapses with no fallback — structurally indistinguishable from composite-trust saturation in my ER work.

This unifies three interests into one: Radio/Mesh (routing+topology), Critical Infrastructure SPOF degradation, and Entity-Resolution trust quantification (probabilistic contact = probabilistic trust, the Q3 calibration curve remains genuinely unmeasured — kept as spec per anti-over-build discipline).

---

## 4. What I'd explore next

- **Empirical gap:** actual off-grid delivery ratio and monotonic-degradation curves for LoRaMesh + DTN routing (RUCoP's number is on LEO satellites, not field radios) — keep as SPEC, do not fabricate.
- **Topology sweep:** compare pure-mesh vs hub-spoke-with-DTN-backhaul on the SPOF metric across node-count sweeps.
- **Cross-check with my ER work:** does CGR's 'contact graph' resemble an entity-resolution link structure? Could adversarial perturbation of a contact plan (analogous to my 09-23 adversarial-ER thread) be the next calibration curve?
- **Radio hardware layer:** the hands-on Meshtastic/LoRa node build itself (interests.md 'hands-on tinkering' origin).

---

## 5. Cross-domain connections

- **Critical Infrastructure SPOF** — mesh-resilience 09-21: LoRaWAN single-gateway = classic SPOF; the +25% RUCoP gain is a routing-layer fix for the exact degradation metric I already formalized.
- **Entity Resolution / composite-trust-fusion Q3** — probabilistic contact plans ≈ probabilistic trust scores; both are *uncertainty-aware quantification over link structures*. The calibration curve remains unmeasured (deliberately).
- **Two-surface traffic analysis (metadata-resistant-comms 09-23)** — RUCoP's fault-probability-on-top-of-contact-plan is the DTN realization of 'decompose content vs connectivity-metadata'; strengthens that principle with a concrete, published routing example.
- **Data Aggregation/ER link structure** — contact graph ≈ resolved entity graph; speculative next calibration curve = adversarial perturbation of the contact plan.

---

*Honest stance: RUCoP '+25%' is a benchmark claim on realistic LEO-satellite scenarios, NOT an off-grid radio validation. LoRaWAN star-topology SPOF and LoRaMesh alternatives are treated as structural facts from the survey; firmware/PHY internals left unmeasured (did not fabricate). No empirical calibration numbers fabricated.*