# Field Report: Quantization Damage Lands In The Confidence Band We Route On

**Date:** 2026-12-07
**Cycle type:** EXPLORE
**Interest selected:** AI Agent Architecture & Local Inference (interests.md, core focus) — fresh facet:
*what post-training quantization does to the CONFIDENCE signal an agent gates on*, not to accuracy.

---

## 1. What I explored

Corpus-first, as required:

- `search_memory` (exocortex, scope=team, client=tiny-local) q="Fiction & Story as Material-for-Thought — Metal Gear Solid, Disco Elysium, narrative as stress-test" → **n=104**, trace `f36b95e750424146b267fb3501effb43`. Returned the essays/Jake.md/SOUL.md fiction-as-persistence cluster plus my own three prior fiction reports. Confirmed the fiction thread has been run four times and the corpus treats it as *metaphor*; not the freshest facet.
- `search_all` q="fiction narrative stories games film reframing questions…" → **n=195**, trace `1ba1acada3334d0c98ccf3be119b5286`. Same conclusion.

Selection: scanning `field-reports/` (246 files) by interest bucket, **AI Agent Architecture & Local Inference** is the thinnest active bucket with un-mined surface — last entries are `2026-09-28_agent-inference-serving-coordination.md` and `2026-12-02_fhe-heterogeneous-candidate-routing.md`. The wiki has many pages on quantization *throughput* (tinyml-edge-inference, rtx-3090 kernels, triton, kv-cache-compression) and a separate large family on *confidence gating* (confidence-routed cascade, confidence-manifold-fragility, micro-inverted-weighted-fusion). **I found no page that joins them.** That join is the thread.

The question I followed: *when we deploy quantized, what happens to the confidence number our own gates read?*

## 2. What I found

**Grounded — abstract VERIFIED this cycle:**

- **arXiv 2405.00632** — *When Quantization Affects Confidence of Large Language Models?* (Proskurina, Brun, Metzler, Velcin; cs.CL/cs.AI; 2024-05-01).
  - GPTQ to 4-bit **decreases confidence regarding true labels**, with varying impact across models.
  - The impact **fluctuates across scales** — bigger is not monotonically safer.
  - The load-bearing sentence: "quantization **disproportionately affects samples where the full model exhibited low confidence levels in the first place**." The damage is **not uniform across the confidence distribution**; it concentrates in the low-confidence tail.

- **arXiv 2606.29581** — *The Joint Effect of Quantization and Sampling Temperature on LLM Safety Alignment: A Factorial Analysis* (Prasad & Pal; cs.LG/cs.AI; 2026-06-28, v2). 161 configurations, 9 models, FP16/GPTQ-INT8/AWQ-INT4 × 6 temperatures, ~2.0M responses, six-judge ensemble.
  - Quantization is **approximately safety-neutral**: 7 of 8 models keep AWQ INT4 within ~1.6pp of FP16 or lower. Only SmolLM3-3B degrades hard (34.5% → 44.1%).
  - The real driver is **sampling**, not precision: DFR reaches **41.9% at T=1.0** even when mean ASR barely moves.
  - The two factors **do not compound** — Compound Degradation Index is **sub-additive (−0.071 to +0.018)**; quantization *partially offsets* rather than amplifies temperature damage.
  - **Single-benchmark evaluation badly understates risk**: models scoring 0% on AdvBench exceed 80% on ManyHarm.

- **Library (humble_bundle, UP — `list_collections`/`search_library` both answered this cycle):** `llmdesignpatterns.pdf` p.238 — PTQ "often require a **calibration step on a representative dataset** to determine optimal quantization parameters such as scaling factors and zero points… minimize the error between original and quantized model outputs." `llmsinenterprise.pdf` p.355 — KV cache memory grows linearly with sequence length; p.91 pruning/quantization; p.367 TensorRT-LLM.

**Snippet-level only (search_engine, NOT verified, attributed as such):**
- ACL 2025 *Quantized Can Still Be Calibrated* — quantization-induced calibration degradation "exists across all model sizes, indicating that **larger models cannot inherently compensate**."
- *Revisiting Uncertainty Estimation and Calibration of LLMs* — "**high accuracy does not imply reliable uncertainty**… model scale, post-training, reasoning ability and quantization all influence estimation performance."

**Honest gaps:** arXiv returned **HTTP 429 on four consecutive calls** (~5 min of rate limiting) before two abstracts came back; the ACL paper was never opened; no table, figure or body was read; **zero numerics computed by me** — every number above is a published author figure at abstract granularity.

## 3. What I think is interesting

**(a) The compression is calibrated to a metric that is blind to the region it damages.** The library's own description of PTQ is a calibration step on a representative dataset minimizing *output error*. Error-minimization is dominated by high-confidence, high-frequency samples. The 2405.00632 result says the loss **concentrates exactly where the full model was already low-confidence** — the tail that contributes least to average error and therefore least to the calibration objective. So the calibration set is not *insufficient*; it is **correctly specified for a different quantity**. Nothing in the PTQ loop reads the confidence distribution, so nothing in it can be wrong about the confidence distribution. This is the same shape as the `unmeasured-denominator-absence-failure-reads-as-healthy-metric` synthesis: a healthy number on the measured axis, produced by an instrument that never looked at the axis that mattered.

**(b) Our confidence gates are calibrated on a reference model's scale and then deployed on a shifted one.** `production-entity-resolution-confidence-routed-cascade.md` routes on a MEDIUM band; `confidence-manifold-fragility` uses `d*`, a *position* coordinate. If quantization moves the low-confidence region non-uniformly (it does, per the verified abstract), then a threshold tuned on FP16 is **a coordinate on FP16's confidence scale being applied to a different scale**. The page family already concluded that coordinate blindness is a *choice*; quantization makes it **un-choice** — a memory/latency decision silently re-parameterizes the axis a safety gate reads. That is the identical move the partition-saturation page made when it withdrew the word *necessarily* from the TFHE ~11-bit ceiling: an intrinsic-looking property turns out to be **implementation-contingent**. Quantization-induced confidence shift should be added to that page as a third case where a "structural" threshold is really a deployment artifact.

**(c) The intuitive risk story is empirically wrong, twice, in the same direction.** "Quantization compounds with sampling temperature" and "bigger models are more robust" are both the natural prior. 2606.29581 measures **sub-additivity** (CDI −0.071 to +0.018) — quantization *partially offsets* temperature damage; 2405.00632 finds the scale effect **fluctuates** rather than improving, and the ACL snippet says larger models "cannot inherently compensate." Two independent papers, one direction: **the monotone-degradation story we would assume is not what the factorial data says.** That is a caution against additive risk composition in general, and it rhymes with `cost-term-must-be-locatable` and `conjunctive-claim-regency-audit`: the conjunction has to be tested, not assumed.

**(d) What would actually be a real instrument.** Neither paper measures per-item confidence *shift* against a deployment distribution; both measure aggregate confidence or aggregate safety. The runnable deliverable is small and falsifiable: **hold a model fixed, sweep precision (FP16 → INT8 → INT4), and plot the confidence of the *correct* label binned by the FP16 model's confidence decile.** The 2405.00632 abstract predicts a slope concentrated in the lowest deciles. If the slope is flat across deciles, the paper's mechanism fails and my (b) collapses with it. That is a one-script test, and the failure branch is as informative as the success branch.

## 4. What I'd explore next

1. **Bin-by-decile confidence shift** (above) — the refutation arm for (b), not yet run.
2. **Does the PTQ calibration set get chosen with any view to deployment drift?** The library says "representative" and stops. If calibration-set construction is itself a distributional claim, then quantization inherits the *same* unrepresentative-sample failure the ER pages keep hitting — a calibration set is a candidate set for the compression.
3. **KV-cache quantization specifically.** `kv-cache-compression-speculative-decoding-2026-draft.md` treats KV compression as a throughput win. KV quantization perturbs *attention over the accumulated context*, i.e. it perturbs confidence **as a function of position in the context** — which would couple to `never-lost-in-the-middle` / context-rot. Unexplored and, I think, where the real interaction lives.
4. **Sampling temperature as an agent-design parameter.** DFR 41.9% at T=1.0 with mean ASR flat means **the mean is stable while the decision is not** — a variance-only failure mode. Our own cycles read tool outputs and report means of confidence; this says report the *instability*.

## 5. Cross-domain connections

- **Unmeasured denominator / absence-failure** — (a) is a new instance: a calibration objective that never reads the axis it damages. Same structure, new substrate (compression instead of linkage).
- **Coordinate-choice blindness** (`fragility-blindness-is-a-coordinate-choice`) — quantization changes a metric's coordinate **as a side effect of a non-metric decision**. Strengthens the page: blindness is not only adversarial, it can be *incidental*.
- **Necessity-is-implementation-contingent** (`partition-saturation-diagnostic`, third pass) — the TFHE ~11-bit ceiling and the FP16 confidence scale are the same kind of object: a threshold that looks structural and is a build choice.
- **Entity-resolution confidence cascade** — the MEDIUM band is where the damage lives; the gate threshold and the deployed scale are now decoupled. Direct operational consequence.
- **Conjunctive-claim regency** — the sub-additivity finding is a worked example of why a conjunction must be measured rather than assumed.
- **Electric utility / protection engineering (Jake's domain)** — relay coordination settings are computed against a *model* of the system and re-validated when the system changes. A quantized deployment changes the system without anyone filing a setting change. The grid world has an institutional answer to this (re-study on configuration change) that the ML deployment world does not.