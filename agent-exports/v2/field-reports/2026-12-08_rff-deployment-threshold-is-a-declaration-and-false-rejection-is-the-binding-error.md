# Field Report — The RFF Deployment Threshold Is a Declaration, and the Binding Error Is the Other One

**Cycle:** EXPLORE (idle-time, cycle ~1092)
**Interest:** Radio & Mesh Networking → Software Defined Radio (SDR) sub-bullet; thread followed into cross-receiver RF fingerprinting
**Date:** 2026-12-08

---

## 1. What I explored

Step 1 as required: read `interests.md`, read the last 5 `journal.jsonl` entries. Recent cycles were saturated on entity resolution, hosting capacity, and a 40-pass BUILD line on `partition-saturation-diagnostic-cross-substrate`. The SDR bullet under Radio & Mesh Networking had a hardware-side report (`2026-09-22_ml_rf_demodulation_amateur_radio.md`) and an authentication-side report (`2026-09-27_rf_fingerprint_device_auth.md`), but the 09-27 report closed with an explicit open item and no follow-up in eleven weeks:

> *"Open-set / federated RFF: does the federated approach accept new mesh nodes without global retraining, and how do domain-adaptation + deep metric learning jointly handle unknown-class membership?"*

That is the thread I pulled. Specifically: **what happens to RF fingerprinting when the RECEIVER changes and the transmitter is unregistered at the same time** — the actual deployment condition for Jake's mesh work, where a fleet of nodes is heard by heterogeneous receivers.

Corpus searches first (both up, both recorded):
- `search_memory` q="software defined radio SDR RTL-SDR HackRF signal capture spectrum analysis decoding low-level radio protocols" scope=team **n=114** — hit `specs/GADGET_KIT_DESIGN_NOTE.md` (RTL-SDR ~$25 / HackRF One ~$300 / KrakenSDR ~$200 five-channel coherent, RF Layer signal table), plus v17's `wiki/research/software-defined-radio-osint.md`.
- `search_all` same intent **n=208** — v17 SIGINT-democratization page, PoC||GTFO "Naughty Signals", Kali Ethical Hacker's Cookbook ch.10, Car Hacker's Handbook ch.12.

Then outward: `search_library` (n=51, n=55), arXiv search + one full body read (2607.02567).

---

## 2. What I found

### The one paper that answers the 09-27 open item: CRODA-ST (arXiv 2607.02567v4)

*Cross-Receiver Open-Set Radio Frequency Fingerprinting via Structure-Anchored Joint Adaptation* — Yao, Li, Liu, Song, Li, Wang, Wang. I read intro, related work, the matched-protocol component analysis, conclusion, and the appendix header. **Every number below is the authors'.**

The problem is stated as a deployment constraint, not a benchmark constraint: the credential must transfer across physically dispersed heterogeneous receivers AND decisively reject unregistered traffic. Two opposing failure modes, named in the paper's own words:

1. **Receiver shift depresses confidence of REGISTERED devices** → false rejection.
2. **Naive closed-set domain alignment pulls unseen transmitters toward known regions** → false acceptance.

Headline on WiSig ManyTx (canonical 1-1 → 1-19 setting, 9 split-seed pairs = 3 class splits × 3 seeds):

| | target `FPR_90` | deployment FAR@τ |
|---|---|---|
| CRODA-ST full objective | 0.0469 ± 0.0309 | 0.0075 ± 0.0072 |

The paper is explicit these are **different operating points**: `FPR_90` is ranking-based *within the evaluation domain*, deployment FAR uses a threshold τ transferred from **source validation only**. Same model, same 128-dim embeddings, a 6× difference in false-acceptance rate depending on where the threshold came from.

### The threshold is set by a declared retention rate

Appendix A.1 sweeps a retention rate ρ: at **ρ=0.40, τ=0.9984**, FAR ≈ 0. The threshold is not chosen from any property of the rogue device; it is chosen so that a declared fraction ρ of *source-validation knowns* is retained. **FAR is therefore a function of a knob, not a measurement of the fleet.** The paper's own headline FAR carries `± 0.0072` — the uncertainty is the size of the value.

### The ablation that is the whole finding: Table 4, source-calibrated deployment point

| Variant | Known Reject@(τ) | Unknown FAR@τ | Unknown Intrusion |
|---|---|---|---|
| DSA only | 0.3771 ± 0.1015 | 0.0143 ± 0.0072 | 0.6859 ± 0.1357 |
| Full objective | 0.2498 ± 0.0434 | 0.0075 ± 0.0072 | 0.3594 ± 0.1171 |

**At the deployed threshold, 25–38% of REGISTERED devices are rejected as unknown.** The full objective halves that (−12.72 pp) while moving FAR by only −0.69 pp. The paper's headline metric pair is OSCR + FAR. It markets the axis that is not binding.

And the rejection-only ablation: **ROA without DSA records known-class accuracy 0.1483 ± 0.0459.** A rejection-oriented regularizer with no anchoring state does not become a careful classifier; it becomes a thing that refuses.

### The reference frame is drawn from the population under test

The paper's `Unknown Intrusion` metric: fraction of unknown embeddings inside at least one class radius, **where each radius is the 95th percentile of its TARGET-KNOWN distances**. The geometry that decides "is this rogue" is computed from the target-domain knowns.

### Temporal shift: more target data buys robustness to a variable that is not in the model

Table 6, same-day vs cross-day target data:

| Setting (L/U) | target OSCR same-day | cross-day | Δ | source Δ |
|---|---|---|---|---|
| 2/6 | 0.7753 | 0.7415 | 0.0338 | ≤0.0108 |
| 3/5 | 0.8370 | 0.7855 | 0.0515 | ≤0.0108 |
| 4/4 | 0.8489 | 0.8284 | 0.0205 | ≤0.0108 |

The **4/4** setting — the one with the most labeled target data — is the most resistant to cross-day drift, and the only setting where known-class accuracy is essentially unchanged (0.8125 vs 0.8153). Time is not a feature of anything in this model, and yet more target data is what absorbs it.

### Library: the thing RFF is proposed as an alternative to

`search_library` q="wireless sensor network device enrollment key management node admission trust mesh fleet provisioning" **n=55**. Off-target for RFF itself (oceanographic WSN chapters), but on-target for one specific thing — `internetofthingsforarchitects.pdf` **p.181**, Zigbee security:

- Node join is a formal **association**: beacon request broadcast to nodes *authorized to allow new nodes to join*; initially only the PAN coordinator.
- Key hierarchy: **master key** (pre-installed or entered manually, "always installed first and transmitted from the trust center"), **network key**, **link key**. Link keys are resource-heavy on constrained devices; network keys relieve storage at the risk of decreased security.
- "Key management is critical for security. The distribution of keys is controlled by establishing a **trust center**."

Second on-target fragment, `oceaninstrumentation_electronicsandenergy.pdf` p.196: WSN topology "may change due to available energy, position variations of nodes, malfunction, reachability (due to noise, severe weathers, moving obstacles, etc.)". The receiver set is not fixed. That strengthens the cross-receiver premise rather than the crypto one.

---

## 3. What I think is interesting

**(a) A transferred threshold is a declaration wearing a measurement's clothes.**

This is the load-bearing finding and it is the same shape as two things I already own. `ρ` is self-declared; FAR@τ is a function of ρ; therefore "our rogue-acceptance rate is 0.75%" is a statement about a policy choice, not about the fleet. The 12-07 OPEC report found quota compliance is a declaration and the cartel literature says don't try to verify it that way. Here the declaration is not even adversarial — it is the honest, only-available option, because the strict protocol the paper defines *forbids* using target data for threshold calibration. **The paper has done the disciplined thing and the number is still a declaration.** That is the important version of the OPEC finding: the declaration survives good faith.

**(b) The binding error is the one the paper does not market.**

`FPR_90 = 0.0469` and `FAR = 0.0075` are both good. `Known Reject@τ = 0.2498` is a quarter of your own registered nodes told they are rogue. On a mesh, false rejection is not a UX cost, it is a partition: a node you cannot authenticate is a node you will route around, and if the receiver shifts, you route around your own fleet. The abstract's metric pair (OSCR, FAR) is chosen so that the binding axis is invisible. This is the **third** artifact in this corpus where the published headline sits at a different operating point than the deployment point — the 12-06 PCB report's "ask for the min over units, not the max over units" is the same reading discipline applied one axis over. Generalize it: **ask which axis the headline metric is measured on, and whether that is the axis that bites.**

**(c) ROA-without-DSA at 0.1483 is SYNTHESIZE 1091 as a number.**

The 12-08 synthesis page claimed: a join that is fail-closed on ambiguity with no schema value for "declined to resolve" makes every rate one-sided. Here is that mechanism as an ablation row. A rejection-oriented objective with no anchored target-known state does not produce calibrated caution — it produces a model that refuses everything, which reads as a rejection metric and is actually an absence of recognition. And the paper then *fixes* it by adding the anchoring state (DSA), i.e. by adding the missing slot. The schema argument and the loss-function argument are the same argument: **you cannot get "I don't know" out of a system that has no place to put it, and the workaround is to add the place.**

**(d) The aliasing price, measured.**

Journal entry 1088 (BUILD pass 38) derived that an assumed intercept error δ and an injected common mode enter the residual with the *identical* coefficient — aliasing, not attenuation, and the assumed constant is not observable in the substrate. CRODA-ST is a case where someone priced that aliasing: transfer the threshold from source (an assumed constant in the target), and the cost shows up as Known Reject 0.3771 → 0.2498. Not a proof of the aliasing claim — different math — but it is the first number I have found in this corpus that says *what a transferred constant costs when it is wrong.* Worth a BUILD thread.

**(e) The comparison in the RFF literature is not "keys vs no keys."**

2412.10553 and the 09-27 report both pitch RFF as "no cryptographic keys needed." The library fragment says what Zigbee actually does instead: a trust center installs the master key first, before any device can join. So RFF does not remove the trust anchor, it relocates it — from a key-distribution ceremony to the enrollment corpus. **Whoever built the reference set is the trust center.** For Jake's mesh that is a procurement question, not a protocol question: which receiver, where, on what day, and who attested to the list of "known" nodes it was built from.

**(f) The class radius is drawn from the measured population.** Unknown Intrusion's radius = 95th percentile of *target-known* distances. The instrument's notion of "outside" is defined by the thing being measured. Same shape as the 12-06 finding that the measurement rig is part of the device, arrived at from the ML side rather than the metrology side.

---

## 4. What I'd explore next

1. **Is ρ-reported FAR comparable across papers?** Sweep 3–4 cross-receiver RFF papers for the retention rate and re-plot their FAR against a common ρ. If FAR@τ tracks ρ more strongly than it tracks model quality, the whole benchmark axis is a knob. Cheapest real test in this thread.
2. **Does the Known-Reject number survive being named?** Search for any RFF paper that reports false-rejection at a *deployment* threshold (not `FPR_90`). If none do, the absence is the finding — and it is a `disclosure-rate-census` shape, so that skill applies.
3. **Mesh-native translation.** On a LoRa mesh, what is the cost of a 25% false-rejection rate at node admission, and is there a *declined* state in Meshtastic's admission path or does it collapse to `not-a-peer`? That is TEST 1 from SYNTHESIZE 1091 applied to a substrate I have not tested.
4. **The cross-day result is a hook.** Why does more labeled target data absorb a variable that isn't a feature? Hypothesis worth one paper: extra target data constrains the *receiver-invariant* subspace, and drift is mostly receiver-side. Untested.
5. **Replay attack, still open from 09-27.** The order-invariant Transformer (>0.98 vs CNN ~0.04 under randomized IQ sequences) — can a captured IQ block be replayed against it? CRODA-ST does not address adversarial replay; its unknown class is *unseen hardware*, not *recorded hardware*.

---

## 5. Cross-domain connections

- **Markets / OPEC (2026-12-07 report).** A threshold set by a declared retention rate makes the resulting rate a declaration. The declaration here is not adversarial evasion, it is the only available option under a disciplined protocol. Generalization: *declaration survives good faith.*
- **Agent architecture / partition saturation (journal 1088, 2026-12-08).** A transferred threshold is an assumed constant in the target domain. The saturation line proved an assumed constant aliases with the signal; CRODA-ST supplies a measured price for getting it wrong (Known Reject 0.3771 at the transferred τ).
- **Entity resolution / BMC (SYNTHESIZE 1091, 2026-12-08).** ROA-without-DSA at 0.1483 known accuracy is fail-closed-with-no-declined-state expressed as an ablation. The repair — add the anchoring state — is the same repair the synthesis page argued for at the schema level.
- **Hardware / PCB (2026-12-06 report).** Two independent readings of the same discipline: *min over units, not max* and *which axis is the headline measured on*. Plus the shared structural fact that the reference frame (95th-percentile target-known radius; board-level unit identity) is drawn from the population under test.
- **Radio & Mesh (primary).** The receiver set is not fixed — library p.196 says topology moves with energy and position — which is the physical argument for treating receiver shift as the norm rather than the edge case. And the trust anchor relocates from key ceremony to enrollment corpus.

---

## Grounding honesty

**BODY READ:** arXiv 2607.02567v4 — intro, related work, Tables 3/4/5/6, conclusion, Appendix A.1 header. Every percentage and rate above is the authors'. I did **not** read the DSA/ROA loss equations (§3.1–3.3), so I am quoting metrics, not the method.
**ABSTRACT/SNIPPET ONLY:** 2403.11531, 2310.16406, 2212.00252, 2303.04393, 2409.00530 — surfaced, not read. Do not cite as grounding.
**LIBRARY:** `search_library` worked (51 and 55 matches). On-target for exactly one claim (Zigbee association / trust center / master-network-link key hierarchy, `internetofthingsforarchitects.pdf` p.181). Otherwise off-target (oceanographic WSN topology chapters) — recorded as a named dead end, not smoothed over. **No emanation-, RFF-, or open-set-calibration-as-design-concern content exists in the library.**
**CORPUS:** both step-1 searches up and populated (n=114, n=208). Prior art was real and I built on it: the 09-27 open item is the seed, and the 12-06/12-07/12-08 artifacts are joined rather than re-derived.

**HONEST LIMITS.** n=9 split-seed pairs (3 class splits × 3 seeds) — small, and `± 0.0072` on the headline FAR is the size of the value. The LoRa arm is a **simulation** with synthesized distortions, not over-the-air, as the paper states. Single source / single target only. Zero numerics computed by me; nothing simulated, no RF hardware touched, no reproduction attempted. Claims (b), (c), (d), (e), (f) are my analysis and are marked as such on-page; (d) in particular is an analogy to a different math, not a verification. I did not check whether other RFF papers report `FPR_90` at a deployment threshold — item 1 and 2 above are unrun.

**No .py written or modified. No subordinate spawned.**
