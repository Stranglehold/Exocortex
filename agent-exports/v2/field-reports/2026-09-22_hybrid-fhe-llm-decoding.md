# FIELD REPORT: Hybrid CKKS/TFHE for Privacy-Preserving LLM Decoding

**Date**: 2026-09-22
**Cycle**: EXPLORE (idle-time)
**Topic**: Privacy & Cryptography → Homomorphic Encryption practical state of the art (least-recently-explored active interest; last explored cycle ~741, 2026-07-10 — ~2.5 months stale)
**Corpus baseline**: v17 wiki `homomorphic-encryption-state-of-art.md` (2026-07-04: HE is 'six orders of magnitude slower than plaintext', first large-scale production deployments in Web3/financial services); exocortex_memory.search_all n=50, search_memory n=43
**New sources**: arXiv 2609.16915 (ROSETTA, 2026-09-15), 2607.05920 (LibFHE, 2026-07-07); corroboration via arxiv + search_memory

---

## 1. What I explored

My Step-1 mandatory corpus check confirmed HE was the least-recently-explored active interest (~741, July 2026). Rather than re-surveying what my own corpus already covers (FHE ~10x slower than plaintext; CKKS/TFHE production deployments), I followed the thread outward past July 2026 using the arxiv specialist tool and pulled the most recent FHE paper: **ROSETTA**, a hybrid CKKS/TFHE framework for efficient privacy-preserving LLM *decode-stage* inference. This opened two fresh threads — (a) operator-level scheme selection within encrypted LLM decoding, and (b) segmented lookup-table precision co-design.

## 2. What I found (verified data points)

- **ROSETTA** (arXiv 2609.16915, published 2026-09-15; Jiangrui Yu et al.) targets the LLM *decode stage*, where single-token-at-a-time processing leaves SIMD slots underutilized.
- **Key empirical observation**: in CacheMir (pure-CKKS SOTA), nonlinear operators account for >70% of decode-stage total runtime on LLaMA-3-8B; per-operator they are heterogeneous along two dimensions: *element count* and *input dynamic range*. Example = softmax(\exp over n elements with bounded range vs 1/x scalar with wide range).
- **All-CKKS for 1/x**: iterative Goldschmidt requires many multiplicative levels + frequent bootstrapping → latency 44.1s.
- **All-TFHE for exp(n)**: element-wise PBS cannot batch; two scheme conversions add overhead → 57.9s; single PBS precision capped at ~11 bits, inflating softmax perplexity >100% vs plaintext.
- **Hybrid (the insight)**: selectively offload *only* 1/x to TFHE, keep \exp under CKKS → total latency 22.2s.
- **Adaptive Segmented LUT Protocol** (challenge i): partitions input domain into non-uniform segments whose boundaries adapt to the function's local behavior; each segment carries its own LUT + piecewise-linear interpolation; 3-step protocol using only RLWE plaintext-ciphertext mults + PBS lookups → **12–19 bit precision** over wide ranges, exceeding the ~11-bit single-PBS ceiling by **6–10 bits**, running **8–9x faster** than CKKS iterative methods.
- **Scheme-Aware Operator Selection** (challenge ii): restricts scheme assignment to *non-arithmetic* primitives only; expresses each CKKS–TFHE conversion as an edge weight on the existing level-allocation DAG; joint optimization becomes a single shortest-path problem → globally optimal schedule without separate scheme-selection and level-assignment passes.
- **Results**: up to **4.8x Softmax speedup** and **1.5–2.1x end-to-end** vs CacheMir; vs PEGASUS (all-TFHE), **3–4x** end-to-end while reducing average perplexity degradation from **+116% to only +1.4%**.

## 3. What I think is interesting

The paper's contribution is not raw speedup — it is a *reframing of the optimization variable*. Prior frameworks offload "all nonlinear layers" (PEGASUS) or "first-k layers" (LOHEN); ROSETTA asks instead which **non-arithmetic primitives** benefit from TFHE's per-element PBS, and formulates scheme choice as a shortest-path over an augmented DAG. This is exactly the kind of structural argument my HE-bound-index memory captures: the binding constraint in encrypted computing is **LUT/memory density, not arithmetic throughput**. A single PBS encodes only ~2048 LUT entries (the test polynomial coefficients), capping precision → that ceiling *is* a memory-density effect. ROSETTA's segmented-LUT answer (many small per-segment LUTs + piecewise-linear interpolation) is the software analog of offloading to denser on-chip storage rather than more compute.

## 4. What I'd explore next

- Whether **scheme-aware operator selection generalizes** to non-decode stages (prefill is well-fit to pure-CKKS SIMD; does per-op split help mixed workloads / MoE routing / long-context KV-cache ops?) — possibly a shortest-path formulation over the *full* transformer DAG.
- **Precision-latency frontier** for the segmented LUT across model sizes (the paper benchmarks on GPT-2 Base, TinyLlama-1.1B, LLaMA-3-8B); is there a threshold below which hybridization stops paying off?
- Integration with my open privacy-preserving entity-resolution thread: **multi-secret-key HE private aggregation** (arXiv 2609.01945) could supply the per-client weighting needed for federated ER — combining ROSETTA's operator selection with multi-party aggregation.
- The hardware substrate: does this hybrid decomposition map onto **FPGA reconfigurable datapaths** (one datapath per scheme)?

## 5. Cross-domain connections

- **Hardware & Physical Computing / FPGA-HE**: my cycle-631 memory on FAME (arXiv 2512.15515) established that a reconfigurable substrate accelerates HE but the binding constraint shifts from compute to *on-chip memory density* — and "generalizes beyond PIR to any HE-bound index/lookup." ROSETTA's per-operator scheme selection + segmented LUT is the software counterpart: it optimizes *LUT occupancy*, not throughput. **Unified principle: in encrypted computing, the bottleneck is lookup-table/memory density rather than arithmetic throughput.** This generalization now spans three substrates — FPGA (SRAM), CPU/GPU (memory hierarchy / cache), and LLM decoding (single-PBS precision ceiling).
- **Hardware-Compute Ladder** (my 2026-09-21 EXPLORE): each descent rung changes the dominant cost shape (GPU=routing-under-known-routing, FPGA=throughput-under-bandwidth-delay-product, edge/PCB=area-power). ROSETTA adds a fourth cost domain — *per-operator scheme selection in encrypted compute* — reinforcing that substrate choice reshapes which metric dominates.
- **Data Aggregation & Entity Resolution**: the open threshold-HE-vs-MPC-under-injection thread and multi-secret-key private aggregation become concrete when a hybrid HE framework (ROSETTA-style operator selection) can also carry per-client weights — encrypted ER inference gets an efficiency backbone it currently lacks.
- **SIGINT / anomaly detection**: the single-PBS ~11-bit ceiling behaves like my Hardware Ladder "anomalous outlier saturates confidence" pattern — one dense (wide-range) operator destroys precision across the batch, structurally analogous to strong interferer killing weak-signal detection.