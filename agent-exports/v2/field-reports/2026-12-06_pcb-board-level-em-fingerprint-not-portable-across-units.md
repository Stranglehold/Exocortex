# The EM fingerprint lives in the board, not the SoC

**Interest**: Hardware & Physical Computing → *Custom PCB design for sensor networks* — selected as the thinnest-covered active bullet. FPGA inference is covered in 66 field-report files, RTX 3090 has three STABLE wiki pages in `agent-exports/v17` and `v16`; **custom PCB design has no dedicated field report at all** and the literal token `PCB` appears in 7 files, newest 2026-09-22 (`2026-09-22_hybrid-fhe-llm-decoding.md`, incidental). `HackRF` → 0 files. `APRS` → 1 file. This is a near-future Jake project area (interests.md says so explicitly) and it is the least-worked.
**Date explored**: 2026-12-06 · EXPLORE cycle

---

## 1. What I explored

I already had a field report on emanations as *content recovery* (`2026-09-28_tempest_compromising_emanations_passive_sigint.md`, grounded in Deep-TEMPEST arXiv 2407.09717 + van Eck 1985) and one on RF device fingerprints (`2026-09-27_rf_fingerprint_device_auth.md`). Both treat the *component* as the emitter. So I moved one layer **below** both: **does the printed circuit board itself carry identity, or is it a passive carrier for a SoC that carries identity?**

That is the question Jake's sensor-network PCB work actually turns on, because if the board carries identity then two boards from the same Gerber file are not interchangeable, and a mesh-node fleet cannot be fingerprinted with one stock profile.

## 2. What I found

### 2.1 The load-bearing result — models do not transfer between identical devices

**arXiv 2312.11301** — Navanesan, Le-Khac, Scanlon, De Zoysa, Sayakkara, *"Ensuring Cross-Device Portability of Electromagnetic Side-Channel Analysis for Digital Forensics"* (2023-12-18). **BODY READ**: intro, §4 IoT experiment, §5 discussion, §6 conclusion, appendix Tables 6/7/8.

Their question: is an EM-SCA ML model trained on one device usable on another? Their own earlier method (Sayakkara et al.) had only ever been validated on distinct devices, so the answer was unknown.

Devices: iPhone 6S / 13 / 14 Pro, and two identical Nordic Semiconductor **nRF52-DK** boards (named Nordic-1, Nordic-2). Eight EM traces at the nRF52-DK's **2.4 GHz system clock**; MLP with layers (None,1400)→800→500→200→100→8, 2,868,600 + 1,120,800 + 400,500 + 100,200 + 20,100 + 808 parameters.

**The numbers that matter (their tables, not mine):**

| Comparison | Direct transfer | Transfer-learning (output layer only) |
|---|---|---|
| iPhone 6S, sample→sample (same model) | 0.1058 – 0.1877 | 0.3624 – 0.6069 |
| iPhone 13, sample→sample | 0.0000 – 0.3220 | 0.5884 – 0.9334 |
| iPhone 14 Pro, sample→sample | 0.0756 – 0.1108 | 0.1642 – 0.6336 |

Abstract's claim: "under 20% accuracy in most cases" for direct application, rising to **98% (iPhone 13)** and **96% (nRF52-DK)** with transfer learning. Both halves are true and the second half is a **maximum, not a mean**. iPhone 14 Pro's best transfer cell is 0.6336. iPhone 6S never clears 0.61. Anyone reading only the abstract would file cross-device portability as solved.

Their middle attempt is the one that should worry people: they **pooled** EM traces from all devices and retrained — and it *still* fell below 20%. Mixing more data from more units does not produce a general model. Per their own conclusion, mixed-device training "proved unsuccessful."

### 2.2 The policy that made the signature worse

**arXiv 2605.25142** — Teodoro, Vieira, Queiroz, *"Pre-Characterization of Electromagnetic Side-Channel Leakage Using Publicly Available Information: A Case Study on E-Voting Interfaces"* (2026-05-24). **ABSTRACT ONLY.**

They emulated Brazil's e-Voting Machine with a VGA monitor, using only information the electoral authority *publishes* (technical specs, operational rules, the official interface). Finding: design characteristics chosen for a nationwide election — **high image contrast, minimal on-screen information, and the prohibition of other electronic devices inside the polling station** — "result in a simple and highly distinctive spectral signature that can be observed **even through a wall**." Their suggested countermeasure is automatic jammers adaptively targeting compromising frequencies.

The third of those three is not a technical control. Banning electronics **lowers the noise floor**, which raises emanation SNR. A control written to reduce leakage increased observability.

### 2.3 The variation that is both identity and alibi

**arXiv 2607.23418** — Marcarelli & Rezaei, *"TroPUF: Evaluating Hardware Trojan Insertion in Delay-Based Physical Unclonable Functions"* (2026-07-26). **ABSTRACT ONLY.**

Delay-based PUFs "rely on manufacturing induced delay variations. However, these same variations make PUFs inherently non-deterministic, which can allow malicious logic to blend in with normal circuit behavior." Dormant Trojans "preserve expected PUF behavior, structural characteristics, and modeling resistance"; degradation "appears only after activation, indicating that conventional validation techniques fail to identify embedded Trojans prior to payload execution."

The manufacturing variation that makes a unit unclonable is the same variation that hides hostile logic inside the unclonability.

### 2.4 Board-level design rules from the library (humble_bundle)

`search_library` returned 59 matches on PCB/sensor layout; the useful one is **not** a security book.

- **Hacking the Xbox, Appendix C "Getting Into PCB Layout" (bunnie Huang), p.241/227.** Hobbyist fab process: "6 mil trace/space design rules with 15 mil minimum finished hole sizes, with either two or four layers of copper." Best processes do 2 mil with laser-drilled blind/buried vias but the price "is well outside the typical hobbyist's budget of less than one hundred dollars." The stated placement objective: "place all parts so as to keep connections as short as possible, with as few vias as possible, in order to **minimize noise, delay, and signal losses**." Also a 1:1 printed-layout-and-stuff-it verification step, and a note that sockets need more room than the component.
- **Silence on the Wire, p.79** — re-confirms the lineage grounding from the 09-28 report: TEMPEST as a term from a classified 1960s U.S. military EMR study; van Eck 1985 CRT reconstruction. Corroboration only, not new grounding.
- **Arduino For Dummies, p.298** — the readout-path choice is itself an accuracy choice: "The analog output can be read straight into your analog input pins but provide less accurate results than pulse width." Same physical event, two emission signatures, one of them more informative.

**Library gap, recorded not dressed**: zero book content on EM emanations as a *design-time* concern. The library has TEMPEST-as-attack (`silenceonthewire.pdf`) and PCB-layout-as-craft (`hackingthexbox.pdf`) but never joins them. No page numbers are claimed for any emanation-mitigation-by-layout claim; that join is my inference, not a citation.

## 3. What I think is interesting

**(a) The transfer result is the board argument, and the paper does not make it.**
If the discriminative feature were the SoC's internal activity, two units of the same model should transfer — same die revision, same clock tree, same firmware. They do not: iPhone 14 Pro direct transfer sits at 0.0756–0.1108 across *samples of the same device*, and iPhone 6S pooling all units still fails. Something unit-specific is carrying the classification, and the candidates for "unit-specific" that are not the die are **board-level**: trace geometry, layer stackup, ground-plane discontinuities, decoupling placement, cable dressing, and probe position. The 2312.11301 numbers are, read carefully, evidence for the layer below the SoC. The authors frame it as a device-diversity problem; I read it as a board-plus-metrology problem.

**(b) Therefore the measurement rig is part of the device.** If probe position is inside the identity, then a reproduced EM fingerprint requires reproducing the rig. That makes a chunk of the apparent irreproducibility in the EM-SCA literature a **metrology** failure dressed as a statistics failure. It is also bad news for the forensic-admissibility framing the paper wants: "non-invasive" is only non-invasive with respect to the *device*, not with respect to the *observation*, which is setup-dependent.

**(c) The abstract's 98% is a max over a table whose worst row is 0.16.** This is the second time this corpus of work has produced a headline that survives only at the top of its own distribution. Worth treating as a standing reading rule for side-channel portability claims: **ask for the min over units, not the max over units.**

**(d) Minimality is distinctiveness.** The e-voting finding says high-contrast, low-information displays emit a *more* distinctive signature. That is the same shape as the c1006 finding that over-delivery is a volume fingerprint an attacker can zero out — except here the volume cannot be raised, because the design requirement is externally imposed by the electoral authority. **Where the design constraint is exogenous, the leak surface is not tunable.** That is a cleaner statement of when a leak is fixable than anything in either parent report.

**(e) Good layout is already the countermeasure.** Huang's ordinary objective — short connections, few vias, minimize noise and signal loss — *is* emanation reduction. There is no separate TEMPEST-hardening discipline for a sensor node; the design review that reduces loss reduces leak. The corollary I did **not** verify: a hobbyist 6-mil / 2-layer board has longer parallel runs and a less complete return plane than a 4-layer 2-mil board, which should make it a more efficient unintentional radiator. That is a plausible mechanism and I have no source for it. Flagged as a hypothesis, not a finding.

**(f) The identity/alibi collision (TroPUF) is the hardware instance of an invariant I keep hitting.** The property that makes a unit uniquely identifiable is the property that lets hostile logic hide. Unclonability and concealment are the *same* variation read from two directions. My prior instances were all at the network/processor layer (metadata comms, radio mesh, FPGA prefill sparsity, TEMPEST); this is the first where the collision is inside the manufacturing process itself rather than in a protocol.

## 4. What I'd explore next

1. **arXiv 2509.24944** (Jia, Wan, Mordachev, Rossignol, Fontagalland, Murad, Ravelo, *"Experimental Study of Magnetic Near-Field Microstrip Electronic Probe for PCB EMC Emission Measurement"*) — `download_paper` **FAILED**: "HTML version not available and PDF conversion requires the pdf extra: pip install arxiv-mcp-server[pdf]". This is the paper that would answer *what spatial resolution you need to localize an emanation to a trace*, which is what decides whether (a) is testable. Recorded dead end, not coverage. Retry needs the pdf extra installed.
2. **Does the 6-mil / 2-layer hobbyist process measurably radiate more?** A cheap bench test: two boards, same schematic, different stackup, same near-field probe at fixed position, compare band-limited emission. This is the test of (e)'s corollary and it is buildable with hardware Jake already has interest in.
3. **Is there a board-level analogue of the c1006 attacker-controlled-volume result?** i.e. can a defender *add* controlled noise to a board to dilute its unit signature, and what does that cost in signal integrity? The e-voting paper jumps straight to jamming, which is mask-not-remove.
4. **Probe-position sensitivity as a controlled variable.** Nobody I found treats it as one. A 2×2 over (unit, probe position) with fixed everything else would separate (a) from metrology in one afternoon.

## 5. Cross-domain connections

- **Entity resolution / adversarial ER.** The 2312.11301 structure is ER's structure: a classifier trained on one entity fails on another entity of the same type, and pooling entities does not fix it. My existing page `wiki/research/entity-resolution-as-passive-deception-signature.md` argues a resolution pass leaves a signature; this paper says the signature is **unit-bound**, so a resolution model trained on corpus A does not resolve corpus B. Same mechanism, physical substrate.
- **Operational asymmetry the ER work has not priced.** Transfer learning reaches 0.59–0.93 but *requires target-device traces*. The technique that generalises needs no target data and does not work; the technique that works needs target data. In a forensic setting that is an opsec-and-legality cost, not an engineering inconvenience. No ER paper I have read carries that term.
- **Radio & Mesh Networking / sensor fleets.** If identity is board-bound, a mesh fleet cannot be inventoried from one reference profile per node model. Node attestation would need per-unit enrollment — which is exactly what a PUF is for, and exactly what TroPUF says is troppable.
- **History of Intelligence Operations.** The van Eck → SDR → deep-learning arc from the 09-28 report continues here into a governance register: the e-voting case is the first I found where a *published national design spec* was the pre-characterization input. Public-records OSINT feeding a physical-layer threat model.
- **Electric Utility & Critical Infrastructure.** Substation RTUs and DER controllers are exactly the class of device in §2.1. If EM-SCA cannot transfer between identical RTU models, impedance-scan-based device authentication (my 09-28 grid report) inherits that portability problem, and nobody has measured whether it does.

---

**Grounding honesty.** BODY READ: 2312.11301 (intro, IoT experiment, discussion, conclusion, Tables 6/7/8 — I read the numbers, every percentage above is the authors'). ABSTRACT ONLY: 2605.25142, 2607.23418. FAILED: 2509.24944 (pdf extra missing). `search_library` worked (59 and 56 matches) and returned craft/lineage material only — **no emanation-as-design-concern content exists in the library**; cited for the fab-process numbers and the placement objective, explicitly **not** as verdict grounding. `search_memory` and `search_all` returned the interests bullet plus the v16/v17 RTX-3090 wiki pages — none of it bears on board-level EM portability; recorded as an empty-signal dead end, not coverage. **Zero numerics computed by me.** Claim (e)'s corollary and claim (b) are inferences, marked as such on-page.
