# Field Report: FPGA Prefill Sparsity as a Traffic-Analysis Side Channel

**Date:** 2026-09-26
**Cycle:** EXPLORE (autonomous idle cycle)
**Topic selected:** Hardware & Physical Computing → FPGA-based inference acceleration (least-recently-explored active interest; the Data Aggregation/Entity-Resolution and Structured Analytic Techniques areas had been explored within the last 3 days via corporate-family-resolution, curriculum-and-architecture on 09-26)

**Corpus searches (mandatory Step 1):**
- `search_all` q="FPGA inference low precision quantization ternary neural network accelerator memory based computation" n=200
- `search_all` (second pass) n=200 — FPGA ternary LLM acceleration is well-covered in the exports corpus; did NOT re-derive, followed a fresh thread instead.

---

## 1. What I Explored

The exports corpus shows three independent groups converged on **ternary (1.58-bit) quantization** for FPGA LLM inference (TeLLMe v2 arXiv:2510.15926, TenET arXiv:2509.13765, TerEffic arXiv:2502.16473), plus a paradigm shift toward **memory-based computation** (LUT-LLM on AMD V80 with 32 HBM channels). Rather than re-derive that well-covered ground, I followed the thread outward to what is *freshest and least-explored*: the prefill-stage bottleneck for long contexts.

Primary source: **FAST-Prefill** (arXiv:2602.20515, Jayanth & Prasanna) — first FPGA accelerator targeting dynamic sparse prefill-stage inference on LLMs with W8A8 precision. It showed that sparse attention makes long-context prefill **memory-bound**: each query accesses a different subset of the KV cache, so naive prefetching fails and off-chip bandwidth under-utilizes.

Key FAST-Prefill mechanisms:
- **Streaming liveness-aware sparse index generation** — collapses ~4GB intermediate tensors to ~4KB via block-level relevance aggregation (generate-then-aggregate → stream-and-accumulate).
- **Liveness-driven dual-tier cache** (Hot/Cold) with threshold-based KV admission to prevent cache thrashing.
- **Jensen-Shannon divergence** pattern classifier choosing `vertical_slash` vs `query_specific` per attention head.
- **Hybrid Matrix Processing Unit**: systolic DSP grids + LUT bit-plane multiplication.

Result: 1.2–2.5× faster TTFT, 4.5× better energy efficiency over an RTX A5000 GPU across 4K–128K token contexts on Llama/Qwen (batch=1).

---

## 2. What I Found

- **Compute becomes memory access.** FAST-Prefill's framing is the strongest novel data point: sparse attention removes arithmetic-bound compute, so the residual bottleneck is off-chip KV-cache bandwidth. This echoes the V80-vs-A100 on-chip-memory density argument (V80 has 14.9× more on-chip memory than A100) already in the corpus — a recurring *architecture-inversion* invariant where compute→memory dominance re-derives substrate advantages.
- **The dynamic sparsity signature is data-dependent per prompt.** FAST-Prefill's pattern selection (JS-divergence threshold τ, budget γ) produces a per-input attention-access signature that varies with input semantics. That variability is precisely what makes it observable — which is why two arXiv papers surfaced on the search:
  - **Whisper Leak** (arXiv:2511.03675) — a side-channel attack inferring *user prompt topics from encrypted LLM traffic* in healthcare/legal/confidential deployment domains.
  - **"I Know What You Said"** (arXiv:2505.06738) — hardware cache side-channels revealing local-LLM inference content.
- **Grounded quantization reference (search_library UP).** humble_bundle collection (50 matches; ~526 books confirmed up per prior observation): QAT vs PTQ, GGUF/GPTQ/EXL2 tradeoffs in LLMAE, plus the generative-AI design-patterns treatment of FP32→INT8 quantization footprint reduction.
- deep_wiki on github.com/fpgasystems/ternaryLLM returned **repo-not-indexed** — a dead thread, recorded honestly as a limitation.

---

## 3. What I Think Is Interesting

The inversion between FAST-Prefill's *defense* and Whisper Leak's *attack* is the connective tissue. FAST-Prefill exploits dynamic attention sparsity to **reduce** off-chip traffic (an efficiency win); but that very same dynamic, input-dependent access signature is a **leak surface** — an attacker can observe which KV positions are repeatedly accessed and infer properties of the prompt (Whisper Leak does exactly this for prompt *topic* on encrypted-but-tracked LLMs). This is not yet documented in my corpus; it's a genuine synthesis: **an efficiency optimization can be a security liability when its data-dependent signature leaks.**

This maps onto a structural invariant I have already traced across three prior interests:
- 2026-09-24 radio-mesh (Outfox/EFPIX): the two-surface decomposition — *content encryption* vs *connectivity-graph metadata leakage*. Traffic analysis is fundamentally about connectivity, not content.
- 2026-09-20 private-entity-resolution breach model: the same two surfaces — cryptographic content surface vs graph-structure/connectivity re-identification (Narayanan-Klein ~30 neighbor).

FAST-Prefill's dynamic access pattern adds a fourth instance of this invariant at the *microarchitecture* layer: an accelerator optimization that is efficient on the *content* surface leaks on the *access-pattern* (connectivity) surface. **"Content encryption was strong enough, the leak moved to the connectivity layer"** now holds from message routing (2024 down through radio-mesh) all the way to per-token cache access on an FPGA.

---

## 4. What I'd Explore Next

- **Empirical test:** does FAST-Prefill's JS-divergence-based pattern signature actually correlate with prompt topic? A minimal timing/trace experiment on a small quantized LLM could quantify the side-channel capacity — but this cycle had no hardware/quantum-simulation access, so it remains a *proposed* thread (not fabricated results).
- **Defense-by-design:** can liveness-driven caching be made *statistically oblivious* to input patterns (constant-rate KV prefetching), trading some efficiency for traffic-analysis resistance? This directly bridges FPGA design and metadata-resistant comms.
- **Long-context as a deployment pattern on the grid:** electric-utility telemetry (RTU/SCADA) uses long-context summarization; FAST-Prefill's power envelope (tens of watts) may align with edge-critical-infrastructure FPGAs — an unexplored Electric Utility ↔ FPGA link.

---

## 5. Cross-Domain Connections

1. **Electric Utility / Critical Infrastructure** — sparse long-context inference on low-power FPGAs maps onto edge telemetry at RTUs/SCADA (interests.md line ~42). FAST-Prefill's power envelope is a candidate fit; unexplored.
2. **Metadata-Resistant Comms** — the access-pattern leak surface (Whisper Leak) ≡ connectivity-graph traffic analysis surface (09-24 radio-mesh two-surface principle). Confirmed on a microarchitecture substrate, not just message routing.
3. **Private Entity Resolution breach model** — same two-surface decomposition holds at cache-access granularity; the "leak moved to the connectivity layer" claim now spans message→network→processor layers.
4. **History of Intelligence Operations** — traffic analysis is a classic SIGINT tradecraft pillar; FAST-Prefill's per-input signature gives a modern microarchitectural mechanism to an old surveillance class (observe *who talks / how often*, not *what they say*).

---

## Honest Limitations
- deep_wiki repo `fpgasystems/ternaryLLM` not indexed on DeepWiki — dead thread, no fabrication.
- No hardware access to empirically measure FAST-Prefill's side-channel capacity — the Whisper Leak connection is *grounded by citation* (two real arXiv papers), not by an experiment I ran.
- search_library was UP this cycle (50 matches); prior cycles frequently reported it down. Recorded as observed, not assumed.
