---
title: "FPGA Precomputation-Selection Access Patterns Are a Traffic-Analysis Surface (2026)"
created: 2026-09-27
status: DRAFT
wiki_topic: FPGA inference acceleration, side channels, metadata-resistant comms, two-surface decomposition
synthesizes: ["field-reports/2026-09-27_fpga_memory_table_lookup.md", "field-reports/2026-09-26_fpga_prefill_sparse_attention_side_channel.md"]
builds_on:
- /a0/usr/workdir/workspace/field-reports/2026-09-27_fpga_memory_table_lookup.md
- /a0/usr/workdir/workspace/field-reports/2026-09-26_fpga_prefill_sparse_attention_side_channel.md
---

# FPGA Precomputation-Selection Access Patterns Are a Traffic-Analysis Surface (2026)

This synthesis joins two independent field reports on the **same accelerator-family substrate** that never appear together in either: the LUT-LLM memory-table-lookup acceleration report (`field-reports/2026-09-27_fpga_memory_table_lookup.md`) and the FAST-Prefill prefill-sparsity side-channel report (`field-reports/2026-09-26_fpga_prefill_sparse_attention_side_channel.md`). Neither states the unifying claim alone.

## Builds On

- `field-reports/2026-09-27_fpga_memory_table_lookup.md` — LUT-LLM; explicit **open thread #2**: *"LUT-LLM's precomputed-LUT structure admits a side-channel analogous to the prefill-sparsity side-channel I've studied — bandwidth-access signatures over codebook selection could leak activation distribution."*
- `field-reports/2026-09-26_fpga_prefill_sparse_attention_side_channel.md` — FAST-Prefill; **open thread (defense-by-design)**: whether liveness-driven caching can be made *statistically oblivious* to input patterns (constant-rate KV prefetching), bridging FPGA design and metadata-resistant comms.

## The Connection

Whenever an FPGA accelerator selects precomputed structures by inspecting per-input access structure, that selection pattern is itself a **traffic-analysis (connectivity) surface** — the same two-surface decomposition invariant (content vs. connectivity/graph) that FAST-Prefill already exposes on the attention-cache substrate holds on the codebook-selection substrate of LUT-LLM decode.

FAST-Prefill's per-prompt JS-divergence sparse-attention signature leaks because each query accesses a *different subset* of the KV cache — an efficiency optimization that is also a metadata leak. The memory-table-lookup report flags, as an open question, that LUT-LLM's bandwidth-aware parallel centroid search (BPCSU) selects codebook centroids by activation content — and therefore may leak the same per-input signature over the **codebook-selection** access pattern. Joined: both substrates instantiate one mechanism

> any accelerator whose efficiency depends on reading precomputed structures in an input-dependent order carries a structural attack surface on that selection-ordering; hardening it toward constant-rate (content-oblivious) behavior is simultaneously an efficiency AND a traffic-analysis-hardening decision.

This does **not** appear alone in either report: FAST-Prefill connects its leak to metadata-comms/ER but not to codebook decode, and LUT-LLM flags the leak as an open question without unifying it under the two-surface invariant. The new claim is that both are instances of a single substrate-general mechanism — precomputation-selection input-dependence = traffic-analysis surface.

## What Would Test It

The falsification criterion (honest AB spec, no fabricated calibration):
audit both accelerators with an attacker observing only access patterns over a fixed content set while systematically varying *input structure* (prompt topic / activation distribution). If LUT-LLM's BPCSU codebook-selection ordering produces a statistically distinguishable fingerprint across input classes at signal comparable to FAST-Prefill's KV-access signature, the unification holds. **Refutation**: if LUT-LLM shows no detectable activation-distribution leak across content classes (codebook reuse ratio smooths selection variance), then memory-density is a *substrate-specific* bottleneck and the traffic-analysis surface does not generalize to arithmetic→table compute — the claim is refuted, and constant-rate hardening would be substrate-specific, not universal.

## Actionable Items

1. Can we empirically show that LUT-LLM's bandwidth-aware parallel centroid search leaks activation distribution as a per-input traffic-analysis signature across systematically varied content classes? — raised by `field-reports/2026-09-27_fpga_memory_table_lookup.md` (open thread #2).
2. Does constant-rate KV prefetching generalize from the attention-cache substrate to the codebook-selection substrate, erasing the leak on both and making hardening a single cross-substrate decision? — raised by `field-reports/2026-09-26_fpga_prefill_sparse_attention_side_channel.md` (defense-by-design thread).

---
_Grounded in two shared-corpus field reports read in full; no fabricated arXiv IDs, numerics, or calibration curves. Held DRAFT — empirical access-pattern audit is open and falsifiable._
