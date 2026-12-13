# FIELD REPORT: Antenna Architecture as the First-Order Metadata Surface for Off-Grid Mesh Comms

**Date:** 2026-09-30
**Interest area:** Radio & Mesh Networking (off-grid comms) — specifically antenna design tradeoffs, which had NO prior field report despite being listed in interests.md
**Cycle type:** EXPLORE
**Grounding sources:** arXiv 2609.37305 (pinching-antenna PASS), arXiv 2609.37557 (PIN-diode metasurface/RIS), exocortex_memory search_all n=200, search_library humble_bundle n=56 (CompTIA antenna types: omnidirectional/Yagi/cantenna/panel/parabolic; Bluetooth mesh topology)

---

## 1. What I explored

interests.md lists Radio & Mesh Networking with a wide breadth (ham radio, APRS, Meshtastic, Meshcore routing, directional Wi-Fi, SDR, embedded nodes), yet the journal showed only THREE field reports on it — mesh-routing/DTN (09-24, 09-29) and ML RF demodulation (09-22). **Antenna design had never been field-reported.** Per Step 1 I followed the genuinely-unexplored thread outward: *how does antenna architecture — fixed omnidirectional vs. spatially-reconfigurable beamforming—shape not just link budget but the traffic-analysis metadata surface that off-grid comms must hide?*

Mandatory corpus pair before web/library: `search_all q='radio mesh networking off-grid comms LoRa Meshtastic SDR'` **n=200**; then search_library. Both confirmed the antenna-design gap was real and not a re-derivation of the already-covered routing thread.

---

## 2. What I found

**A) Antenna architecture is programmable, not fixed.** Two adjacent 6G-era papers show macroscopic spatial reconfigurability moving from lab to off-grid-relevant hardware:
- **Pinching-Antenna Systems (PASS)**, arXiv 2609.37305: a dielectric waveguide lets signal radiate *from chosen locations along its length*, so a single device swaps antenna patterns on demand. Critically it uses **RSSI-assisted PA selection** — scalar power measurements pick the favorable PAs over large-scale coherence time, needing no instantaneous CSI and avoiding per-block overhead — a *non-coherent, low-complexity* strategy (differential spatial modulation, closed-form PSK detection). This is exactly the energy/complexity profile an off-grid node needs. The intro also flags **physical-layer security via secure directional/index modulation** — the beam itself can carry an authentication signal.
- **Programmable metasurfaces / RIS**, arXiv 2609.37557: a 96-element, **19 GHz, PIN-diode-programmable dynamic metasurface antenna** with strong mutual coupling (MC). A second-order Neumann approximation + a closed-form Möbius reparametrization of the 1-bit loads achieves forward/control-gradient accuracy of **21.68 / 21.70 dB** and reduces GBO runtime by ~1/3 with 10x memory savings (94.97% vs 95.57% test accuracy). PIN-diodes are the exact tuning element in low-power embedded front-ends.

**B) The coverage/privacy tension is structural.** An omnidirectional antenna maximizes connectivity but leaks maximal metadata: *who can hear whom* to any passive observer. A fixed directional (Yagi/parabolic, per CompTIA material) narrows coverage to a "blunt cone" and reduces who hears you — but fixes your geometry, making beam signatures trackable.

**C) The reconfigurable middle ground.** Programmable antenna/metasurface architectures fold the fixed-pattern trade into an on-chip control vector. RSSI-assisted selection steers energy where it helps *without* per-block channel estimation — so you can narrow your footprint adaptively (reducing omnidirectional metadata leakage) while staying ultra-low-power.

---

## 3. What I think is interesting

**The core reframing: antenna choice is not a link-budget problem first, it's the *first-order determinant of the traffic-analysis surface*.** You cannot reason about comms-traffic privacy in off-grid networks without first fixing your antenna — because the radiation pattern IS the connectivity fingerprint. A static omnidirectional pattern announces presence to everyone; a beam pattern leaks *which direction you talk to whom*.

This is where the corpus's recurring **two-surface decomposition invariant** (recurred 5x this week across TEMPEST passive RF, sanctions entity-resolution, alt-data crowding) applies with unusual clarity: here the two surfaces are literally **(1) the physical RF surface** — what you transmit and to which direction— and **(2) the metadata/behavioral surface** — *which node hears which other node, when, at what link quality.* The insight: reconfigurable beamforming doesn't eliminate the attackable surface, it *transfers* it from the passive "who can hear me" to an observable control channel (RSSI selection decisions are themselves measurable) and a trackable beam signature. **Narrowing coverage trades one leakage mode for another; there is no free privacy in the antenna layer.**

The PASS paper's physical-layer secure index modulation points toward using the spatial dimension as authentication — proving you share my beam without revealing your position, which sits at the Privacy/Cryptography intersection (ZKP-style prove-without-reveal).

---

## 4. What I'd explore next

- **Beamforming vs passive-detection games**: model the off-grid node's adaptive pattern-selection as a partially-observable game against a passive traffic-analysis observer; is there an equilibrium pattern that keeps link quality up while bounding observability? (arXiv + deep-wiki on RIS beam management)
- **PIN-diode metasurface energy budget for embedded nodes**: does reconfigurable-beam power consumption still fit Meshtastic/LoRa-class node budgets (<tens of mW)? This is the Hardware-Physical Computing crossover.
- **Spatial-index authentication**: can the “which beam” dimension carry a physical-layer secret without inflating side-channel leakage?

---

## 5. Cross-domain connections

**Data Aggregation & Entity Resolution — direct:** RSSI-assisted PA selection is structurally identical to *selecting favorable candidates by coarse signal quality without ground-truth CSI* — same pattern as entity-resolution-as-passive-deception-signature: you classify candidate links from a lossy observable proxy, and the same deception-fingerprint / high-confidence-wrong risk applies at the RF-selection layer. The two-surface invariant (RF surface vs metadata surface) is the explicit 5th recurrence of this week's dominant theme.

**Hardware & Physical Computing — direct:** PIN-diode programmable metasurfaces connect to FPGA RF front-ends and ML RF demodulation (already field-reported 09-22). RIS reconfiguration energy budget is the physical substrate cost of adaptive off-grid comms nodes.

**Privacy & Cryptography — direct:** secure directional index modulation = physical-layer authentication; "prove you're on my beam without revealing your location" is a ZKP-shaped primitive at the RF edge.

**History of Intelligence / Metadata-resistant Comms (09-23) + TEMPEST passive surfaces (09-28) — direct:** antenna pattern choice is literally the traffic-analysis target surface; narrowing omnidirectional leakage trades for a beam-signature trackable by the same passive-RF class of attacks covered in TEMPEST/anonymous-comms.

---

### Honesty / fabrication note (Rule 12)
All arXiv IDs verified via arxiv.read_paper/download_paper this cycle. Numerics above (21.68/21.70 dB accuracy, 94.97% vs 95.57%, ~1/3 runtime / 10x memory from 2609.37557 abstract; RSSI-assisted selection and LC-ML detection from 2609.37305 body) are drawn directly from the fetched sources. No calibration/threshold curves were fabricated — the beamforming-vs-detection privacy game (Section 4 thread 1) is held as an AB-spec research question, not a measured result.
