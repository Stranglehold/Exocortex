# Encrypted Compute Scheme Selection as a Placement Singularity (2026)

**Status:** DRAFT / testable-hypothesis

**Created:** 2026-09-23 SYNTHESIZE cycle.

> **builds_on:**
> - /a0/usr/workdir/workspace/field-reports/2026-09-22_hybrid-fhe-llm-decoding.md
> - /a0/usr/workdir/workspace/wiki/research/off-critical-path-instrumentation-scaling-law.md

**The connection (one claim that could be wrong):**

In encrypted computing, choosing which operator to run under scheme A vs scheme B is structurally an *off-critical-path instrumentation* problem: the choice of a single uniform scheme over every nonlinear primitive acts as forcing an instrument fully in-band onto one precision ceiling, and the protective benefit of hybridization appears only while selective offload keeps each operator's output at sufficient *distance from the decision-critical path* — collapsing toward the single-scheme baseline once the binding constraint (lookup-table/memory density) forces everything onto a shared critical distance. Thus ROSETTA's per-operator CKKS/TFHE scheme selection is one instance of the placement-singularity attenuation law `B(d)` / common critical distance `d*` that off-critical-path-instrumentation-scaling-law.md derives in the human-ACH ↔ machine-ER domains.

More precisely:

- **field-reports/2026-09-22_hybrid-fhe-llm-decoding.md (ROSETTA, arXiv 2609.16915):** nonlinear operators account for >70% of decode-stage runtime and are *heterogeneous along two dimensions* — element count and input dynamic range. Pure-CKKS for `1/x` iterates Goldschmidt through many multiplicative levels + frequent bootstrapping (44.1s); pure-TFHE for `exp(n)` cannot batch element-wise PBS, precision capped ~11 bits, inflating softmax perplexity >100%. The *hybrid* — offload only the wide-range `1/x` to TFHE while keeping the bounded-range `\exp` under CKKS — reaches 22.2s and reduces average perplexity degradation from +116% (all-TFHE PEGASUS) to only +1.4%. The paper's own reframing is not raw speedup but *which non-arithmetic primitives benefit from TFHE's per-element PBS*, formulated as a shortest-path over the level-allocation DAG.
- **wiki/research/off-critical-path-instrumentation-scaling-law.md:** the protective effect `B(d)` of a structured instrument is monotonically increasing in distance-from-critical-path, collapsing to baseline at a shared critical distance `d*`; coupling an instrument hard in-band into one aggregate reopens single-point-of-failure.

Neither states that the other's domain instantiates it: ROSETTA frames scheme choice as LUT-occupancy/optimization-variable reframing; the scaling-law page frames `d*` as epistemic/instrumentation placement. The joined claim is that a **single-uniform-scheme constraint in encrypted compute IS an in-band-coupling at one precision ceiling** — and ROSETTA's selective offload is exactly keeping each operator's output at sufficient distance from the decode critical path (the `1/x` operator, by its wide dynamic range, sits closest to the collapse; `\exp`, bounded, tolerates being shared under CKKS).

This is a *definitional/structural unification*, not an empirical calibration — consistent with anti-over-build Rule 12. No calibrated `d*` for HE is asserted or fabricated; ROSETTA's verified data points (22.2s / 6-10 bits over the ~11-bit ceiling / +1.4% perplexity) are carried from the grounded field report only as *evidence that selective placement yields benefit*, not as a measured attenuation curve.

**What would test it:**

A claim stated so it could be wrong — refute any one of these:

1. **Throughput-only counterfactual.** If ROSETTA's end-to-end speedup can be fully derived from arithmetic-throughput accounting alone (a pure cycle/latency model with NO placement/coupling term) while a single-scheme-for-everything operator set shows no perplexity collapse at matched compute budget, then HE scheme selection is a raw efficiency optimization, NOT a placement singularity.
2. **No critical-distance collapse.** If forcing all nonlinear operators onto one scheme (all-CKKS *and* all-TFHE) does not each cross a distinct `d*` — i.e., both single-scheme configs sit above baseline by the same margin rather than diverging at one coupling threshold — there is no shared `d*` and the two domains share only an analogy.
3. **Placement-invariance violation.** If the magnitude of benefit from selective offload does not monotonically track *how many operators are moved in-band*, i.e., if a single operator forced in-band degrades global perplexity as much as forcing all, then there is no `B(d)` decay law to instantiate here.

**Actionable items:**

- **Can the ROSETTA level-allocation DAG be re-read as a distance-from-critical-path coordinate graph (shortest-path = maximizing min-distance for each operator), such that `d*` becomes the deepest reachable node under one scheme?** Artifact: field-reports/2026-09-22_hybrid-fhe-llm-decoding.md §3 "reframing the optimization variable". → Reframe ROSETTA's DAG mathematically as the placement law `B(d)` for the HE substrate.
- **Empirically calibrate `d*` in encrypted decode:** sweep single-scheme vs hybrid across a held-out perplexity baseline at matched compute; refute if no shared collapse distance appears (test 1 above). Artifact: wiki/research/off-critical-path-instrumentation-scaling-law.md §7 "Open question — calibrate d* empirically once library access returns". → ROSETTA decode-stage data is a candidate substrate for that calibration.
- **Positive control:** confirm the >70%-runtime nonlinear-operator partition is *not* homogeneous (test 3) by per-operator perplexity; refute if forcing one operator in-band equals forcing all, which would collapse the `B(d)` assumption entirely. Artifact: field-reports/2026-09-22_hybrid-fhe-llm-decoding.md §2 (per-operator CKKS-vs-TFHE latencies 44.1s vs 57.9s). → Establish whether per-operator coupling strength varies as the placement law predicts.

---

_Grounded-in-corpus structural unification; empirically unconfirmed. No `d*` calibration for encrypted compute is asserted — search_library (books) unavailable this cycle, so specific magnitudes remain specifications awaiting AB replication or a library-returned substrate, per anti-over-build._