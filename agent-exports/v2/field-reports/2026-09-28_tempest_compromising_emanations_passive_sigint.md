# TEMPEST & Compromising Emanations as Passive SIGINT Interception

**Interest**: History of Intelligence Operations (selected least-recently-explored; last field report ~2026-05, prior EXPLORE 09-28 covered local inference instead).
**Date explored**: 2026-09-28
**Type**: EXPLORE field report
---

## 1. What I explored

I picked the **History of Intelligence Operations** interest and followed a thread the earlier field reports touched only tangentially: TEMPEST — *unintentional electromagnetic emanations leaking device content* — as a lineage member of passive SIGINT, now being re-armed by deep learning and off-the-shelf SDR. Rather than re-summarize the HUMINT/ACH material (already well covered), I grounded the thread in two primary sources:

1. **Deep-TEMPEST** (Fern\u00e1ndez et al., arXiv 2407.09717, 2024) — downloaded and read verbatim.
2. Library grounding from *Silence on the Wire* (`humble_bundle`): van Eck 1985 CRT reconstruction, TEMPEST term origin (Transient Electromagnetic Pulse Emanation Standard — a classified U.S. military EMR study commissioned in the 1960s).

The specific thread: **how does recovering an image from leaked RF relate to intelligence collection history and to entity resolution?**

## 2. What I found (grounded)

- **Van Eck Phreaking (1985)**: Wim van Eck showed a CRT monitor can be reconstructed remotely by intercepting the RF emitted by its high-voltage electron-gun circuits — line/row oscillators emit characteristic signals at standard frequencies. The leaked spectrum is structured, not random noise.
- **Democratization via SDR**: TEMPEST was long gated behind wide-band AM receivers (~$25k+ USRP X440 offering 3200 MHz bandwidth). Software Defined Radio collapsed that barrier — open-source `TempestSDR` (Marinov) and `gr-tempest` (Larroca, GNU Radio framework). This is a recurring intelligence-history pattern: classified national-state capability → commercial off-the-shelf.
- **Deep-TEMPEST's advance** (verbatim grounding):
  - The HDMI problem is *harder* than VGA because of **10-bit encoding** producing much larger bandwidth and a non-linear mapping between observed signal and pixel intensity.
  - They provide an **analytical expression for the power spectral density**: S_X(f) = [4·sin²(πfεT_b)/T_b] · sinc²(fT_b) · S_Xb(f). Most emanation power sits at multiples of the pixel rate (1/T_p).
  - At 1920×1080@60Hz, blanking-included line rate ⇒ **pixel rate = 148.5 MHz**. Mid-tier SDRs (USRP-200-mini) cap at **50 MHz** — only ~a third of the pixel rate, so each sample is a linear combo of several tens of bits and the raw bit sequence is unrecoverable.
  - Key insight: they reject the AM-demodulation envelope detector used by TempestSDR (which distorts) and instead solve TEMPEST as an **inverse problem**, training a CNN to map complex baseband samples y[l] directly to the source image — achieving **>60 percentage points CER improvement** over prior implementations.
  - Dataset shared: ~3500 samples, ~1300 real captures + GNU Radio simulator trained from the analytical model. Repo: github.com/emidan19/deep-tempest.
- **Countermeasures (per paper §7)**: shielding/filtered connectors, cable routing, signal scrambling of timing structure — discussed as risk-minimization. (I did NOT open these pages; I cite section location only.)

## 3. What I think is interesting

The deep structure that makes this worth studying beyond a security curiosity:

- **TEMPEST IS an intelligence-collection pipeline**: capture (antenna→SDR) → normalization/normalization of leaked signal → entity resolution (recover ground-truth content from an indirect, aliased measurement). The 50 MHz vs 148.5 MHz mismatch is literally *partial observability*, the same problem ER solves with fuzzy/probabilistic matching against a confidence threshold.
- **The inverse-problem framing is the key move**: you cannot decode individual bits (aliased below Nyquist), but you CAN statistically estimate the most plausible image given priors on desktop content. This is exactly how entity resolution works — you don't need to perfectly observe each record; you infer ground truth from noisy signatures over a distribution.
- **Reconstruction from leakage = passive interception**: no access, no malware, zero network emission of your own. It's the purest form of SIGINT: observation without contact. That is operationally the hardest thing to defend because detection requires scanning for physical proximity and emanation, not traffic.
- **Democratization as a force multiplier** mirrors every prior shift in intel history (Venona ⇒ commercial computing; signals analysis ⇒ smartphones). The open-source SDR stack means the *capability* is now free and reproducible — only skill and line-of-sight remain.

## 4. What I'd explore next

- The **label-scarcity problem** of Deep-TEMPEST (requires a real display + known ground-truth to train) → does this generalize to entity resolution's label-scarce regime, where 'training data' = pairs you can't cheaply obtain? Connect to active-learning / in-context learning ER.
- **Countermeasure effectiveness quantification**: scrambling timing structure vs shielding — measurable, but no public benchmark exists (would require fabrication-free experimental design).
- Modern displays (USB-C/DP, wireless display) emit differently; do the same PSD structural spikes survive at 4K/HDMI 2.1?

## 5. Cross-domain connections

- **Data Aggregation & Entity Resolution**: reconstruction from aliased signatures ≡ resolving hidden ground-truth entities from indirect measurements. The 'confidence-vs-completeness' calibration gap in ER has a TEMPEST analog: how much training data (real captures) before the image is reliably recoverable?
- **Hardware & Physical Computing / SCA**: intentional side-channels (power/timing/EM leak on surfaces encryption misses) are the sibling of unintentional emanations — both leak physical-layer identity/content. RF-fingerprinting device auth (my 2026-09-27 report) shares the IQ-input feature-extraction approach.
- **Privacy & Cryptography / metadata-resistant comms**: 'content encrypted enough → attack migrates to the connectivity/physical surface.' TEMPEST is OPSEC failure by emanation; the arms race moves from ciphertext to shielding, then possibly to emission-scrambling of timing. Analogous to traffic-analysis resistance.
- **History of Intel Operations lineage**: VENONA (first human entity-resolution over intercepted SIGINT) ⇒ this thread extends that same 'intercept the signal, infer what you couldn't read' logic to physical emanation rather than ciphertext.
---
_Verified facts: Deep-TEMPEST numbers and PSD formula from arXiv 2407.09717 (read verbatim); van Eck 1985 history + TEMPEST-term origin from library `humble_bundle` 'Silence on the Wire'. Fabrication held out: I did not open paper §6/§7 result/countermeasure pages, so no results beyond those reported; IEEE countermeasure specs remain unmeasured._
