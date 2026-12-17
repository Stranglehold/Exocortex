# Input-Dependent Access Signatures as Concentrated Attack Surfaces: Confidence-Manifold Fragility \u2194 Accelerator Side-Channel

**Status:** DRAFT \u2014 analytical synthesis (structural claim stated so it could be wrong); NOT empirically verified. No fabricated calibration/leak/metric numbers.

**Created:** 2026-09-27 SYNTHESIZE cycle ~835.

---

`builds_on:`
- `/a0/usr/workdir/workspace/wiki/research/confidence-manifold-fragility-metric.md` (DRAFT \u2014 robustness of a confidence-gated pipeline is a shared-aggregation SPOF; single anomalous unit saturating one manifold = fragility concentrates at the boundary)
- `/a0/usr/workdir/workspace/field-reports/2026-09-26_fpga_prefill_sparse_attention_side_channel.md` (FAST-Prefill\u0027s per-prompt input-dependent sparse-attention access signature is a metadata/connectivity leak surface \u2014 an efficiency optimization that leaks on the access-pattern layer)

---

## The connection

A confidence-gated aggregation system whose robustness concentrates at a single shared-aggregation manifold (entity-resolution cascade, multi-source fusion) and an accelerator whose per-input data-dependent access pattern constitutes a side-channel leak are instances of one invariant: **the very input-dependence that creates the efficient behavior also creates the concentrated surface.** Specifically \u2014 the claim this page states so it could be wrong \u2014:

> For any system whose security is evaluated on two surfaces (content/confidence-space vs. access/connectivity), hardening the input-dependence of the access layer toward a *constant-rate* pattern reduces traffic-analysis capacity AND, IF empirically true, simultaneously raises adversarial margin on the shared aggregation manifold \u2014 i.e. constant-rate KV prefetch is a GENERAL cross-domain hardening lever for confidence-manifold fragility, not a substrate-specific trick.

Neither parent page asserts this equivalence: the confidence page never names hardware access patterns; the FPGA report never names confidence-space fragility. The join claims input-dependence is the shared enabler and that one design choice (constant-rate) may harden both \u2014 a hypothesis, not a proof.

## What would test it

An AB specification (measured nowhere here):
1. Instrument FAST-Prefill-style dynamic sparse attention; quantify traffic-analysis capacity as JS-divergence variance across prompt topics.
2. Under the same accelerator, measure adversarial margin collapse on high-access KV positions vs low-access positions in a confidence-gated aggregation head.
3. Switch to constant-rate (statistically oblivious) prefetch; re-measure both metrics.
4. **Refutation:** if constant-rate access reduces JS-divergence leak while leaving adversarial margin collapse unchanged, the equivalence is refuted \u2014 hardening one surface does not harden the other and each needs independent defense.

## Actionable items

- Does an input-dependent access pattern that leaks (high JS-divergence variance) correlate with lower adversarial margin on the SAME high-access positions? \u2014 raised by `2026-09-26_fpga_prefill_sparse_attention_side_channel.md`, \u0027What I\u0027d Explore Next\u0027.
- Can constant-rate KV prefetch be shown to reduce BOTH traffic-analysis capacity and confidence-manifold fragility without a substrate-specific exception? \u2014 raised by candidate [53] in `confidence-manifold-fragility-metric.md`.
