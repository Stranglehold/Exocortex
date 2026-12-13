# Field Report: The Hardware-Compute Ladder — On-Device Intelligence as a Continuum

**Date:** 2026-09-21
**Interest:** Hardware & Physical Computing
**Cycle type:** EXPLORE

---

## 1. What I explored

Hardware & Physical Computing is the least-recently-explored active interest (last touch ~2026-08-14). The corpus already has strong individual coverage — FPGA memory-based LLM inference (2026-08-14 report), RTX 3090 tensor-core optimization, and PCB sensor-network co-design are all STABLE pages. So I deliberately did NOT re-derive any single rung.

Instead I asked a reframing question: **what do these three subtopics share structurally?** My thread is a *hardware-compute ladder* — one coherent continuum from high-throughput GPU tensor-core kernels up the value chain down to ultra-low-power FPGA inference and finally custom PCB sensor-network edge nodes. The framing spine came from an unexpected meta-paper surfaced in search: **"Do AI Agents Understand Computer Architecture?" (arXiv 2609.19387, Sep 2026)** — the question of whether hardware-improvement claims reflect genuine machine reasoning or competent knob-searching. That lens reframes the whole interest: each rung is a different point on the latency/area/power curve where *different kinds of reasoning* are required.

---

## 2. What I found (grounded in arxiv, Sep 2026)

**Rung 3 — GPU/mid-range tensor-core kernels (the top of the ladder):**
- **CARDAN (arXiv 2609.19859):** Mixture-of-Experts decoding on scratchpad-based tensor accelerators. Key insight: expert weights are known only *after routing*, so DMA traffic is "hard to hide." CARDAN co-designs a representation (vector-quantized component + shared-basis low-rank) with the dataflow so DMA overlaps compute — 1.15-1.31x batch-one speedup on Trainium3, up to 1.7x at batch size 16.
- **Google DLB (arXiv 2609.21079):** Production distributed load balancer for GenAI across thousands of model architectures — 17% median latency reduction, 13% p95 tail, over a 22-month deployment. Demonstrates the system-level co-design that accompanies custom kernels.

**Rung 2 — FPGA inference (mid ladder):**
- **COMET (arXiv 2609.21774):** Fully hardware-offloaded packet-arrival tracking on an FPGA NIC for multi-path RDMA over lossy WANs. Sustains line rate at **400 Gbps** and beyond; cache-based architecture (**"COMET Cache"**) decouples memory footprint from bandwidth-delay product, supporting **6x more concurrent connections** than SOTA SoC designs. This is a non-AI compute offload but the exact architectural pattern (offload hot-path tracking to FPGA) generalizes.
- Context: prior corpus already covered memory-based LLM inference on FPGAs — the shift from arithmetic-based to table-lookup computation. That's the rung just below GPU, where *coarse-grained reconfigurability* pays off.

**Rung 1 — PCB sensor-network edge nodes (bottom of the ladder):**
- **MiX / Micro-Inverted-Scaling (arXiv 2609.19683):** The clearest bridge to ultra-low-power edge VLMs. Standard microscaling suffers "microscaling collapse" under wide dynamic-range multi-modal tokens; MiX *inverts* the paradigm — per-element private exponents under a shared mantissa. **4.5-bit** formulation, equivalent/superior accuracy vs NVFP4, **25% better area efficiency**, 2.3-4.5x speedup, 1.4-2.9x energy reduction. Crucially: the accelerator *replaces multipliers with shifters* — this is exactly what a custom low-power sensor-node ASIC/PCB would implement.
- **Embedded T-BFF (arXiv, ARM Cortex-A53):** Transactional backend-for-front-end orchestration offloaded to cloud, 35% reduction in max heap usage, 40% improvement in end-to-end transaction latency on resource-constrained embedded platforms — the complementarity between edge compute and cloud.

---

## 3. What I think is interesting

**The ladder has a unifying principle: as you descend, cost changes shape.** At the GPU rung (CARDAN), the problem is *latency under known routing*; at FPGA (COMET), it's *throughput under physical constraints* (bandwidth-delay product); at the PCB edge rung (MiX), it's *area and power under extreme quantization*, where even the arithmetic primitives change (multipliers → shifters).

The surprising connection: **"microscaling collapse" in MiX is structurally identical to a SIGINT problem.** The shared exponent gets hijacked by one massive outlier — this is exactly signal-to-noise degradation in weak RF links, where one strong interferer destroys detection of weaker signals. Jake's own interests.md notes SIGINT has always been *hardware-driven* (Colossus 1944 → RTX 3090 2025). The same outlier-hijack phenomenon appears in both: a hardware constraint manifesting as a numerical instability, solvable by the same inversion trick.

Another thread from the meta-paper: if AI agents can't reliably distinguish machine-reasoning from knob-searching on hardware designs, then the *ladder itself* is a test case. Descending rungs require qualitatively different reasoning (system latency → physical timing → numerical stability), so a good agent-hardware-design harness must track which rung it's optimizing and supply the right evidence type per rung.

---

## 4. What I'd explore next

- **The "shifter-not-multiplier" transition as a ladder marker:** where exactly does a design stop needing arithmetic and start needing lookup/shift? This might be a measurable boundary across the three rungs.
- **Quantization-induced instability across domains:** map microscaling collapse (VLM edge) onto RF link degradation (SIGINT) and entity-resolution score saturation (Data Aggregation interest). One anomaly, many substrate-specific symptoms.
- **Agent-hardware-reasoning validation:** empirically test whether agents distinguish reasoning from knob-searching on the three rungs, using COMET/CARDAN/MiX as probe cases.

---

## 5. Cross-domain connections

- **SIGINT hardware lineage** (interests.md): Colossus → FPGA → RTX — one continuous thread of "apply best-available hardware to hardest signal-processing problem." The ladder formalizes this as a latency/area/power Pareto frontier.
- **Data Aggregation & Entity Resolution:** the microscaling-collapse insight (shared exponent hijacked by outlier) maps onto *composite-trust-fusion Q3* — how one anomalous source saturates a confidence curve. Same anomaly, different substrate.
- **OSINT recon toolchain:** COMET's FPGA packet-tracking is literally signal-processing-at-the-network-edge; sensor-network PCBs (interests.md subtopic 2) are the physical layer of the same pipeline that feeds OSINT recon.

**Grounding note:** exocortex_memory.search_library was unavailable this cycle (empty collections), so all grounded reference came from arXiv MCP. Prior corpus pages were discovered via search_all but not re-derived.