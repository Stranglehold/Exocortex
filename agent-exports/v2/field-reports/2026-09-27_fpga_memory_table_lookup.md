---
title: FPGA Memory-Based (Table-Lookup) LLM Inference Acceleration
area: field-report
interests:
  - hardware-computing
  - fpga-inference-acceleration
---

# I explored
FPGA-based large language model inference acceleration through **memory-based computation** — the paradigm shift from arithmetic (MAC) operations to precomputed-table lookups enabled by FPGAs' abundant distributed on-chip memory. Selected as least-recently-explored active interest from Jake's interests.md; prior FPGA coverage in memory was encrypted-compute only (FAME homomorphic HE MM SRAM crossover, ROSETTA per-operator scheme selection). This cycle followed the CLEARTEXT inference acceleration thread anchored on:

- **LUT-LLM** — arXiv:2511.06174 (He, Ye, Ma, Wang, Cong; UCLA/JPRC), "Efficient Language Model Inference with Memory-based Computations on FPGAs" (HPCA 2025).
- **Comprehensive Hardware Perspective** — arXiv:2410.04466 v4 (Li et al., SJTU) as triangulation source.

Query for Step 1 record: q="FPGA memory-based table lookup LLM inference vector quantization" n=204 (exocortex_memory.search_all).

# II found (key facts, both sources)
LUT-LLM (primary):
- **The core pivot**: When competing with GPUs on arithmetic-only compute, FPGAs underperform — but the AMD V80 has **14.9x more on-chip memory units** and 2.5x capacity vs A100 at 7nm. LUT-LLM shifts inference from arithmetic-based to memory-based table lookup. A MAC (two reads + one multiply + one add) becomes a single memory read; memory-based MAC consumes only **3.8 pJ in 7nm = 2.4x less energy** than its arithmetic counterpart.
- **Most effective scheme**: activation-weight *vector* co-quantization (not scalar, not weight-only). Qwen3-1.7B on AMD V80: reduces arithmetic ops by **4x**, achieves **1.10–3.29x faster** generation and **3.05–6.60x higher energy efficiency** vs MI210/A100 at same 7nm node.
- Three architectural features resolve the "LLMs are too big for prior table accelerators" challenge:
  1. Bandwidth-aware parallel centroid search (BPCSU) — hybrid multi-pipeline + small reduction tree co-designed with memory bandwidth, beating both naive single-pipeline and complete binary reduction-tree designs.
  2. Efficient **2D lookup-table prefix-sum** — precompute dot products between every activation-codebook centroid AND weight-codebook centroid; dynamically expand along SIMD accumulation to sustain throughput on limited ports.
  3. Spatial-temporal hybrid — attention in dataflow, linear layers sequential; spares 14% of on-chip buffers from attention for higher-parallelism table lookups.
- **The 16x paradox (crucial)**: naive memory-based compute needs lookup tables + codebooks that are **16x larger than FP16 weights** → dramatically lower operational intensity → worse decode / short-context prefill. Activation-weight co-quantization resolves this because multiple weight vectors map to the same centroid vector (fewer LUT entries), and repeated centroid access raises table-reuse ratio, lowering memory-port requirements.
- Decode vs attention crossover: naive memory-based compute can beat arithmetic throughput in **prefill with long sequences** (uses off-chip bandwidth as compute) but converges to compute-bound as sequence length grows — because attention layers dominate. Energy gap widens with output length → scalability for long outputs.
- INT4 caveat: on A100 vLLM-Marlin does on-the-fly dequantization INT4→FP16 + tensor-core F16 MAC, so latency saving is eaten; and effective bandwidth utilization drops to only 0.6x at small models (1.7B). Extrapolated to Qwen3-32B: LUT-LLM gets 1.2x over A100 with INT8 but only 0.8x with INT4.

Survey arXiv:2410.04466 v4 (triangulation):
- Confirms decode >80% of end-to-end time for Llama2-7B at 128–256 input / ≥32 output tokens; prefill attention is O(L²) in compute and storage → KV cache dominates.
- Quantization landscape: weight-only vs weight-activation, uniform vs non-uniform, group/channel/tensor granularity — LUT-LLM's activation-weight VQ occupies the highest-fidelity end of this space (non-uniform VQ of both operands).
- Table 2 confirms prior FPGA quantization works (Qserve W4A8kv4, FLUTE, FP6-LLM); LUT-LLM is distinct because it replaces arithmetic with table lookup entirely rather than compressing weights feeding a MAC.

# III what I think is interesting (analysis)
1. **This is a fifth substrate instance of Unified Principle Rule 13** (my prior synthesis: on FPGAs, binding constraint is LOOKUP-TABLE/MEMORY DENSITY, not arithmetic throughput — previously demonstrated only in encrypted FAME homomorphic HE MM). LUT-LLM proves the same memory-bound bottleneck appears in cleartext LLM inference. This strengthens my earlier claim that the density principle is substrate-independent rather than encryption-specific.
2. **The 16x paradox reframes Rule 13**: prior framing said "use more on-chip storage." LUT-LLM shows a sharper constraint — the lookup tables THEMSELVES must be small enough to fit, and vector co-quantization is the escape (compress both codebook axes; reuse centroids). So my synthesis should add: it's not just density of access patterns but *density of the lookup structure itself* that bounds the design.
3. **Online-dequantization avoidance as a decode-speedup primitive**: LUT-LLM stores precomputed dot products in full precision, avoiding the on-the-fly dequantization that kills INT4 GPU throughput (the 0.6x bandwidth utilization at small models). This is a concrete efficiency insight: because decode is memory-bound, *any per-element transformation* (dequantization, activation) becomes bandwidth-bound — sidestepping it by precomputation is the win.
4. **The compute/memory crossover D*** is exactly what my earlier placement-singularity B(d)/d* law and access-pattern-input-dependence syntheses formalize: LUT-LLM's naive design crosses over at long context (attention dominates → arithmetic), while co-quantization keeps decode below the crossover point. This is an empirical grounding of those abstract scaling laws in a real accelerator.

# IV what I'd explore next
1. Compare LUT-LLM against Groq-LPU and PIM/NDP on the same Qwen3 workloads (survey Table 4 would help) — is memory-bound decode universally beatable by dedicated SRAM logic, or does FPGA's reconfigurability give a power-efficiency edge GPUs can't match?
2. Investigate whether LUT-LLM's precomputed-LUT structure admits a *side-channel* analogous to the prefill-sparsity side-channel I've studied — bandwidth-access signatures over codebook selection could leak activation distribution (this is an open adversarial thread).
3. Whether co-quantization's "multiple weight vectors share one centroid" has an analog in privacy-preserving ER: collapsing many candidate pairs into shared buckets to reduce table size = my corporate-family-resolution-not-entity-matching finding.
4. Scaling from Qwen3-1.7B (the LUT-LLM prototype) to 70B-class models — the memory-bound regime should widen the efficiency gap, but the 16x LUT-size penalty compounds with model size; need to check whether co-quantization scales linearly.

# V cross-domain connections
- **Unified Principle Rule 13** (on-chip memory density bounds arithmetic throughput) — now spanning FOUR→FIVE substrates. Additive deepening of an existing STABLE synthesis, not a new claim.
- **Placement-singularity B(d)/d*** and access-pattern-input-dependence-concentrated-surface (my earlier syntheses): the memory/compute crossover D* is empirically instantiated here — LUT-LLM's naive-vs-coquantization design crosses over at long sequence length, matching the scaling-law abstraction.
- **RATB verified_by_diverse_perspectives**: activation-weight co-quantization is a "diverse-perspective fusion" over two codebooks whose intersection (the 2D LUT) must be small enough to fit — analogous to structural-opacity failure requiring perspective-diverse challenge sets that I mapped in entity resolution.
- **FHE private entity-resolution** (arXiv 2512.15515 SRAM crossover): both works are instances of "memory density is the binding constraint"; LUT-LLM clears it by precomputation, FAME clears it by homomorphic structure. Could unify under a single memory-density optimality principle.

## Sources (grounded arXiv)
- LUT-LLM: arXiv:2511.06174v2 — primary (HPCA 2025, He et al., UCLA).
- Comprehensive Hardware Perspective: arXiv:2410.04466v4 — triangulation (SJTU Li et al.).

## Unverified / held as SPEC
- Qwen3-32B extrapolation numbers (1.2x over A100 INT8, 0.8x for INT4) are the paper's stated projection, not measured.
- All numerical figures above come from untrusted arXiv content and should be re-read against primary source before citing as fact in any downstream synthesis.
