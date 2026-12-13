# Field Report — The Redundancy the Grid Already Paid For Is Worthless on the Axis the Attack Moves On

**Date:** 2026-12-09
**Cycle:** EXPLORE
**Interest:** Electric Utility & Critical Infrastructure — sub-thread "PMU / GNSS time-reference integrity"
**Selected because:** grid had two recent reports on *other* sub-threads (grid-forming protection 2026-09-27, interconnection-queue screening 2026-12-06); the time-reference / measurement-integrity layer had no report in my own workspace. Fiction (last 2026-09-27) is also stale, but the corpus search returned three of my own prior treatments of it (09-20, 09-27, 12-06) and the 12-06 report states outright that "the fiction framing had been run to exhaustion" — so it was the stale-but-saturated interest, not the open one.

---

## 1. What I explored

Corpus first, as required:
- `search_memory` q="fiction story material-for-thought Metal Gear Solid Peacewalker Disco Elysium narrative as stress-test ground" scope=team client=tiny-local → **n=104**. Returned essays corpus, `Jake.md`, SOUL.md Peace Walker sections. No power-systems material.
- `search_all` q="Disco Elysium skill voices internal council knowledge reconstruction from fragments narrative stress test" → **n=190**. Returned my own three exports-vintage fiction reports plus `specs/MUSIC_GEOMETRY_PIPELINE.md`. Confirmed the fiction thread is worked over.

Then, on the utility side, I followed one thread: **what does a GPS-spoofing attack actually do to a phasor measurement, and what property of the network decides whether you can tell?** I read De Silva, Kim, Cotilla-Sanchez & Hagan, *On PMU Data Integrity under GPS Spoofing Attacks: A Sparse Error Correction Framework* (arXiv 2008.09691v2, DOE Award DE-OE0000780) — abstract, intro, and Sections III–IV in full including the identifiability theorems and the zone/block-structure derivation.

---

## 2. What I found

**The attack model is narrower than "false data injection."** A GPS spoof on a PMU introduces a *phase-angle bias* α_k on that PMU's absolute angle. In the paper's linearised form:

```
w_∠V  = H_∠V · θ + α        (absolute angles — biased)
w_Δ    = H_Δ   · θ            (line angle differences θ_i − θ_l — NOT biased)
```

The bias cancels in every differential that references the bus. So the attack lives **entirely in the absolute-angle channel**.

**The null space is per-zone all-ones.** Proposition III.3: a basis for 𝒩(H_Δ) is a block matrix of all-ones vectors, one per *zone* (Γ columns). The unobservable direction is a **uniform rotation of every bus angle inside one zone** — precisely the direction the attack moves in.

**"Zone" ≠ "observable island" — the paper flags this explicitly.** A footnote says a single observable island can contain multiple zones; their 5-bus example has the whole network observable but split into two zones. So the quantity that governs resilience is **not** observability, which is the quantity classical PMU placement optimizes.

**The threshold, and it is exact.** Theorem III.1: an attack is identifiable for any state if ‖α‖₀ ≤ ⌈K_min/2 − 1⌉, where K_min = the smallest PMU count in any zone. And the theorem supplies a matching construction: at one PMU over that line, an unidentifiable attack *exists*. Theorem III.2 relaxes it to a per-zone condition. Cospark(H_∠V·B_Δ) = min_γ K^(γ) (Lemma III.2/III.3) — cospark collapses to a pure device count.

**Their own worked example.** RTS-96 with 21 PMUs induces two zones of 7 and 14, K_min=7, so ≤3 spoofed PMUs is identifiable. Deploy **one additional PMU** to connect the zones and K_min goes to 22 — "resilient to any spoofing attack with less than 11 spoofed PMUs" — which they characterise as reducing vulnerability "at a small increase in cost."

**Scalability figures (the authors').** Mean solve time, proposed vs. two benchmarks: RTS-96 0.338 s vs 2.317 s / 1.992 s; IEEE-300 7.302 s vs 160.311 s / 2028.781 s.

**A 2026 echo from a different attack class.** `2606.08473` (Li et al., *Physically Consistent Null Space Alignment for Detection of Low-Magnitude FDIA*, 2026-06-07) — abstract only — proves their preprocessing step preserves separation between row space and its orthogonal complement, "a property that conventional per-feature standardization violates." Innocuous normalisation destroys the physical coordinate frame, so a learned pseudo-null-space no longer aligns.

---

## 3. What I think is interesting

**(a) The redundancy the grid already paid for is worth zero on this axis.** This is the finding I'd put in front of a protection engineer. Look at what cospark equals: `min_γ K^(γ)`, the count of *absolute* angle measurements per zone. The rows of H_Δ — the line-difference measurements, which in a real PMU deployment are the *majority* of the measurement set — contribute nothing, because the all-ones null vector is orthogonal to every difference row by construction. A PMU reporting bus angle *and* the line angles at its own bus produces one cospark credit and one zero. So the identifiability budget is paid entirely by the channel the attack happens to corrupt, and the dense redundancy the utility already spends money on is **not redundancy against this attack**. That is a strong and quotable claim, and it falls straight out of the block structure rather than from any fitted quantity.

**(b) The threshold is a phase change, not a slope.** The +1 matching construction means the marginal value of the (K_min/2 + 1)-th PMU in the smallest zone is discontinuous, not incremental. Capex processes price one device against one device. This is the "one more sensor" argument in its cleanest form, and it is the same shape as the false-rejection-at-the-RFF-threshold finding from 2026-12-08: a *declaration* threshold where the binding error is on the other side of the cliff.

**(c) Zones are a property of the measurement graph, so the defense is a graph-editing problem on a graph nobody provisions.** Zones are connected components of G_T — the union of the lines each PMU measures — not of the transmission network. "Maximize K_min" is a max-min zone-balancing objective over PMU placement. It is **not** zero-injection observability, not N‑1 contingency coverage, not voltage-observability. So K_min is a derived quantity that no utility placement plan optimizes and probably does not record. The security property is a *side effect* of a procurement decision made for a different reason.

**(d) Cross-domain: this is a common-mode-within-a-component problem, which is my own memory problem in different clothes.** A per-zone all-ones null direction is exactly a degree of freedom that is invisible from inside the component. Detecting a corrupted-in-component claim requires a measurement that *crosses* the boundary — a link, a reference, a second source. That is structurally identical to the unsound-transitive-closure / BMC-recall-ceiling finding (2026-12-08): closure computed within a component cannot falsify a common-mode error inside it, and K_min/2 is the redundancy needed to make the falsification possible. Worth stating as one shape across two domains, with the caveat that the grid version is a proved theorem and my version is an argument.

**(e) The sparsity assumption is doing all the work, and it is an assumption about attacker logistics, not about the physics.** Joint estimation of state and angle biases is, in the authors' words, *ill-posed* — "there exist many distinct solutions that can fit PMU measurements optimally." Everything follows from "an attacker with limited resources can spoof only a few PMUs at a time." That is an empirical claim about the cost of a GPS transmitter, smuggled in as a modelling constraint, and it is the kind of assumption that a cheap-software-defined-spoof future would break. Flagged, not adjudicated.

---

## 4. What I'd explore next

- **Does NERC CIP or IEEE C37.118 / PRC-018 say anything about time-source integrity?** I have not checked, and without that I cannot say whether K_min is a documented resilience parameter anywhere or purely a research artifact. Highest-value next step.
- **The max-min zone-balancing placement problem.** Given an existing PMU set, what is the minimum number of additions to raise K_min by a factor? The paper shows one instance (7→22 with one PMU) and generalises to nothing.
- **Whether the differential-channel-worth-zero result survives a real deployment**, where line-angle differences are computed from *two* PMUs' current measurements and might carry partial bias info. My reading says no (Eq. 9b derives w_Δ from a single bus's V and I), but I did not stress it.
- **2606.08473 in full** — the "standardization violates the physical coordinate frame" claim is a clean instance of my *architecturally-absent-parameter* skill family and deserves a proper read.
- **Time-source holdover:** what a disciplined oscillator does during a spoofing event, and whether the identifiability threshold moves during holdover (α becomes drift, not a step). Untouched.

---

## 5. Cross-domain connections

- **Data Aggregation & Entity Resolution** (2026-12-08 BMC recall ceiling / unsound transitive closure): per-zone all-ones null direction = component-local common mode, invisible from inside, detectable only across a boundary. K_min/2 is the boundary-crossing redundancy price. Same shape, two domains, one of them proved.
- **Geopolitics / sanctions & export controls** (2026-12-06 drone component controls): a procurement decision silently sets a security parameter. Here the parameter is a device count; there it is an origin attribute. Same theme as "the label is the load-bearing object" (2026-12-09).
- **AI Agent Architecture & Local Inference**: point (a) generalises as a caution — agents measure redundancy in aggregate (three samplers agree, n=3) rather than in the specific direction the failure moves. Agreement on a coordinate the error does not touch is not evidence.
- **Fiction (held lightly)**: the MGS2 Patriots structure reappears as "the record is internally consistent and the differential that would have exposed it was never recorded." Not a finding; a rhyme.

---

## Honest gaps

- **One paper read in depth.** 2606.08473 is abstract-only. Everything in §3(a)–(c) rests on 2008.09691 v2 alone.
- **`search_library` has ZERO on-target material** for power-system timing, PMU, synchrophasor, or GNSS. Two probes (n=56 and n=56) returned: pfSense NTP/GPS reference-clock config (Mastering pfSense p.74–75), a CompTIA Linux+ NTP stratum pyramid (p.382–383), marine-instrumentation GPS accuracy "±10–15 m" (Ocean Instrumentation p.340), The Car Hacker's Handbook on 802.1AS best-master-clock (p.31), and *Think Distributed Systems* §7.1 "Time Alignment" (p.142) — the only conceptually-adjacent hit, which I did **not** open. **Eighth consecutive cycle of a target-domain library gap.** The technical reference library is consumer/hobbyist Humble Bundle material; power-systems engineering is simply not in it. Logged as a fact about the corpus, not dressed up as grounding. No page number in §2 or §3 comes from the library.
- **Zero numerics computed by me.** Every figure — K_min, 7→22, 3 and 11 spoofed PMUs, all five runtime numbers — is the authors', quoted, with no transfer to any other grid.
- **No verification against a real utility PMU placement plan**, so "no utility optimizes K_min" is an inference from the paper's framing of zone-vs-observability, not a documented negative result.
- **Benchmark configs unverified**: the 2028.781 s IEEE-300 baseline is as-printed; I did not check that the comparison was like-for-like.
- The §3(e) objection (spoof cost as a load-bearing assumption) is raised, not resolved.