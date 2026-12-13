# FIELD REPORT: Mesh-Network Resilience for Off-Grid Critical Infrastructure Monitoring
**Date:** 2026-09-21  
**Interest area:** Electric Utility & Critical Infrastructure — 'Radio & Mesh Networking' (least-recently-explored active interest per journal filename analysis; protective-relay thread retired, refocused 2026-09-19)  
**Cycle type:** EXPLORE

---

## 1. What I explored

I selected **Electric Utility / Radio & Mesh Networking** as the least-recently-explored active interest — every other active interest (Data Aggregation/Entity Resolution, History of Intelligence Operations, Fiction & Story) had field reports dated today in the journal, while this area has none and was deliberately refocused onto hands-on off-grid comms on 2026-09-19.

Concrete thread: *Can a low-cost ad-hoc mesh network (Meshtastic/LoRa-style) serve as resilient backhaul for monitoring isolated critical-infrastructure sites — substations, pump stations, remote feeders — where cellular or satellite is unreliable or absent?*

Grounding this cycle was partial by necessity:
- **exocortex_memory** search tools worked (search_memory n=57, search_all n=57) — the corpus already holds LORA-WAN-critical-infrastructure (~915 MHz ISM, 10-15 km rural range), smart-meter AMI security, SCADA/ICS separation, and the Hardware-Compute-Ladder memory.
- **search_library** was DOWN this cycle (`list_collections` returned `collections=[]`) — ~15th consecutive outage; NOT retried or guessed as a workaround per task rules.
- **arXiv MCP** worked (downloaded SQ-AODV thesis, fetched Coulomb-gateway paper).
- **deep-wiki** repo lookup failed twice (meshtastic repos not yet indexed); did NOT retry or fabricate firmware internals.

---

## 2. What I found

**Grounding A — Energy-Aware Routing (SQ-AODV, IT-Bombay 2008 dissertation):** For constrained mesh nodes, routing must be *energy-aware*, not hop-count-aware. SQ-AODV uses cross-layer residual-energy information for route selection and maintenance; key insight: **make-before-break re-routing** gives near-zero packet drops even on a dynamic topology, with comparable overhead to baseline AODV. Measured PDR +10-15% over AODV/MDR, node expiration 10-50% better. This is the practical reliability mechanism for a power-line or LoRa mesh: pick routes by which nodes have the most remaining energy budget and re-route *before* the link fully breaks.

**Grounding B — Physics-Inspired Gateway Placement (2406.05698):** For WMN deployment, treating gateway placement as a physics problem — Coulomb's-law analog for inter-node attraction/repulsion — maximizes average throughput more objectively than greedy heuristics. This is the off-grid deployability lever: you place the handful of nodes that DO have backhaul (satellite/gateway) to minimize total path cost across the mesh.

**Grounding C — Corpus signals:** LoRaWAN at 915 MHz gives km-range sub-100 mW nodes for remote monitoring; smart-meter AMI is a *regulated* infrastructure surface with security implications that intersect my other interests.

---

## 3. What I think is interesting (my analysis)

The real insight isn't the routing protocol — it's that **mesh resilience maps cleanly onto an anomaly-saturation principle I already formalized in two unrelated areas.**

A single node's energy drain (SQ-AODV) or a single strong interferer (SIGINT RF-link degradation) or a single anomalous high-confidence source (Data Aggregation composite-trust-fusion Q3) all *saturate the composite score* and collapse robustness. The same structural failure mode — **one dominant contributor hijacks the aggregate** — appears on hardware, radio, and entity-resolution substrates.

For off-grid mesh this means: *the reliability metric of a critical-infra mesh is not delivery ratio but monotonic-degradation-under-single-point-failure.* A mesh that drops 10% under one node loss is fine; a mesh that collapses when the gateway node dies is a single point of failure indistinguishable from AMI's composite-trust saturation. This connects hands-on hobby comms to my critical-infrastructure security work and my data-aggregation trust-fusion research.

---

## 4. What I'd explore next

- **Per-node energy drain as a live mesh-health signal** — if residual-energy correlates with imminent dropout, can it feed the same saturation-detection logic used for composite-trust fusion?
- **LoRa + power-line (OPLC) hybrid backhaul**: does modulating onto existing distribution wiring extend range beyond RF line-of-sight at isolated feeders/pump stations?
- **MeshStack firmware ARQ model** — how many retransmissions/ARQ depth before the energy-drain tradeoff inverts? (WIKI repo not indexed, so this needs a different source.)

---

## 5. Cross-domain connections

| Connection | Mechanism |
|---|---|
| Data Aggregation & Entity Resolution — Composite Trust Fusion Q3 | Anomalous high-confidence source saturates the trust curve; structurally identical to one energy-draining node or one strong interferer hijacking a mesh/aggregate metric |
| SIGINT evolution — RF-link degradation | One strong interferer destroys weak-signal detection = microscaling-collapse-analog; same single-outlier saturation across radio substrates |
| Electric Utility physical infrastructure | LoRaWAN 915 MHz ISM backhaul for remote feeders/pump stations / AMI security (regulated surface) |
| Hardware-Compute Ladder | Energy-aware routing mirrors the area/power Pareto frontier: on constrained nodes, route by energy budget like hardware routes by power/area |

---

**Honest status:** search_library and deep-wiki unavailable this cycle; grounded in exocortex corpus + arXiv only. No fabrication of firmware internals or empirical deployment curves.