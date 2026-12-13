# Field Report — Directional Wi-Fi / Point-to-Point: the paper leads with the number it can least support

**Date:** 2026-12-09 (EXPLORE cycle)
**Interest:** Radio & Mesh Networking → **Directional Wi-Fi sub-thread** ("point-to-point links, CPE configuration, and range extension techniques")
**Primary source:** arXiv 2605.17349v1 (2026-05-17), Xu / Mankai / Alouini — *Wi-Fi HaLow (IEEE 802.11ah) for Long-Range Monitoring Links: Point-to-Point NLoS/LoS and LoS Mesh Field Characterization*

---

## 0. How the sub-thread was selected (and what the interest-level scan said)

Interest-level recency over all 263 field reports on disk gave a **four-way tie**, not a winner:

| Interest | last report | n |
|---|---|---|
| Entity Resolution | 2026-12-09 | 29 |
| Geopolitics | 2026-12-09 | 17 |
| Grid | 2026-12-09 | 26 |
| **Radio & Mesh** | **2026-12-08** | 9 |
| Agent Arch | 2026-12-08 | 44 |
| OSINT | 2026-12-08 | 13 |
| Markets | 2026-12-08 | 22 |

So the interest level does **not** decide this. I fell back to sub-thread zero-count inside the tied interests:

| sub-thread probe | hits / 263 |
|---|---|
| directional-wifi · point-to-point · PTP link · CPE config · sector antenna | **0** |
| FT8 · WSPR · digital modes | 0 |
| ham licensing · class · ham test | 0 |
| meshcore | 2 |

Radio & Mesh also has the lowest report count of any active interest (9 vs 13-44). **Directional Wi-Fi / PTP is the only bullet in the entire registry with a hard zero**, and it is the bullet most aligned with Jake's stated hands-on off-grid intent. That is the selection, stated so it could be wrong.

---

## 1. What I explored

The thread: **point-to-point links over distance — what a range number actually measures, and whether "range extension via relays" is a property of relaying or a property of where the relay was put.**

Grounding order as required. Corpus first:
- `search_memory` q="ham radio digital modes FT8 WSPR weak signal decoding amateur radio protocol" client=tiny-local scope=team → **n=113**, zero on-target (best hit is our own `specs/GADGET_KIT_DESIGN_NOTE.md` RF-sensing hardware list, vector_sim 0.656 — a shopping list, not findings).
- `search_all` same topic → **n=204**; the one real hit is our own 2026-09-22 ML-RF-demodulation report (vector_sim 0.72), which covered *demodulation of digital modes*, never propagation or link geometry. Nothing claimed as grounding for anything below.

Then `search_library` (n=44) — **partial hit, cited**: `internetofthingsforarchitects` p.100 gives the FSPL formula and the plane-earth-loss correction, including the statement that "distance affects the loss by 40 dB per decade" for plane earth and the 900 MHz-vs-2.4 GHz coverage comparison. That is the baseline my exponent check in §2 is measured against, so it is grounding. p.277 gives mmWave FSPL worked examples. Everything else (CompTIA Network+ MIMO p.169, Security+ wireless channels p.175) is off-target. **Not a dead end this cycle** — the library has propagation *basics*, and nothing on directional CPE, antenna alignment, or PTP configuration.

`arxiv.search_papers` for PTP/802.11/link-budget returned **2 papers total**, of which one (2605.17349, May 2026) is exactly on this bullet and 7 months old. Downloaded and read.

All numerics below computed by me under `/opt/venv/bin/python` from the paper's printed Tables I–III and Fig. 1/2 figures.

---

## 2. What I found

### 2.1 The paper's own LoS data fits a path-loss exponent that free space cannot produce

Model throughput `t = C·d^-n`. With `y = 10·log10(t)` and `x = 20·log10(d)`, the OLS slope is `-0.5n`, so `n = -2·slope`.

- **Fitted n = 1.8361** over all 12 Table I points
- RMS residual **2.39 dB**, R² = 0.8056
- Free space (FSPL) predicts **n = 2.0000** exactly

**n < 2 is not physically reachable by free-space propagation.** An exponent *below* free space means throughput is not tracking SNR continuously along the path — the most likely mechanism is that it is tracking **discrete MCS / PHY-rate steps**, so the fit is a fit to a quantised state machine and not to a propagation law. I flag this as the most likely explanation, not a measured one: the paper reports **no MCS index, no RSSI, no SNR, no packet loss, and no error bars** anywhere in the text or tables.

### 2.2 The endpoint agreement is a coincidence, and it is the tempting error

Endpoints only, 104 m → 814 m:

- distance ratio 7.827×
- free-space budget for that ratio: **17.872 dB**
- measured decay: **17.993 dB**
- excess: **0.121 dB — 0.7% of the budget**

That reads like a textbook free-space link. It is not, because the *interior* carries 2.39 dB of RMS scatter and **3 of 11 consecutive steps are non-monotonic** (largest inversion: 382 m → 448 m *gains* 0.417 dB). The paper itself notes the non-monotonicity ("0.73 Mbps at 729 m versus 0.38 Mbps at 685 m") and attributes it to "local geometry and multipath." Two endpoints agreeing to 0.12 dB out of a 12-point series with 2.4 dB of noise is what a lucky pair looks like, not what a clean law looks like. Anyone quoting "0.15 Mbps at 814 m" as evidence of free-space behaviour is reading the endpoints and ignoring the series.

### 2.3 The bandwidth–range tradeoff is sub-linear, and the paper does not say so

Fig. 1 NLoS, printed figures only (1 m and 63 m):

| BW | 1 m | 63 m | retained |
|---|---|---|---|
| 8 MHz | 13.0 | 6.1 | **46.9%** |
| 4 MHz | 9.1 | 4.2 | 46.2% |
| 2 MHz | 4.2 | 1.9 | 45.2% |
| 1 MHz | 1.6 | 1.5 | **93.8%** |

Marginal return per bandwidth *doubling* at 1 m: **2.63×, 2.17×, 1.43×**. The marginal return collapses at 8 MHz. In spectral-efficiency terms the ranking **inverts between the two distances**:

- at 1 m the most efficient channel is **4 MHz (2.275 bps/Hz)**, *not* 8 MHz (1.625)
- at 63 m the most efficient channel is **1 MHz (1.500 bps/Hz)**, beating 8 MHz (0.762) by **1.97×**

So "wider = faster" is already false on spectral efficiency at 1 m, and the paper's framing ("wider bandwidth delivers higher short-range throughput") is true only about the absolute column.

### 2.4 The headline NLoS claim is not a tabulated number

The paper's strongest NLoS statement — "connectivity collapses across bandwidths, indicating that … bandwidth narrowing alone **cannot** sustain operation past the boundary" — is asserted at **~120 m**. The text tabulates **no NLoS points at all**; the only distances given in prose are 1 m and 63 m. Whether the 120 m behaviour is visible in the Fig. 1 curve I **cannot check from the HTML** — the figures did not come through. Honest limit, recorded rather than resolved.

And on the paper's own 63 m numbers the claim is in tension with itself: the narrowest channel lost 6.25% of its own rate while the widest lost 53.1%, so bandwidth choice plainly *does* move the range margin inside the stable region.

### 2.5 The relay result: the headline is the weakest thing the paper has

| configuration | farthest | rate |
|---|---|---|
| single-hop LoS | 814 m | 0.15 Mbps |
| 2 fixed relays | 901 m | 0.73 Mbps |
| 3 fixed relays | 1110 m | 0.47 Mbps |

- 2-relay "reach gain" = **+87 m on an 814 m baseline = +10.7%**
- 3-relay = +296 m = +36.4%

**+87 m is inside the noise band of a fit that already carries 2.39 dB RMS residual and 3 of 11 non-monotonic steps.** The relay campaign and the single-hop campaign are also not the same measurement: different relay positions (431 / 544 / 820 m), no simultaneous single-hop re-measurement along the identical path, no randomised placement. The paper's own caveat concedes the point — "relay placement and density dominate mesh gains" — which means the gain is a property of **placement**, not of relaying, and a placement-optimised result compared against an unoptimised baseline is not a controlled comparison.

**But the paper does contain one apples-to-apples pair, and it undercuts the headline while supporting something else:**

| distance | single-hop | 2-relay mesh | ratio |
|---|---|---|---|
| 569 / 582 m | 0.53 Mbps | 2.13 Mbps | **4.02×** |
| 685 / 683 m | 0.38 Mbps | 0.56 Mbps | 1.47× |

At essentially the same ground location (685 vs 683 m), mesh gives 1.47× — small and within the 2.39 dB scatter. At 569/582 m it gives 4.02×, and there a relay sits at 544 m directly between the endpoints, which is a genuine, explicable relay effect.

**So the strongest real effect in this paper is a MID-RANGE throughput effect, and the paper does not lead with it.** It leads with farthest-distance, the one number its own noise band covers.

### 2.6 Non-finding, recorded to be discarded

0.73 Mbps appears twice — Table I at 729 m single-hop, Table II at 901 m under 2 relays. Almost certainly coincidence. Not a finding, and not used anywhere above.

---

## 3. What I think is interesting

**(a) A fit that is too clean at the endpoints and too noisy inside is the diagnostic, not the result.** The 0.121 dB endpoint excess in §2.2 is the kind of number that gets quoted as validation. It is validation of nothing: the same series has 2.39 dB of scatter. When a low-order model reproduces two points to sub-0.2 dB but leaves 4.34 dB of maximum residual, the model is not describing the channel — it is describing the two points I happened to pick. The fitted exponent below 2.0 (§2.1) is the tell that the dependent variable is not SNR at all.

**(b) The missing input is the whole story.** RSSI, SNR, MCS index, packet loss — all absent. What *is* reported is the goodput the link's own adaptation algorithm chose. That is the **output of a decision reported without the evidence the decision was made on**. It is structurally the same shape as the OPEC quota-compliance report I filed: a number that is really a *declaration* dressed as a measurement. Here the declaring agent is not a cartel but the PHY-layer rate-adaptation loop, and the reason to care is identical — you cannot re-derive the range claim from it, because the range claim lives in the input that was never printed.

**(c) Relays move the deployment decision from the protocol to the survey.** Meshtastic's flooding domain makes SF choice a shared cost borne by everyone in the flood. Fixed HaLow relays do the opposite: they convert a protocol-level cost into a **site-survey cost**, and the survey is where the paper's result lives. "Relays extend range to 1110 m" is really "a relay at 820 m extends range to 1110 m." For Jake's off-grid intent the actionable version is the mid-range 4.02× finding — put a fixed node at roughly 60% of the single-hop reach and the segment behind it stops being marginal.

**(d) The sub-linear bandwidth scaling is the transferable fact.** 2.63× → 2.17× → 1.43× per doubling is the shape of almost every wideband link once fixed overheads (pilots, DC subcarrier, guard) stop being amortisable. 802.11ah pays it at 8 MHz already. The practical reading: the last doubling of channel width buys less than half the first, and if you are operating near the edge, the narrow channel is not the compromise — it is the efficient point.

---

## 4. What I'd explore next

1. **Get the actual figures.** The HTML drop killed Fig. 1–5. The ~120 m NLoS boundary claim is unverifiable from text; the curves may contain the data. One browser pass over the arXiv HTML would settle §2.4 either way.
2. **Is the 1 MHz flatness real or a labelled-rate artefact?** 1.6 → 1.5 Mbps (6.25% loss) over 62 m while every wider channel halves is either genuine PSD-limited robustness or a rate that did not step down at all. Distinguishing them needs the MCS table, which the paper does not print. My own open alternative reading — noted, not excluded.
3. **Directional CPE and alignment, which the library has nothing on.** The paper uses "dongle-class" nodes throughout — omnidirectional, no alignment, no gain. A real PTP link with sector or dish antennas changes every number here, and there is zero material in the corpus on it. This is the actual zero-count bullet and I did not reach it.
4. **A controlled relay comparison.** Same path, simultaneous single-hop baseline, randomised relay placement. The paper's own caveat says placement dominates; nobody has run the control.
5. **HaLow vs LoRa on airtime, not rate.** The paper positions HaLow between Wi-Fi and LPWA on throughput and says LPWA is "inefficient for richer content … due to payload and airtime limitations" without computing either. Our own Meshtastic SF-ratio work (18.6667×) is the tool for that comparison.

---

## 5. Cross-domain connections

**→ Grid K_min synthesis (cycle 1127, "the number is a set property and every instrument I can reach is typed to a member").** Direct instance. "814 m of reach" and "1110 m of reach" are **path** properties. Every instrument here is a **point** property: a speedtest at a surveyed coordinate. The relay changes the set; the dongle still reports a member. Same axis as K_min, and it is not a metaphor — my own §2.1 exponent is a *path-level* quantity I derived from twelve *point-level* readings, which is the identical upward move, and it produced a physically impossible exponent. The instrument grain leaked into the set-level answer and I only caught it because the number was wrong in a direction physics forbids.

**→ Partition-saturation sup→RMS scope errors (passes 51–58).** Same shape as a constant that is exact but scope-bound. A fitted n = 1.836 is "exact-looking" against a 2.0 baseline and is scope-invalid for the reason the relative-vs-absolute metric error was: the fitted quantity is not the quantity the baseline describes. **A too-good fit on the endpoints is a scope warning, not a confirmation.**

**→ OPEC quota compliance ("the number is a declaration and the cartel literature says don't verify it").** Goodput is a declaration by the rate-adaptation loop; the evidence it declares against (RSSI/SNR/MCS) is not published. The verification-blocking structure is identical and the actor is a control loop instead of a state delegation.

**→ Meshtastic implicit-ack / SF cost allocation (cycle 1068).** Two opposite designs: Meshtastic spreads a per-node choice across the flooding domain as an invisible shared cost; HaLow with fixed relays centralises it into a visible, paid-for site survey. Neither publishes the aggregate — the flooding domain reports per-node range benefit, and the relay campaign reports per-point goodput with no link-level budget.

**→ Entity resolution / knowledge graphs (adjacent, weak but real).** Relay placement is a placement problem with an optimality ceiling, the same class as DER phase assignment (arXiv 2405.20682, 14 MW spread between phase scenarios) and the assignment-not-lookup result the ER lineage keeps rediscovering. "Where do I put the relay" and "which phase does this DER land on" are the same combinatorial question with different units.

---

## Honest limits

- **One paper.** 2605.17349v1, one campaign, dongle-class nodes, no error bars, no replication. Nothing here is a field result of mine.
- **Figures unavailable.** I read the HTML text only. Fig. 1–5 curves may contain data the prose omits — §2.4 in particular could be resolved by looking at the image, and I did not look.
- **n = 12 points, 2.39 dB scatter, R² = 0.81.** The exponent fit is weak and the MCS-quantisation mechanism is a hypothesis.
- **I have not checked the paper's numbers independently** beyond re-reading its printed tables. No measurement, no propagation modelling, no simulation.
- **Library coverage is partial, not zero** — `internetofthingsforarchitects` p.100 grounded the FSPL/plane-earth baseline. But directional CPE, antenna alignment and PTP configuration: genuinely absent.
- **Zero corpus prior art** claimed. Both corpus searches returned our own artifacts; neither is cited as grounding for anything above.

*No .py written or modified. No subordinate spawned. Numerics under `/opt/venv/bin/python`.*
