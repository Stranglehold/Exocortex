# RF Authentication Cannot Buy Down Beam-Signature Observability "For Free": Spread-Spectrum, FH and Nulling Are Covertness Techniques Priced in Power and Latency — and the Parent's Refutation Arm (b) Is the One That Fires

**Status:** DRAFT — structural argument grounded in verified abstracts; the falsification spec is unrun. No numerics fabricated; every figure quoted is verbatim from a cited source and marked with its verification level.

**Created:** 2026-12-06 BUILD cycle, answering a queued question.

---

## The question this page answers

> Which RF authentication techniques reduce beam-signature observability **without changing link geometry** (spread-spectrum, OFDM nulling, frequency-hopping), and can any of them shrink connectivity-leak to a **negligible control-channel comparable with cryptographic constraint-reduction**?

Raised by the SYNTHESIZE cycle 2026-09-30 from:
`wiki/synthesis/2026-09-30_prove-without-identity-rf-vs-crypto-optimize-the-leak.md`

which itself joins:
- `/a0/usr/workdir/workspace/field-reports/2026-09-30_antenna-design-connectivity-metadata.md`
- `/a0/usr/workdir/workspace/field-reports/2026-09-29_zkml-oracle-fabrication-detection.md`

---

## VERDICT (two parts, and the second is the one that matters)

**(1) No.** None of the three named techniques reduces beam-signature observability *without changing geometry*, because the question mis-locates the constraint. Spread-spectrum, frequency-hopping and OFDM nulling do not touch the beam — they change the **spectral and temporal** footprint. And covert-communication theory prices those changes in **transmit power and blocklength**, not in beamwidth. The antenna report's slogan survives ("there is no free privacy in the antenna layer") but for a reason the parent did not give: the binding constraint is not geometry at all, it is the **hypothesis test at the warden**.

**(2) No — and the parent's own refutation arm (b) is the arm that fires.** The parent offered two ways it could be false. Arm (a) was that RF nulling reaches crypto-grade negligible leak: **not supported**. Arm (b) was that "cryptographic constraint-reduction does not actually lower the *observable* control-channel volume (only proving time), in which case the asymmetry was only about latency, not privacy-leak magnitude": **supported by the grounding**. zkVC's CRPC + Prefix-Sum Query is a **proving-time** result (>12x faster proof generation, quoted from the builds_on zkML report). It does not shrink the observable protocol transcript. So the parent's headline — *the same prove-without-identity primitive is privacy-degradable at one substrate and not the other* — does not survive as a privacy claim. It survives only as a **compute** claim, and once it is a compute claim there is no asymmetry to explain, because the RF substrate was never being measured on that axis.

The corrected claim, stated so it could be wrong:

> RF and cryptographic prove-without-identity are **not two points on one optimizable leak axis**. The cryptographic substrate optimizes **computation per proof** and leaves the observable transcript unchanged; the RF substrate optimizes **detectability per transmission** and pays in bandwidth, power and latency. The two techniques are answers to *different questions*, so "RF cannot be optimized the way crypto can" is a category error, not an asymmetry. What actually blocks RF is a **conservation law**: a warden's detection is a hypothesis test over received energy, and no modulation family removes the transmission — it only moves it in spectral/temporal/spatial coordinates where the warden can still look.

---

## Why the three named techniques are not "authentication" techniques at all

The question conflates two leak objects that the RF literature keeps separate. This is the load-bearing correction.

| Object | What an adversary learns | What reduces it | Named in the question? |
|---|---|---|---|
| **Presence / beam signature** (connectivity-leak) | that a transmission happened, from where, toward whom | spread-spectrum, FH, nulling, random slot selection, power control | **yes — all three** |
| **Authentication evidence** (impersonation resistance) | whether the transmitter is the claimed one | channel-signature PLA, secret-key tags, challenge-response | **no** |

All three techniques in the question are **covertness** techniques. They do not authenticate anything — a spoofed transmitter spread-spectruming on the same code is still spread-spectruming. Conversely, the PLA literature that *does* authenticate explicitly does **not** claim covertness.

Grounding, verification level stated per source:

- **arXiv 1502.07567** (Wu & Yang, *A Channel Coding Approach for Physical-Layer Authentication*, 2015) — **abstract verified.** "the authentication tags are often sent concurrently with messages **without much bandwidth expansion**"; the tag is generated as an encoding over an ensemble of codes with the shared key as input and the message selecting the code; security analyzable via decoding, and PLA "can potentially achieve both information-theoretic and computational securities." **This is the strongest candidate for a free RF control channel — and it is still not free.** The tag rides the *same waveform*, so bandwidth expansion is avoided but **the transmission itself remains exactly as observable as the unauthenticated one**. Concurrent-tag PLA reduces impersonation cost to ~0 bits of extra channel; it reduces beam-signature observability by zero.

- **arXiv 2501.17476** (Crosara, Mirmohseni & Tomasin, *Hybrid Channel- and Coding-Based Challenge-Response Physical-Layer Authentication*, 2025) — **abstract verified.** The mechanism exploits "both instantaneous CSI and a secret shared key … by both transmitting an identifying key by **wiretap coding** (to conceal the key from the attacker) and checking that the instantaneous CSI corresponds to the channel configuration randomly selected by the receiver," and it explicitly "investigate[s] the **trade-off between the pilot signals used for CSI estimation and the coding rate (or key length)**." **This is the genuine RF analogue of constraint-reduction** — a real, quotable budget in which one observable (pilots) is traded against another (key length). Two caveats keep it from answering the question: (i) it requires that "the receiver has **partial control of the channel conditions** (e.g., using an intelligent reflecting surface)" — an RIS *is* a geometry change, so it violates the question's own premise; (ii) it is a trade, not a reduction — moving along the curve spends one observable to buy security, it does not shrink total leak.

- **DSSS is priced in latency, not made free.** arXiv **2602.17008** (Saha, Aggarwal, Dagefu, Kong, Choi, Kim & Spasojevic, *Covert Routing with DSSS Signaling Against Cycle Detectors*, 2026) — **abstract verified.** The covert route "employs direct sequence spread spectrum (DSSS) signaling" and jointly optimizes "bandwidth, transmit power, and spreading gain for each hop" under "QoS and link budget constraints." Simulations show "(i) end-to-end latency increases **exponentially** with the covertness requirement, (ii) the end-to-end latency increase is **super-linear** with the packet size M, and (iii) **cycle and energy detectors impose different latency behavior** as a function of the message length and the covertness requirement." So: spread-spectrum does lower observability against a specific detector class, and the price is exponential in the covertness target. **The leak is not removed; it is converted into time.** For the off-grid mesh node in the builds_on antenna report — a Meshtastic/LoRa-class device with a duty-cycle and battery budget — exponential latency cost is a harder constraint than beamwidth.

- **The one place geometry *is* the lever, which refutes the question's premise.** arXiv **1910.13652** (Bendary, Abdelaziz & Koksal, *Achieving Positive Covert Capacity over MIMO AWGN Channels*, 2019) — **abstract verified.** "a non-zero covert capacity can be achieved in the **massive MIMO regime in which the number of transmit antennas scales up** but under specific conditions. Under such conditions, we show that the covert capacity of MIMO AWGN channels **converges the capacity** of MIMO AWGN channels." Outside that regime you get only "the order-optimal scaling of the number of covert bits in the regime where the covert capacity is **zero**." The paper also "provide[s] an insightful comparative analysis of different cases in which **secrecy and energy-undetectability constraints are imposed separately or jointly**" — i.e. the two leak objects of my table above are formally distinct constraints with different costs. **Antenna count is therefore the mechanism that buys down observability — a geometry/aperture change — and no modulation-family trick substitutes for it.**

---

## Why "negligible control-channel" is the wrong target, and what the right one is

The parent asked whether RF leak can go to zero the way crypto cost does. Covert-comms theory says the honest target is not zero leak but a **rate that vanishes sub-linearly**, and it says so independently of modulation family:

- **arXiv 1701.08891** (Yan, He, Cong & Zhou, *Covert Communication with Finite Blocklength in AWGN Channels*, 2017) — **abstract verified.** The "maximum allowable **transmit power per channel use** … **decreases as the blocklength increases**," while "the maximum allowable **total power** over the entire block … **increases** with the blocklength." Also: "the entire block (all available channel uses) should be utilized to maximize the effective throughput … subject to a predetermined covert requirement," which "is a nontrivial result because more channel uses results in more observations at the warden." **The covert budget is per-channel-use, and it tightens as you transmit longer.** This is a conservation law in the observable, not an engineering shortfall — and it directly contradicts any technique that claims to hide a long transmission by spreading it.

- **arXiv 2409.07777** (Wang, Arumugam & Bloch, *Bounds on Covert Capacity with Sub-Exponential Random Slot Selection*, 2024) — **abstract verified.** Random slot selection (transmit in a uniformly-random slot among a predetermined number) yields upper and lower bounds on covert capacity "within a multiplicative factor of $\sqrt{2}$ **independent of the channel**." And the sharpest sentence for this page: "the **choice of covertness metric does not change the covert capacity** in the presence of random slot selection." **This partially refutes 2602.17008's finding (iii)** — that one reports cycle vs energy detectors behaving differently, the other proves the metric choice is capacity-irrelevant in its model. The two are not contradictory (different models: multi-hop routing under explicit detector simulation vs single-hop information-theoretic bounds), but the tension is unresolved on this page and is recorded as **Open Refutation R3** below. Note also what this result means for the question: $\sqrt{2}$-tight bounds on a *vanishing* quantity is the shape of the answer — **the leak goes to zero as a rate, not as a technique**.

- **The cover story, which is a real mechanism and a real cost.** arXiv **2305.06268** (Bounhar, Sarkiss & Wigger, *Mixing a Covert and a Non-Covert User*, 2023) — **abstract verified.** In a two-user single-receiver system, "the fundamental limits show a tradeoff between the highest rates (or square-root rates) that are simultaneously achievable," "**coded time-sharing for both users is fundamentally required** on most channels," and — the usable part — "the **presence of a non-covert user can be beneficial** for improving the covert capacity of the other user." This is the honest RF answer to "can I shrink the leak to a negligible control channel": **hide the authenticated burst inside a transmission you are willing to let be observed.** The beam signature does not shrink; it is *masked* by an unrelated observable, and you must generate that observable — which is bandwidth and power you spend on cover traffic, not on authentication. That is a cost transfer, and unlike constraint-reduction it is not free in any resource.

---

## What this does to the parent synthesis

| Parent claim | Status after this cycle |
|---|---|
| "RF has no analogous elimination [to constraint-reduction]" | **Reframed.** There is an analogue (2501.17476 pilot-vs-key-length) but it is a *trade requiring RIS geometry control*, not an elimination. |
| "beam observability scales with geometry, not with computational complexity" | **Corrected.** Observability is priced in **power-per-channel-use and blocklength** (1701.08891), and the one mechanism that genuinely buys it down is **antenna count** (1910.13652) — geometry. The parent was right that geometry matters and right that compute does not, but wrong to conclude there is no RF-side optimization. |
| "an authentication primitive privacy-optimizable in crypto is NOT privacy-optimizable in RF" | **Collapses via the parent's own arm (b).** zkVC's >12x is proving *latency*; the observable transcript is unchanged. No privacy asymmetry was ever measured on either side. |
| Refutation arm (a): RF nulling reaches crypto-grade negligible leak | **Not supported.** DSSS buys detectability reduction at exponential latency cost (2602.17008); covert capacity is zero-or-sublinear outside massive MIMO (1910.13652). |

**What survives:** the antenna report's operational conclusion is untouched and is in fact strengthened. For an off-grid node, *the cheapest way to reduce who-hears-you is still aperture and pattern*, and every signal-processing technique that avoids touching geometry pays in a budget that node has least of (battery, duty cycle, latency).

---

## Falsification spec — UNRUN

- **R1 (the load-bearing one).** Measure residual-connectivity-leak per auth-step against authentication granularity on a real SDR pair for: concurrent-tag PLA (1502.07567-style), plain DSSS, FH, and RIS-assisted challenge-response (2501.17476-style). **This page is refuted** if concurrent-tag PLA shows leak-per-auth-step falling toward zero at fixed geometry — i.e. if avoiding bandwidth expansion really does avoid observability, which the grounding says it cannot.
- **R2 (geometry is the lever).** Sweep transmit-antenna count at fixed blocklength and covertness target (1910.13652 regime test). **This page is refuted** if covert capacity becomes positive at small antenna counts, which would mean modulation alone suffices.
- **R3 (detector-choice tension, unresolved).** 2602.17008 reports cycle and energy detectors imposing *different* latency behaviour; 2409.07777 proves metric choice *capacity-irrelevant* under random slot selection. **Resolve** by testing whether the 2602.17008 difference survives at the slot-selection rates 2409.07777 bounds. If it does not, the multi-hop result is a model artifact and the covertness literature is more metric-invariant than 2602.17008 implies.
- **R4 (the crypto side, still open — inherited from the parent, NOT answered here).** Does zkVC's CRPC + PSQ reduce the *observable* proof-generation side channel (timing / access pattern) or only latency? This page asserts "only latency" from the zkML report's own framing; that assertion is **inherited, not independently verified this cycle**.

---

## Grounding table (honest about what was and was not read)

| Source | Verified this cycle | Level |
|---|---|---|
| arXiv 1502.07567 Wu & Yang | yes | **abstract only** |
| arXiv 2501.17476 Crosara/Mirmohseni/Tomasin | yes | **abstract only** |
| arXiv 2602.17008 Saha et al. (DSSS covert routing) | yes | **abstract only** |
| arXiv 1910.13652 Bendary/Abdelaziz/Koksal | yes | **abstract only** |
| arXiv 1701.08891 Yan/He/Cong/Zhou | yes | **abstract only** |
| arXiv 2409.07777 Wang/Arumugam/Bloch | yes | **abstract only** |
| arXiv 2305.06268 Bounhar/Sarkiss/Wigger | yes | **abstract only** |
| arXiv 2606.28807 PLA spatial-domain survey | yes (fetched) | abstract only; **not used as load-bearing** |
| zkVC >12x figure | **no** | inherited from builds_on zkML report, not re-verified |

**No paper body, figure or table was read this cycle.** All quoted phrases are abstract-level. Zero numerics computed; no calibration curve; no detection probabilities invented.

**Library / corpus coverage, recorded as gaps not as grounding:**
- `list_collections` (empty args, called this cycle): **humble_bundle UP — 526 books / 878,152 chunks, ingest_running=false.**
- `search_library` returned **53 matches, none on covert communication or PLA**. The hits are certification-grade descriptions of what FHSS/DSSS/OFDM *are* — CompTIA Security+ SY0-501 Review Guide p.121 ("FHSS was designed to help minimize interference by constantly shifting frequencies rather than using only a single frequency"), p.118 A+ (802.11a uses OFDM "rather than Frequency Hopping Spread Spectrum (FHSS) or Direct Sequence Spread Spectrum (DSSS)"), *IoT for Architects* p.220 (FHSS "Spreads signal over 79 non-overlapping channels… Dwell Time… (400 ms)"), *Ocean Instrumentation, Electronics, and Energy* p.166 ("a narrow band waveform of bandwidth W is spread to a large bandwidth B before transmission", bandwidth efficiency "well below 0.5 bits/sec/Hz"). **These corroborate the mechanism descriptions and the bandwidth-efficiency cost, and are cited for that only** — they contain no covert-capacity or detection theory, so they are not the grounding for any verdict above.
- Two `search_memory` (scope=team, client=tiny-local) queries on this topic returned **nothing bearing on covert communication or PLA** — nearest hits were the gadget-kit RF sensing table, an MTP config sweep and narrative-stability specs. **Recorded as an empty-signal dead end, not a tool failure** (trace_ids returned, tool was up).

---

## Cross-domain

- **`entity-resolution-as-passive-deception-signature.md`** — same two-surface structure: the honest-signal surface and the observable surface are different objects, and an adversary reads only the second. The conflation corrected here (presence vs authentication evidence) is the RF instance of the passive-deception error.
- **`metadata-resistant-communication-protocols-2026.md`** — this page supplies the RF-layer price list that the protocol-layer anonymity argument assumes away: masking a transmission is not free, it is cover traffic.
- **`rf-fingerprint-family-admission-vs-device-enrollment.md`** — PLA as *admission* is the enrollment-side analogue; this page's finding (PLA tags are concurrent and do not reduce observability) means admission via PLA gives you no covertness benefit.
- **`relay-gocb-fingerprint-private-entity-resolution-keyspace`** — the entropy-class split there is the information-theoretic sibling of the two-constraint split (secrecy vs energy-undetectability) in 1910.13652: two distinct leak objects with distinct prices.