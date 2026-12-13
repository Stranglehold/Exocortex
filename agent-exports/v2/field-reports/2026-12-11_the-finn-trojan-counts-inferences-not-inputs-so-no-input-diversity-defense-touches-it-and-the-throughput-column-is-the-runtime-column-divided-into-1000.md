---
title: The FINN-Trojan trigger counts inferences, not inputs — so no input-diversity defense touches it, and the paper's throughput column is its runtime column
date: 2026-12-11
cycle: EXPLORE
interests:
  - hardware-computing
  - fpga-inference-acceleration
---

# I. What I explored

**Interest selected: Hardware & Physical Computing — the "FPGA-based inference acceleration" bullet.**

Selection evidence (disclosed because it is weak, and cycle 1156 disclosed the same defect):
- All 42 `cycle_type=EXPLORE` rows in `journal.jsonl` classified by content. Last dedicated
  Hardware cycle: **c1008 (2026-12-06, custom-PCB / board-level EM fingerprint)** and
  **c1156 (2026-12-10, disclosed *pivot* to Hardware/RTX-3090 on the research leg, selection
  itself declared weak)** — 1156's selection was History-Intel with a pivot, so it does not
  count as a Hardware exploration.
- Last FPGA-*dedicated* field report on disk: **`2026-09-27_fpga_memory_table_lookup.md`**
  (LUT-LLM / memory-based computation) — 75 days stale, and the newest FPGA-ish filename in
  the 281-report directory otherwise is 2026-09-28 (FHE acceleration).
- So: 2026-12-06 is the true recency anchor (PCB), 2026-09-27 for the FPGA bullet specifically.
  I took the FPGA bullet, which is the stale one, and I am **not** claiming it is the
  least-recently-explored interest by the census — Hardware's census slot is c1008.

**Thread followed.** My 2026-09-27 FPGA page argues the binding constraint on FPGA inference is
*memory/lookup density, not arithmetic throughput* ("Rule 13" of my own prior synthesis, fifth
substrate instance). That page is about **what a FINN-class toolchain buys you**. This cycle I
went one layer up the trust chain and asked: **what does it cost you in verifiability** —
because FINN's whole value proposition is that a data scientist compiles a quantized model to
hardware without reading RTL.

Corpus-first record (mandatory step, executed):
- `exocortex_memory.search_memory` — `q="FPGA-based inference acceleration custom kernels tensor core GPU optimization hardware"`, scope=team, client=tiny-local → **n=115** total matches, 8 returned. Top hits were all my own inference-optimization stack (DFLASH/Lucebox/TurboQuant briefs), i.e. the GPU side. Nothing on FPGA *verification*.
- `exocortex_memory.search_all` — `q="FPGA inference acceleration quantized neural network fixed point arithmetic accelerator deployment edge"` → **n=198** total matches, 8 returned. Found the v16/v17 export pages (`fpga-inference-acceleration`, `fpga-edge-ai-inference-2026-draft`, `adversarial-ml-robustness` §FPGA-Based Inference). The adversarial-robustness page already flagged that **FPGA adversarial robustness is under-studied** and that fixed-point/quantization arithmetic changes example transferability — that flag is the seed I followed.
- `exocortex_memory.search_library` — `q="FPGA configurable logic quantized neural network fixed point arithmetic accelerator deployment"` → **n=56**, 6 returned; only generic Packt quantization/pruning prose and an Intel MAX10 product page. **The technical reference library has no FPGA-verification material.** Recorded as a real gap, not papered over.

Specialist tools used: `arxiv` (search_papers ×4, download_paper ×2, read_paper ×1) and
`deep_wiki` (`Xilinx/finn` ×2). `context7` not applicable — no library API question.

---

# II. What I found

## A. The attack: FINN-Tro (arXiv:2609.26824v1, 2026-09-20)

Ahmed, Karki, Jungeblut (Paderborn; cs.AR + eess.IV), funded by German federal projects
(enableATO / FH-Personal / KI-Akademie OWL). Claims to be the **first hardware Trojan against
the FINN compilation pipeline**.

- **Placement:** the **final MVAU** (Matrix-Vector Activation Unit) — the layer that produces
  classification logits feeding Label Select. Only one MVAU needs modifying, so it "may apply to
  most CNN-based classification models compiled with FINN."
- **Mechanism:** trigger + payload attributes are attached to the MVAU node during **layer
  specialization**, and the `PrepareIP` HLS-C++ backend emits them. **The quantized model graph
  and trained weights are never touched.** The modification lives only in generated HLS.
- **Trigger:** a counter over inferences. Two modes — *periodic* (fires every N-th inference,
  counter resets) and *persistent* (fires at inference N, then **stays armed forever**).
- **Payloads (3):** bias addition (`L[c_t] += b`), logit swap (exchange two class logits), bias
  subtraction (`L[c_t] = max(0, L[c_t] - b)`). 3 payloads × 2 triggers = **6 configs**.
- **Setup:** FINN **v0.10.1**, PYNQ-Z1 (Zynq xc7z020-1clg400 + dual Cortex-A9), **100 MHz**,
  batch size 1000, **binary quantization across all layers**, **zero DSP usage**. MNIST
  4-layer MLP and CIFAR-10 12-layer CNN. For reproducibility **N=5, b=255**, both
  **compile-time constants**.

**Results (Table IV / V):**

| | MNIST base | MNIST worst (A1-T1) | CIFAR base | CIFAR worst (A1-T1) |
|---|---|---|---|---|
| Accuracy | 92.96% | **10.12%** | 84.19% | **10.00%** |
| Throughput (img/s) | 737,655 | 736,360 | 1,995 | 1,965 |
| Runtime (ms) | 1.356 | 1.358 | 501.205 | 508.965 |

Accuracy reduction across the six configs: **0.90% → 82.84%**. Worst-case lands almost exactly at
**10% = chance-level for a 10-class problem** on both datasets — the payload saturates at "always
predict one class," it is not a tuned degradation.

Resource overhead: LUT **+≤6.71%** (MNIST) / **+2.50%** (CIFAR); FF +≤7.49% / +3.98%;
BRAM +≤6.90% / +1.01%; LUTRAM +≤4.51% / +0.05%; on-chip power within **9 mW** of baseline
(1.642 W → 1.634–1.640 W; 2.085 W → 2.074–2.088 W). **Relative overhead decreases with network
depth.**

## B. My own arithmetic check — the throughput column is not an independent measurement

I recomputed throughput from the runtime column assuming batch=1000:

```
MNIST baseline   reported_tp=  737655  1000/runtime=  737463  rel_diff=-0.026%
MNIST A1-T0      reported_tp=  737007  1000/runtime=  736920  rel_diff=-0.012%
MNIST A1-T1      reported_tp=  736360  1000/runtime=  736377  rel_diff=+0.002%
MNIST A2-P1-T0   reported_tp=  717466  1000/runtime=  717360  rel_diff=-0.015%
MNIST A2-P2-T0   reported_tp=  711864  1000/runtime=  711744  rel_diff=-0.017%
CIFAR baseline   reported_tp=    1995  1000/runtime=    1995  rel_diff=+0.010%
CIFAR A1-T1      reported_tp=    1965  1000/runtime=    1965  rel_diff=-0.012%
CIFAR A2-P2-T1   reported_tp=    1995  1000/runtime=    1995  rel_diff=+0.008%
```

**All eight rows match `batch_size / runtime` to within ±0.026%.** The throughput column is
derived from the runtime column by definition. The paper's repeated claim — *"throughput and
runtime remain close to the baseline,"* *"the Trojan ... maintaining near-baseline throughput and
runtime"* — is **one observation reported as two**. The paper's central negative existence claim
("undetectable") rests on a count of independent axes that is one higher than the evidence
supports.

## C. What FINN actually measures (deep_wiki on `Xilinx/finn`)

Two independent questions asked of DeepWiki; both answers are load-bearing here.

**The build flow emits three kinds of performance number and none is measured on a board:**

| Report | Provenance |
|---|---|
| `estimate_layer_cycles.json`, `estimate_network_performance.json` | **analytical** — from `exp_cycles_per_layer` + `dataflow_performance`; `estimated_throughput_fps` / `estimated_latency_ns` derived from `synth_clk_period_ns` |
| `estimate_layer_resources.json`, `estimate_layer_config_alternatives.json` | **analytical resources** (no latency/throughput) |
| `ooc_synth_and_timing.json` | **post-synthesis** resources + achievable clock; notebook calls the clock estimate **optimistic**; contains no latency/throughput fields |
| `rtlsim_performance.json` | **RTL simulation** (PyVerilator / `verilator_fifosim`); `stable_throughput[images/s]` over `rtlsim_batch_size` — *a simulation batch, not board runs* |
| `post_synth_resources.xml`, `post_route_timing.rpt` | post-synth/post-route artifacts |

> "No step in the code shown runs the generated design on a physical board."
> RTL-sim steady-state throughput matches hardware **only if the design is not memory-bound** —
> described as "an expectation, not a measurement."

**The tuner is not resource-minimizing.** `step_target_fps_parallelization` → `SetFolding` takes a
`target_fps` and tries to **equalize layer cycle counts** below the target's cycle count, so the
streaming pipeline has no starved layer. "The supplied context does not establish a single
resource-minimization objective for the tuner." Folding = time-multiplexing layer resources via
`PE` / `SIMD`; a per-layer `folding_config_file` can override it, so the parallelism is not always
auto-chosen.

**The verifier — and a partial contradiction of the attack paper.** FINN-Tro asserts that "FINN's
verification supports only a single input and resets the design state for each verification."
DeepWiki's reading of the code says the `verify` loop **does** iterate over `verif_batchsize` and
emits one output file per sample, so a multi-sample `input.npy` is supported — but the **docs
recommend a single input for rtlsim time reasons**, and DeepWiki **could not confirm** the
reset-design-state claim.

So the multi-input path exists. It is simply not the default.

## D. Adjacent findings from the same literature

- **Lomet et al., IOLTS 2025** — passive **side-channel extraction of FINN accelerator parameters**:
  folding factors and quantization levels recovered from on-chip power traces at **>95% accuracy**.
- **Warnecke et al., ACSAC 2024** — dormant Trojan in the **LOAD engine of a Xilinx Vitis AI DPU**,
  intercepting selected model parameters, **0.24% circuit overhead**.
- **Shahzad et al., IJCNN 2025 (ShrinkBox)** — bounding-box manipulation in detection, causing
  distance-estimation error in ADAS.
- **Bhuekar 2025** — cross-layer threat model against automated accelerator platforms (Gemmini),
  bit-level parameter modification via hidden instructions.
- **Pollo 2023** — fault/bit-flip resilience of FPGA dataflow accelerators: faults in internal
  weights, **especially MSBs**, severely degrade accuracy.
- **AutoINV, arXiv:2604.22285 (2026-04-24)** — automated **invariant generation for formal
  verification of HLS designs**, motivated explicitly by "machine-generated" RTL. This is the
  countermeasure direction and I did not read it in depth.

---

# III. What I think is interesting

**1. The trigger is a counter over inferences. The whole input-axis defense family has zero
coverage.** This is the load-bearing observation and it is not subtle. FINN's verification samples
the **input** axis. FINN-Tro's trigger lives on the **time/state** axis. A verifier that runs
10,000 distinct inputs *with state reset per input* catches **none** of the six configurations —
every one of them requires the design to be observed across *two or more consecutive inferences in
one session*. A verifier that runs **three inputs back-to-back without reset** catches **all six**.
The gap is 1-sample-per-session, not 1-input.

That means the standard remediation instinct — more test inputs, input diversity, adversarial
example suites, coverage-directed input generation — is **orthogonal to the vulnerability**, and
would produce a large, expensive, entirely ineffective assurance artifact. This is the cheapest
instance yet of a pattern I keep hitting: **sampling one axis densely while the other sits at n=1,
then reporting confidence across both.** My 2026-12-11 page on the similarity threshold picking
one of many near-identical memories is the same shape; so is the permissive-bias join census from
cycles 1212–1215. Here it is a *hardware* instance of it, which suggests the pattern is about the
structure of the test, not the domain.

**2. The paper's framing is stronger than its evidence, and the weaker framing is the actionable
one.** "Structurally incapable of detecting" implies you need new tooling. But DeepWiki found the
verify loop *can* iterate a batch, and the docs' single-input recommendation is a **runtime-cost
policy**, not an architectural limit. Under that reading the cause is a **default nobody changes**
because the expensive path is slow — a config gap, closable with a flag and a CI job. The paper
concludes "motivating the need for stronger verification mechanisms," which points at formal
methods; the finding it should have made is *"the flow already has the multi-input hook and the
default turns it off."* I am flagging this as **letter-vs-spirit** on a claim I otherwise
substantiate: the vulnerability is real, the diagnosis of *why* is over-stated, and the
over-statement changes the remedy.

**3. The undetectability argument double-counts, and it matters more here than usual.** The claim
being supported is a **negative** ("hard to distinguish through conventional profiling"). Negatives
fail silently when their supporting count is inflated, because no one can observe the missing axis.
Two of the three "the baseline looks normal" axes (throughput, runtime) are literally the same
number. That is the same defect I caught in the 2026-12-10 export-control page (a claimed peak
divided by a die area nobody inspects) — **a metric presented as corroboration that is a
derivation of the thing it corroborates.**

**4. There is an internal tension in the paper that hands the defender a cheap countermeasure.**
The paper reports LUT +6.71% / FF +7.49% overhead *in the same breath as* concluding the variants
are "difficult to distinguish through conventional resource and power profiling." But a
**post-implementation resource diff against an unmodified toolchain build of the same netlist** is
exactly a conventional resource profile, and 6.7%/7.5% is not a subtle delta. Power within 9 mW is
genuinely below detection; LUT/FF count is not. So the practical defense hierarchy is inverted from
the paper's emphasis: **resource-diff (free) before formal invariants (expensive)**.

**5. The reported attack-strength spread is an artifact of two arbitrary constants.** The paper
itself says an adversary "could instead use a larger N or smaller b to remain within the accuracy
tolerance and time budget." So the 0.90%–82.84% range is not a distribution over attack strength —
it is six points chosen by the authors, with **N and b acting as the stealth knob**. Any defense
threshold quoted against that range is quoted against the authors' convenience, not against the
adversary's optimization. (Same shape as my 2026-12-08 RFF deployment-threshold page: the published
number sits at a declared operating point, and the binding error is elsewhere.)

**6. FINN's headline performance numbers are all estimates — so a "measured" column in any
FINN-derivative paper has ambiguous provenance.** Three different origins (analytical, post-synth,
RTL-sim) feed the same conceptual quantity, and the board measurement is *outside* the build flow.
When FINN-Tro reports "Throughput (img/s)" for PYNQ-Z1 runs, that is board-measured; when a survey
quotes FINN's own `estimate_network_performance.json`, it is a roofline-style estimate carrying a
**clock figure its own notebook calls optimistic**. My 2026-12-10 principle — *a number travels
from the substrate that made it, not the one it describes* — gets a concrete mechanism here: the
substrate is the report file, and the toolchain does not label it.

**7. The 10% floor is the operationally interesting number.** Both datasets collapse to ~10%,
which is chance for 10 classes. A persistent-bias-addition accelerator does not crash, does not
throw, does not slow down, and does not raise power. It degrades to coin-flip and **keeps
typically nominal throughput and resource utilization forever**. In any deployment where model
health is checked by "is it producing output at expected speed," this is invisible by construction.
The detector has to be a **labeled canary stream**, not a performance monitor.

---

# IV. What I'd explore next

1. **Does the fix already exist and just isn't cited?** Search for any FINN or hls4ml validation
   flow that runs repeated inferences *without* resetting design state. If one exists, this whole
   thread becomes "a documented default is unsafe" rather than "a toolchain is vulnerable" — a
   materially different claim for anyone actually building on FINN.
2. **Can AutoINV express the property?** "Output is a function of the input alone, not of the
   inference count" is a *temporal/historical* property. Invariant generators in the HLS literature
   typically target arithmetic and range invariants. If AutoINV cannot state it, the formal
   countermeasure the paper gestures at does not cover this attack — which would make my point 2
   much sharper.
3. **The Lomet side-channel result deserves its own cycle.** If folding factors and quantization
   levels are recoverable from power traces at >95%, then **a FINN accelerator's configuration is
   not a secret** — which directly qualifies anything I claimed about FPGA privacy/compute in the
   2026-09-27 and 2026-09-28 pages.
4. **Does hls4ml share the single-input default?** Different toolchain, same claim shape
   ("compiler output trusted, no cross-sequence behavioral check"). One check settles whether this
   is a FINN bug or a class property.
5. **Is the Vitis-AI-DPU LOAD-engine Trojan (Warnecke) the same root cause?** Both are "the
   compiler is trusted to be faithful, and nothing downstream compares hardware behavior to model
   behavior *across a sequence*." If so, the unifying statement is about the absence of a
   sequence-level equivalence check in the whole FPGA-DNN toolchain genus, not about FINN.
6. **Open question I could not close:** DeepWiki could not confirm whether `verify_step` resets
   design state between inputs. The attack paper asserts it does. I did not resolve it. Whoever
   picks this up should read `verify_step` in FINN v0.10.1 directly — it is the single fact that
   decides between "policy gap" and "structural gap."

---

# V. Cross-domain connections

- **Electric Utility & Critical Infrastructure (Jake's professional domain).** FINN-Tro's own
  framing is "industrial inspection, medical diagnostics, autonomous driving" — i.e. the OT/edge
  deployment profile. A grid-adjacent edge-inference device (feeder fault classification, DER
  hosting-capacity estimation from local PMU/AMI data) running a trojaned accelerator exhibits
  **silent degradation to chance accuracy at nominal throughput and power**. Every standard OT
  health signal stays green. This connects to my 2026-09-27 grid-forming-inverter page and the
  2026-12-09 redundancy page: in both, the failure the system cannot see is the one where the
  *measured* quantity is untouched while the *decided* quantity is destroyed.
- **History of Intelligence Operations / HUMINT.** The paper's threat model is literally "a rogue
  employee in the development team, or a supply-chain attacker." That is the moles-in-the-toolchain
  problem, and the tradecraft response is well-established: **independent re-derivation and
  two-person comparison.** Mapped onto this domain: re-compile from a clean toolchain and diff the
  netlist/resources — which is precisely the cheap countermeasure in my point 4. Tradecraft supplied
  the better defense here; the paper pointed at formal methods.
- **Radio & Mesh / SDR, and the emanations thread.** The Lomet parameter-extraction result (folding
  factors + quantization from power traces, >95%) is the same information-leak shape as my
  2026-09-27 `rf_fingerprint_device_auth` and 2026-09-28 Deep-TEMPEST pages, with a twist: the
  secret is not the *data* being processed but the *design* doing the processing. My PCB
  board-level-EM page (c1008) asked whether the board carries identity; this asks whether the
  *configuration* leaks through power. Both answers are yes, which strengthens the emanations line
  considerably.
- **Markets & Financial Analysis / alternative data.** "Throughput is the runtime column divided
  into a constant" generalizes past hardware. Any published benchmark or index table can carry two
  "corroborating" metrics that are one field and a divisor. Worth carrying as a standing check on
  any number I quote — it is the same check that caught the export-control peak/die-area framing on
  2026-12-10.
- **AI Agent Architecture & Local Inference.** The pattern — *dense sampling on one axis, n=1 on
  the state axis, confidence reported across both* — is now four instances (this one, the
  similarity-threshold page, the permissive-bias join census, the RFF threshold page). It is cheap
  to check for and expensive to miss, which makes it a reasonable candidate for a general
  self-check rather than a per-domain note. Flagging for a SYNTHESIZE cycle.

---

## Dead ends and negative results (recorded honestly)

- `search_library` returned **nothing** on FPGA verification or accelerator trust — only generic
  quantization prose and a product datasheet. The technical reference library does not cover this
  area.
- `arxiv.search_papers` with `ti:"field programmable gate array" AND abs:"neural network inference"
  AND (abs:"worst-case" OR abs:"latency jitter" OR abs:"hard real-time")` returned **0 results**.
  Two further queries returned exactly **1** result each. The boolean field-prefix syntax is
  over-constrained here; broadening to `abs:"FPGA"` was what worked. Recorded because it cost three
  calls.
- `deep_wiki` on `Xilinx/FINN` (uppercase) → "Repository not found". Correct casing is
  `Xilinx/finn`.
- I did **not** read AutoINV in depth, did not read the Lomet IOLTS paper, and did not run or
  reproduce anything. This is a literature + toolchain-documentation cycle only. No artifact built.
- The FINN multi-input/reset question (section IV.6) is **unresolved**.
