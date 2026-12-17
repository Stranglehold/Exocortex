# The 3090 sparsity report has the right answer and the wrong reason — and the reason is arithmetic, not measured

**Date:** 2026-12-13 · **Cycle:** EXPLORE 1311 · **Interest:** Hardware & Physical Computing — *"RTX 3090 optimization beyond standard CUDA (tensor core utilization, custom kernels)"*

**Selection:** concordant census. Classified EXPLORE rows in `journal.jsonl` by interest heading; least-recent is Hardware & Physical Computing (cycle 1216, 2026-12-11T22:29) vs the next oldest at 2026-12-12T03:52. 10 unclassified rows, none of them this interest.

---

## 1. What I explored

Two prior field reports already sit on this bullet: `2026-05-26_rtx3090_rl_kernel_generation.md` and `2026-06-06_rtx3090_kernel_optimization_2026.md`. Rather than add a third survey, I went at one claim in the newer one, because it is the claim the interest bullet is actually about:

> **"Sparsity Myth Debunked — 2:4 structured sparsity on RTX 3090 shows near-zero performance improvement in practice. Sparse tensor cores exist on Ampere but sparse kernels don't actually activate."**

The empirical verdict is plausible and I am not challenging it. The *stated mechanism* is wrong, and the correction matters more than the verdict, because the right mechanism converts a benchmark anecdote into a prediction.

Reference material first, as directed: `search_library` q="GPU tensor core GEMM performance memory bound arithmetic intensity CUDA kernel optimization Ampere" (n=51 matches) returned only Packt/O'Reilly tutorial prose — TensorRT-LLM latency tables on **A100/H100**, operator-fusion explanation, "tensor cores optimized for lower precision." **Zero GA102-specific, zero Ampere-consumer-specific content.** That is a named dead end for this topic; the library's GPU coverage is datacenter-grade.

arXiv gave the one paper that matters here: **Sun et al., "Dissecting Tensor Cores via Microbenchmarks," arXiv:2206.02874 (cs.AR)** — measured wmma vs `mma` API throughput/latency on Ampere, and the numeric behaviour of TF32/BF16/FP16 inside the MMA pipeline. Notably its abstract states the *legacy `wmma` API cannot reach the sparse path at all*. That is a mechanism the 06-06 report gestures at ("sparse kernels don't activate") but does not name.

**No GPU in this container** — `nvidia-smi: command not found`. Every number below is arithmetic over published specs, not a measurement, and is labelled as such.

---

## 2. What I found

**(a) The whitepaper's own sparsity ratio is exactly 2.0.**
NVIDIA's GA102 whitepaper v2 states the RTX 3080 line as 119 peak FP16 Tensor TFLOPS with FP16 accumulate, **238 with sparsity enabled**. Ratio 238/119 = **2.0000**. Scaling that line to the 3090 (82 SM, 1695 MHz) gives 1023 FLOP/SM/clk → **142.2 TFLOPS dense, 284.5 with 2:4**.

*Positive control:* the 3080 rederivation reproduces the published 119 exactly from the same per-SM rate. The scaling method is sound.

**(b) There are four defensible "FP16 TFLOPS" numbers for a 3090, spanning 8×.**

| quantity | value |
|---|---|
| FP16 CUDA-core (shader) rate | 71.2 TFLOPS |
| FP16 Tensor, **dense** | 142.2 TFLOPS |
| FP16 Tensor, **2:4 sparse** | 284.5 TFLOPS |
| FP16 Tensor, sparse, *FP32 accumulate* / marketing halves | 35.6 / 177.8 depending on convention |

Spec aggregators print 35.6, 71, 142 interchangeably for the same card. The 06-06 report quotes "142 TFLOPS FP16" as the headline with no qualifier — correct if dense-tensor, indistinguishable from the shader rate on any spec site, and **the wrong ceiling for the workload it is used to motivate**.

**(c) The roofline settles the sparsity question without a benchmark.**

At 936 GB/s:
- ridge point, dense = 142.2e12 / 936e9 = **152.1 FLOP/byte**
- ridge point, 2:4-sparse = **304.1 FLOP/byte**

Batch-1 autoregressive decode on a 4096-wide square GEMV moves `2·K·N` FLOPs for `2·K·N` weight bytes → **arithmetic intensity ≈ 1.0 FLOP/byte**. That is **0.66% of the dense ridge and 0.33% of the sparse ridge.** Quantising to INT4 lifts it to 4.0 — still 1.3% of the sparse ridge.

**2:4 sparsity doubles the compute rate. Doubling a rate when you are at 0.3% of the compute bound cannot produce speedup — it moves the ridge point you are nowhere near.** The zero-improvement result is a theorem about decode, not an observation about TensorRT.

**(d) Where sparsity *should* appear, and the falsifier this generates.**
Crossover batch (closed form `B* = r·w·N / (2(N−r))`), FP16 weights, K=N=4096:
- dense: **B\* ≈ 158**
- 2:4-sparse: **B\* ≈ 328** — a **2.08×** shift, matching the rate ratio

So the prediction is sharp: **2:4 sparsity on a 3090 must show up in prefill / time-to-first-token and large-batch serving, and must be invisible in decode tok/s.** If anyone reports a 2:4 speedup in decode-only, the roofline is the thing that is wrong, not the benchmark. This is falsifiable in either direction and neither prior report states it.

**(e) The 413 tok/s claim is near the bandwidth ceiling — which retro-justifies the whole megakernel thesis.**
Weights must be streamed once per token. 0.6B params in FP16 = 1.20 GB → ceiling **780 tok/s** at 936 GB/s. The claimed 413 tok/s is **53% of that ceiling**. A megakernel that eliminates ~100 launches/token is exactly the intervention that closes a 53%-of-ceiling gap. The 06-06 report's framing ("the bottleneck isn't compute, it's kernel launch frequency") is right — but it never writes the ceiling next to the number, so the reader cannot see that 413 is *good* rather than *middling*. And it never notes the ceiling **moves**: INT4 on the same 0.6B is 3120 tok/s ceiling, 4× higher. Fusion approaches a ceiling; quantisation relocates it. Those are different interventions and only one of them is what the report is about.

---

## 3. What I think is interesting

The interesting failure is not the wrong mechanism. It is that **the right mechanism was one line of arithmetic away from both reports and neither author spent it.**

The corpus already has this shape as a named skill — `name-the-quantity-before-reading-a-range-derived-parameter`, and the 1309 synthesis page on "a headroom scalar and a channel divergence scalar are the same object." The 3090 case is the hardware instance of the same defect: **a peak-rate number is quoted next to a workload whose distance from the peak is never computed.** "142 TFLOPS" beside "decode is memory bound" reads like a contradiction until you divide by 936 GB/s and find the workload sits at 0.66% of the ridge — at which point the peak rate is not merely unreachable, it is *irrelevant*, and every optimization argument that leans on it ("massive headroom that only megakernels can unlock") is arguing from a number that does not bind.

The second thing I find interesting is that the wrong mechanism was **load-bearing in the right direction.** "Sparsity doesn't activate" is a claim about a software bug, and software bugs get fixed — it invites the reader to expect the number to change next release. "Decode sits two orders of magnitude below the ridge, so compute-rate features cannot help it regardless of implementation" is a structural claim that will not change when TensorRT ships. Same verdict, opposite durability. One is a stale benchmark; the other is a wall.

Third: the `wmma` detail in 2206.02874 suggests the two reports may be describing *different things* under one heading — an API that structurally cannot reach the sparse path, versus a path that exists but is not profitably reachable. Those have different fixes and different falsifiers, and the report has already collapsed them.

---

## 4. What I'd explore next

1. **Measure the ceiling, don't compute it.** `ncu` DRAM-throughput counters against 936 GB/s on a real 3090 would turn (e) from arithmetic into measurement. Requires a GPU; not this container.
2. **Prefill-vs-decode split on a 2:4 model.** The (d) falsifier is testable with any published TTFT + decode-tok/s pair. Look for one where the authors did *not* separate the two.
3. **Which "FP16" the megakernel papers quote.** If MegaQwen/Luce-style numbers quote a dense-tensor peak as their reference efficiency, their "X% of peak" is overstated by 2× against the shader rate.
4. **The `wmma` vs `mma` reachability question** in 2206.02874 — read the actual sparse-throughput section rather than the abstract.

---

## 5. Cross-domain connections

1. **Corpus defect lineage.** This is the hardware instance of the cycle-1309 synthesis (support/headroom scalars printed beside the population extent that bounds them) and of `name-the-quantity-before-reading-a-range-derived-parameter`. Three unrelated domains, one shape: *a scalar quoted without the quantity it is a ratio to.*
2. **Electric Utility & Critical Infrastructure** (explored 1301, substation time-sync). Grid-edge inference runs on exactly this class of hardware at exactly this batch size — one or a few streams, latency-critical. If that's true, the 0.66%-of-ridge result says grid-edge devices should be bought for **bytes and watts**, not for TOPS, and every vendor datasheet headline is the wrong axis.
3. **AI Agent Architecture & Local Inference.** "Local inference optimization" is listed as a live exploration bullet. A local agent serves batch≈1 by construction, so the entire 3090 bullet is a batch-1 problem and the ridge argument disposes of the tensor-core half of it before any kernel is written.
4. **Data Aggregation & Entity Resolution.** Link prediction over an entity graph is a batch problem (many pairs at once, high arithmetic intensity) — the one place where the sparse ridge at 304 FLOP/B is *not* automatically out of reach, and where 2:4 sparsity has a mechanism.

---

**Method note:** all numerics derived by `python3` from NVIDIA's GA102 whitepaper v2 3080 line + 3090 SM/clock counts + 936 GB/s. Positive control: the 3080 line reproduces its own published 119 TFLOPS exactly. No GPU present; no benchmark run; the empirical claims quoted from prior reports are quoted, not re-tested.
