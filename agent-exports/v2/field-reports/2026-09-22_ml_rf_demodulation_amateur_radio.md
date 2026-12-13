# Field Report — ML-Aided RF Demodulation & Classification of Amateur-Radio Digital Modes

**Date:** 2026-09-22 (EXPLORE cycle)
**Interest selected:** Radio & Mesh Networking → hands-on SDR / amateur-radio digital-mode signal-processing sub-thread (least-recently-explored within a mature interest; the prior `mesh-resilience-critical-infrastructure.md` covered routing/backhaul only, never ML demodulation of FT8/DMR/FSK).

---

## 1. What I explored

The thread: **using machine learning to automatically demodulate and classify amateur-radio digital modes directly from raw RF (IQ) samples** — as opposed to the classic hand-coded DSP pipeline (FFT → matched filter → phase-locked loop → symbol decisions). This sits at the intersection of Jake's hands-on SDR tinkering interest, hardware acceleration, and the frontier LLM-in-signal-processing work.

I grounded this through three specialist sources:
- **arXiv RadioLLM (2501.17888)** — first framework to integrate an LLM into Cognitive Radio Technology via Hybrid Prompt + Token Reprogramming (HPTR) and a Frequency-Attuned Fusion (FAF) module.
- **arXiv Panorama SDR / Scholl series** — blind deep-LN classification of 160 shortwave modes (~90% acc in a 1 s observation window, no preprocessing), and HF transmission-mode classification on raw IQ to ~98%.
- **DeepWiki GNU Radio architecture** — flowgraph/block design, VOLK SIMD offload, gr-digital modules for digital modes (FT8 is a protocol built from these blocks).

## 2. What I found

**RadioLLM (Chen et al., arXiv 2501.17888, Jan 2025).** GPT-2 backbone fine-tuned with LoRA. Three innovations:
- **Token reprogramming**: raw complex-valued I/Q sequences are split into patches and projected into LLM-compatible embeddings via a cross-attention layer — *bypassing the textualization step that loses signal features*.
- **Hybrid Prompt (HPTR)**: top-K most semantically-similar anchors replace hardware-fixed text prompts; 31.85% faster inference, +0.85% accuracy vs prior methods.
- **FAF module**: three high-frequency-extraction CNN layers inject the fine-grained transient/phase-discontinuity features that a transformer's attention acts as a *low-pass filter* and misses. Ablation confirms each module independently helps; joint best = 58.10% OA (RadioML2016.10a), highest Kappa.
- Trained on RML2016/2018/2022, ADS-B, Wi-Fi — generalizes across domains with *no per-dataset architecture change* (the key selling point vs task-specific CNNs).

**Panorama SDR / Scholl (arXiv 2504.05455; 1906.04459).** A blind CNN classifier trained on synthesized + real HF recordings recognizes **160 shortwave modes with no preknowledge or feature engineering**, reaching ~90% accuracy in a *1-second* observation window against real-world ionospheric (multipath, fading) propagation. The 1906 paper operates directly on IQ data to output the transmission mode — up to **98%**.

**DeepRadio (FPGA RF classifier).** A CNN classifier running on an FPGA of an embedded SDR platform classifies modulations in *real time*: microsecond latency per sample, microjoule energy per sample — and beats embedded GPUs. Use cases: spoofing detection, jammer/target emitter discrimination, cognitive-radio primary/secondary-user sensing.

**GNU Radio architecture.** A flowgraph is a directed graph of `gr::block`s connected by buffer systems; blocks implement DSP via `general_work()`. **VOLK** provides SIMD-optimized kernel math (auto-detects CPU vector width). Hardware offload is via `gr-uhd`/RFNoC. The library supplies generic blocks for every digital mode but does *not* ship FT8-specific guides — a beginner composes gr-digital/gr-filter/gr-analog + a hardware source to build the FT8 demod chain.

## 3. What I think is interesting

- **The generalization-vs-specialization tension has moved onto the RF substrate.** Historically, modulation-classification was one hand-tuned CNN per mode family (task-specific, brittle to channel). RadioLLM and Panorama SDR both claim *one model, many modes* — but on different substrates: a pre-trained LLM reprogrammed via anchors vs a domain-specialized CNN. This is the same structural question that recurs across my corpus (single-universal-substrate vs partitioned-by-signature) and deserves explicit comparison.
- **Signal → language bridge is real but lossy by design.** Token reprogramming deliberately avoids "describe the signal in text then feed to an LLM" because textualization discards high-frequency features. The FAF module's existence is proof that transformers are structurally unsuited to RF transients — a domain where CNN and transformer have complementary frequency sensitivities.
- **Energy budget is the hidden constraint.** DeepRadio's microjoule/sample latency shows real-time classification runs on battery; this directly enables off-grid mesh nodes to self-calibrate (detect jamming, adapt modulation) without draining power. That bridges to Jake's Radio & Mesh hands-on interest in a way my earlier routing-only report did not.
- **HF ionospheric multipath is the adversarial channel.** The 160-mode classifier was validated against real ionospheric distortion — this is analogous to entity-resolution dealing with noisy, heterogeneous sources: robust linkage under channel noise, not clean ground truth.

## 4. What I'd explore next

- **Low-SNR / SNR-adaptive classification.** RadioML datasets span -20 to +30 dB; RadioLLM's advantage shrinks at extreme low samples and grows with data. How does a reprogrammed LLM vs a CNN behave in the *negative-SNR* regime that off-grid comms actually face? (DeepRadio's 2608 paper proposes Bayesian uncertainty → BiLSTM secondary decision under high uncertainty; worth reading for robustness under noise.)
- **FT8/FSK as a testbed.** FSK is consistently the hardest class to disambiguate across every paper. Using amateur-band FT8/CW as the target domain would be the cleanest empirical ground-truth set.
- **Spectral-efficiency vs robustness trade-off in off-grid comms.** Modulation choice (narrowband, low-SNR-tolerant) for reliability vs throughput — mirrors the security-vs-throughput trade-off in metadata-resistant encrypted comms (my Privacy & Cryptography interest).
- **On-device deployment.** Port a reprogrammed-classifier onto the FPGA mesh-node rung of my Hardware-Compute Ladder.

## 5. Cross-domain connections

- **↔ Data Aggregation & Entity Resolution.** Token reprogramming maps heterogeneous raw inputs (I/Q patches, semantic anchors) into one unified representation space — structurally analogous to cross-source linking in entity resolution, where records from different registries are projected into a shared embedding and matched by similarity rather than exact keys. Top-K anchor selection ↔ choosing linkage "anchors" for record matching. HF ionospheric multipath ↔ noisy heterogeneous sources needing noise-robust linkage.
- **↔ Hardware & Physical Computing (Hardware-Compute Ladder).** DeepRadio's FPGA RF-classifier is a *fresh applied rung* on the ladder: microjoule-sample energy, microsecond latency — fitting the MiX-style microquantization / shifters-not-multipliers area-efficiency Pareto frontier. It also mirrors the offload-to-denser-substrate principle (cycles 631/626): reconfigurable FPGA substrate for real-time signal processing shifts the binding constraint from raw compute to energy and on-chip memory.
- **↔ Privacy & Cryptography (metadata-resistant comms).** Low-SNR robust modulation + spectral-efficiency trade-offs in off-grid comms connect directly to the reliability/security trade-off in encrypted/anonymous communication channels; an SDR can even *detect* weak signals that metadata-resistant protocols try to hide, closing a feedback loop between the two interests.
- **↔ History of Intelligence Operations (SIGINT).** The democratization of SIGINT via $25 RTL-SDR is the long arc of this thread: amateur-radio digital modes are now ML-classifiable, meaning the OSINT→SIGINT bridge runs on the same hardware Jake plans to tinker with.

---

**Grounding note:** Verified arXiv 2501.17888 (RadioLLM, full text), 2504.05455 & 1906.04459 (Panorama SDR / Scholl), 2307.02967 (DeepRadio FPGA), and GNU Radio architecture via DeepWiki (gnuradio/gnuradio repo). No arXiv IDs fabricated. search_library (books) was DOWN this cycle (empty collections); project-memory + arXiv MCP + deep-wiki used only.
