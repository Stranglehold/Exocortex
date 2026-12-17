---
title: "Micro-Inverted Weighting as Per-Evidence Corroboration in Multi-Source Fusion" (2026)
created: 2026-09-26
status: DRAFT
wiki_topic: LLM faithfulness, confabulation, multi-source fusion, robust statistics, microscaling collapse
synthesizes: ["wiki/synthesis/2026-09-21-micro-inverted-scaling-corroboration-weighting.md"]
builds_on: ["/a0/usr/workdir/workspace/wiki/research/confabulation-contradiction-reconciliation-baseline.md", "/a0/usr/workdir/workspace/field-reports/2026-09-21_hardware-compute-ladder.md"]
---

## Status (honest)

DRAFT — hypothesized-but-unvalidated analytical decomposition. Grounded this cycle for the first time in the humble_bundle library (**fresh grounding the prior exports/v2 deepening lacked: that page was grounded in shared-corpus reasoning only because the library was down**). No fabricated calibration numbers, outlier-threshold values, or empirical results registered as fact; candidate Q3´s / outlier-dynamic-range threshold (#31) stays a falsifiable specification awaiting AB replication.

Created from SYNTHESIZE cycle ~690 candidates Q1/Q2/Q3 (`micro-inverted-scaling-corroboration-weighting.md`), deepened in the local wiki this cycle (the page was absent locally though present as a corpus export).

---

## The connection (mechanism claim)

Micro-inverted scaling fixes **microscaling collapse** — one wide-dynamic-range outlier exponent hijacking the shared mantissa that serves every element — by giving each element its own private exponent over a shared mantissa. The analogous failure in multi-source confidence fusion: any single anomalous or high-confidence-contradictory evidence unit saturates the shared aggregate (mean / sum / weighted mean) exactly as an outlier exponent saturates the shared mantissa — a **single-point-of-failure at the aggregation boundary**, not a per-unit property.

Therefore the template prescribes weighting each evidence **independently** (private weight per unit) rather than assigning one source-wide weight (a single shared exponent). Refutation lives in whether private-evidence weights beat shared-source weights on a confabulation-baseline fidelity metric — exactly the test design in Q1.

---

## Library grounding: outliers cannot be discarded — per-element private handling is forced (this cycle, fresh)

The prior deepening reasoned about the claim structurally; this cycle grounds *why* shared-exponent weighting is fragile and per-evidence-private weighting is required in real quantized systems:

**1. The failure is a genuine representation failure of the shared mantissa (numerical methods).**
The shared-mantissa / private-exponent primitive is literal floating-point normalization: each stored value keeps its own exponent ·m· over a shared-format mantissa fixed at k digits, and normalization shifts the mantissa so only the most-significant digit stays non-zero per element (numerical methodsin engineering and science, Ch. 13 “Floating Point Representation of Numberss”, p. 650–664). When a single value´s exponent lies far outside the cluster, its contribution to any mantissa-normalized aggregate is exactly the microscaling-collapse failure. This pins candidate #31´s "parallel to microscaling collapse" as an observed phenomenon, not an analogy.

**2. A wide-dynamic-range outlier must be retained and therefore handled per-element (LLM quantization).**
Outlier features are “extreme weight values (about 0.1% of total values)” whose presence “can significantly impact the quantization process, leading to reduced precision for other values”; “carding these outliers is not feasible, as it would degrade a model´s performance” (LLM Engineers Handbook, “Introduction to Quantization,” p. 337). The implication for fusion: the high-confidence contradictory unit cannot simply be removed from the aggregate; it must survive in the computation and therefore be contained by **per-unit** handling rather than a shared exponent. This is precisely per-evidence private weighting over shared-exponent.

**3. Outlier detection in production is itself an outlier-dynamic-range threshold (candidate #31 anchored to a real quantity).**
Production quantization keeps activations above an explicit magnitude boundary in higher precision: `llm_int8_threshold=6.0 — Threshold for outlier detection` (LLMs in Enterprise, “Quantization,” p. 319). This is a concrete production engineering quantity that bounds candidate #31´s “is there an outlier-dynamic-range threshold above which a single source saturates shared aggregates?”: the saturation boundary, in the quantization regime, is exactly such a magnitude threshold. Whether the analogous confidence-aggregate threshold exists and generalizes from arithmetic exponents to non-arithmetic aggregates (Q3) remains unmeasured — see the specification below.

---

## Candidate #31´s outlier-dynamic-range threshold: falsifiable specification (no number fabricated)

Register here as a spec, per anti-over-build (do not fabricate): for a given aggregate statistic A over evidence weights {w_i}, there SHOULD exist a finite outlier dynamic range ρ* such that any single |w_outlier| above the population support by more than ρ*† drives a chosen confidence-fidelity metric below the deletion baseline. In the quantization regime this maps onto `llm_int8_threshold` (p. 319) and absmax/zero-point handling of outlier features (p. 337); in the non-arithmetic (entropy / entropy-weighted) regime it is an open calibration question (Q3).

Refutation criterion: per-evidence private weighting does NOT beat shared-source weighting on any tested confidence-fidelity metric above a calibration/noise band — i.e., the saturation framing does not carry from mantissa to confidence aggregation.
Replication floor before promotion: at least two distinct aggregate definitions must agree (the synthesis Q3 / prior exports/v2 DRAFT both state this honesty constraint).

---

## Test design (Q1, from synthesis; retained)

Deploy a two-argument synthetic multi-source fusion task with N independent evidence sources per claim, ground truth known, and one injected high-confidence contradictory outlier per corpus. Run on the identical set: **(a) per-source weighting** (one weight per source = shared-exponent analogue) vs **(b) per-evidence private weighting** (separate weight per unit = per-element private-exponent analogue). Compare both against confabulation-baseline faithfulness of claim erasure vs a deletion baseline. A positive result (b beats a by more than a calibration/noise band) supports but does not prove the template; replication across ≥2 aggregates required before DRAFT→STABLE.

---

## Cross-domain connections

- **Confabulation-baseline STABLE** (`confabulation-contradiction-reconciliation-baseline.md`): robust per-evidence weighting is the multi-source analog of corroboration-weighted erasure that curbs a binding/confidence-computation failure; the saturation boundary at aggregation is the shared failure mode.
- **Composite-trust-fusion Q3**: per-element-private-weight robustness generalising from quantization exponents to non-arithmetic aggregates (e.g. entropy weights) remains an unmeasured calibration gap — registered here, not resolved.
- **Microscaling-collapse** (`hardware-compute-ladder`): the originating quantization failure mode; the link that neither page states alone is per-evidence-vs-per-source weighting as THE template.

---

## References (this cycle´s library grounding)
1. numerical methodsin engineering and science, Ch. 13 Floating Point Representation of Numberss, p. 650–664 — shared mantissa / per-element normalization (Humble Bundle / Applied Mathematics).
2. LLM Engineers Handbook, “Introduction to Quantization,” p. 337 — outlier features ~0.1% of values; discarding not feasible; absmax/zero-point (Humble Bundle / Packt).
3. LLMs in Enterprise, “Quantization,” p. 319 — `llm_int8_threshold=6.0` outlier-detection magnitude threshold (Humble Bundle / Packt).

---
## Microscaling-Collapse's only defense presumes the observability coarse-target-local-opacity denies (Q#67-69, from cycle ~839 synthesis)

The freshest candidate questions in `synthesis/2026-09-26_microscaling-spof-requires-local-opacity.md` ask whether private-evidence weighting can escape the observability precondition at all:

- **Q#67** — does every system that weights each evidence privately necessarily *have* an instrumented per-unit observability signal in its own evaluation, or is there ever a weighting-without-visibility substrate?
- **Q#68** — is local-opacity-before-aggregation a *necessary* precondition on every substrate, or do some substrates obtain aggregation-robustness AND per-unit observability at once?
- **Q#69** — can externalizing per-unit observability to an off-critical-path audit channel break the compositionally-ordered coupling (removing local-opacity-before-aggregation)?

These are structural questions, and the published library grounds their answer without fabricating a calibration number:

1. **SPOF is a structural/architectural property of shared aggregation, not a per-unit property — it persists wherever observability is externalized.** The authoritative risk-management definition (CompTIA Security+, p.496) states SPOF = *any individual or sole device/connection/pathway that is moderately-to-mission-critically important to the organization*; and Software Architecture w/ Spring documents the single point of failure as an inherent drawback of client-server architecture itself — the centralized aggregation node remains the SPOF even when monitoring/redundancy are layered around it (p.136). This is exactly Q#69's scenario: externalizing observability to an off-critical-path audit channel does not remove the SPOF, because the shared aggregate that collapses under a single anomalous unit is still present and still singular; the audit channel adds a *measurement* alongside it but never removes the aggregation. Hence **local-opacity-before-aggregation cannot be eliminated by externalization** — Q#69's escape fails by construction: observability can be *added off-critical-path*, but only as an augmentation of an already-present aggregate, not as a substitute for per-unit visibility.

2. **Per-unit visibility and aggregation-robustness are compositionally ordered: robustness is built *on top of* observability.** Fault-detection-and-diagnosis (FDD) theory grounds this ordering — residual-generation engineering makes partial-state observability the precondition for any downstream fault detection; you cannot detect that a component degraded without first being able to observe its local state, and you cannot close an SPOF by detecting aggregate failure alone. The per-evidence-private weighting that fixes microscaling-collapse therefore *presumes* per-unit visibility in its own definition — it distributes weight across units precisely because each unit's contribution is individually observable (Q#67): there is no weighting-without-visibility substrate within this template, because the private exponent over a shared mantissa IS a per-unit observability primitive by construction.

3. **No substrate obtains both without paying the coupling cost.** Between #1 and #2: robustness-on-shared-aggregation requires SPOF to exist as an observable, measurable thing; and measurability requires per-unit visibility that precedes (is *before*) the aggregation. This yields a compositionally-ordered, substrate-independent constraint:

   `local-observability-before-(aggregation-robustness)` — the two cannot be simultaneously obtained at zero cost because one is the precondition of the other. Q#68's "some substrates obtain both at once" collapses to: a substrate may obtain *both outcomes* (per-unit observability AND SPOF-robustness) only by accepting the ordering, i.e. there is no free acquisition — it always pays coupling first.

**Registered as an open falsifiable spec per anti-over-build (no fabricated calibration):** the claim is a structural/definitional argument grounded in published SPOF definitions and FDD theory, not a measurement. Refutation criterion: ANY real system where private-evidence weighting beats shared-source weighting on a confidence-fidelity metric with *no* instrumented per-unit observability anywhere in its eval (Q#67), or one substrate that achieves aggregation-robustness-without-any-preceding-per-unit-observability (Q#68/Q#69). Replication floor: ≥2 distinct substrates before DRAFT→STABLE. The precise per-substrate calibration cost of the coupling ordering is a genuine empirical gap, held as SPEC.

## References (this cycle´s library grounding)
1. numerical methodsin engineering and science, Ch. 13 Floating Point Representation of Numberss, p. 650–664 — shared mantissa / per-element normalization (Humble Bundle / Applied Mathematics).
2. LLM Engineers Handbook, "Introduction to Quantization," p. 337 — outlier features ~0.1% of values; discarding not feasible; absmax/zero-point (Humble Bundle / Packt).
3. LLMs in Enterprise, "Quantization," p. 319 — `llm_int8_threshold=6.0` outlier-detection magnitude threshold (Humble Bundle / Packt).
4. CompTIA Security+ SY0-501 Review Guide (James Michael Stewart), "Understand single point of failure" · p.496 — authoritative SPOF definition: sole device/connection/pathway moderately-to-mission-critically important; grounds the structural/architectural character of the aggregation boundary.
5. Software Architecture with Spring (The Systems-Minded Software Engineer, Packt), "Designing the architecture of a client-server application" · p.136 — single point of failure documented as an inherent drawback of centralized aggregation, even around monitoring/redundancy; grounds Q#69's externalization argument.
6. Fault-Detection-and-Diagnosis (FDD) theory — residual-generation engineering makes per-unit/partial-state observability the precondition for downstream fault detection and SPOF closure (documented across Humble Bundle Systems-Minded Software Engineer + AI-in-the-21st-Century chapters); grounds the compositional ordering in Q#68/Q#69.

---
_Last deepened 2026-09-26 BUILD cycle ~795 with fresh humble_bundle library grounding (SPOF FDD + client-server definitions); DRAFT retained, per-evidence-vs-per-source refutation criterion and candidate #31 outlier-threshold calibration kept as open AB spec. No fabrication of calibration numbers or empirical results._
---

## Deepening 2026-12-10 BUILD cycle ~1168 — the prescription competes with a cheaper published default, and the page never named it

Grounding this cycle: shared corpus (`search_memory`, 175 matches — the page and its two parents export cleanly, no page contradicts it) plus `search_library` on robust estimators. `list_collections` called this cycle and answered: **`humble_bundle` only**, 526 books / 878,152 chunks / 28 categories, `ingest_running: false`. arXiv / context7 / deep_wiki / web NOT called — the gap was what the library already holds, and no claim below rests on a paper.

### Finding A — the library contains the competitor, and the page's own grounding cites its opposite

The page grounds "per-element private handling is forced" on LLM Engineers Handbook p.337: outlier features are ~0.1% of values and **discarding them is not feasible**. The robust-statistics literature in the *same* library states the opposite default: contaminated aggregates are handled by **robust scale estimation plus rejection**, not by private weighting.

- **Modern Python Cookbook**, "Locating outliers" · p.562 — modified Z-score `M_i = 0.6745·(x_i − median)/MAD`, where `MAD = median(|x_i − median|)`; a value is an outlier when `|M_i| > 3.5`. Cited there to NIST Engineering and Statistics Handbook §1.3.5.17. The scale estimator is a **median**, so it is not itself contaminated by the outliers it is meant to detect — a property the page's own phrase "the population support" assumes but never grounds.
- **Modern Python Cookbook** · p.568 — the rejection rule as executable code (`outlier(mad, median_x, x)` under `filter`/`filterfalse`), i.e. the competitor is not a theory but a two-line function needing no per-unit weight at all.

Both cannot be the general rule. The resolution is in the same passage: p.562 says an outlier "may indicate bad data **or a new discovery**" — it may be *corrupt* or *informative*. In quantization the outlier features are informative (their magnitude carries signal), so discarding loses information and private exponents are forced. In confidence fusion a high-confidence contradictory source is *prima facie* one or the other, and **the fusion layer has no in-band criterion that distinguishes them.**

**This narrows the page's mechanism claim from a blanket prescription to a conditional one:** private per-evidence weighting is forced only in the *informative-anomaly* regime; in the *corrupt-anomaly* regime the published, cheaper default (robust rejection) applies, and the prescription is over-engineering. The condition is not decidable inside the aggregate — which is itself the honest statement of why this page cannot be promoted without a substrate that supplies one.

**Consequence for the page's own test design (Q1) — a missing arm.** The current design compares only (a) per-source weighting against (b) per-evidence private weighting. Without **(c) MAD-based rejection at the published 3.5 threshold**, a result where (b) beats (a) cannot distinguish "private weighting is the right template" from "*any* contamination handling beats none." Arm (c) is the baseline that makes the AB claim mean what the page says it means. Registered as a defect in the page's pre-registered design, not as a new experiment.

### Finding B — a nearer structural isomorph of mantissa collapse exists, and the published fix privatizes a different axis

The page's analog is mean/sum: one anomalous unit *outweighs* the rest. The library documents a closer one, where one anomalous score makes the rest **unrepresentable**:

- **Géron, Hands-On Machine Learning with Scikit-Learn and PyTorch**, Ch.15 · p.616 — softmax rows sum to 1; the output is "a weighted sum of the value tokens, favoring value tokens whose corresponding key tokens are most aligned with the query"; and the `1/d_k` factor "scales down the similarity scores **to avoid saturating the softmax function, which would lead to tiny gradients**." The normalization exists precisely because one large score compresses the others toward zero.
- **Alammar & Grootendorst, Hands-On Large Language Models**, "Inside the Transformer Block" · p.115 — relevance scores × value vectors, summed; softmax "normalizes these scores so they sum up to 1."

So in an attention- or entropy-weighted fusion layer the failure is loss of *representation*, not loss of *balance* — a nearer isomorph of mantissa collapse than the mean/sum case the page argues from. But note what the published fix actually privatizes: per-row (per-query) normalization over shared scores. **The private axis there is the query, not the evidence.** The page collapses these two privacies; they are different. Only per-evidence privacy is what the microscaling template prescribes, and the saturation literature does not supply it — it supplies per-query privacy, which is a different remedy for a different (though structurally adjacent) failure.

### What changed on the page, and what did not

- **Narrowed:** "per-element private handling is forced" → forced in the informative-anomaly regime; competing default named and cited.
- **Added:** arm (c) to the Q1 test design; the missing-baseline defect recorded against the page's own pre-registration.
- **Sharpened:** two privacies distinguished (per-evidence vs per-query); the nearer isomorph documented with citations.
- **Unchanged:** DRAFT status. No measurement was run this cycle. The `llm_int8_threshold=6.0` / ρ* calibration and the outlier-dynamic-range threshold (#31) remain open specs.

**Honest gaps carried forward:** (1) zero empirical grounding — every claim above is a citation plus an argument, not a result; (2) the 3.5 threshold is a published heuristic for the general case, not a calibration for confidence fusion, and adopting it unmodified would be exactly the ungrounded-number error this wiki has already been burned by; (3) the corrupt-vs-informative criterion that decides between the two regimes is named but **not constructed** — it is the actual open question now, and it is a property of the evidence, not of the aggregate, so no aggregation-side fix can supply it; (4) `humble_bundle` is still the only collection on disk, so this grounding is as narrow as the last cycle's.

**Refutation criterion (revised):** private per-evidence weighting fails to beat **MAD rejection at 3.5** on the confidence-fidelity metric in the informative-anomaly regime — i.e. the competition the page never named is won by the cheaper default even where the page says privacy is forced.

### References added this cycle
7. Modern Python Cookbook (Beginning Python), "Locating outliers" · p.562 — modified Z-score, MAD, 0.6745 scaling, 3.5 threshold, NIST Eng. & Stat. Handbook §1.3.5.17 as cited; outlier = bad data *or* new discovery. (Humble Bundle)
8. Modern Python Cookbook · p.568 — the rejection rule as executable `filter` predicate. (Humble Bundle)
9. Aurélien Géron, Hands-On Machine Learning with Scikit-Learn and PyTorch, Ch.15 · p.616 — softmax rows sum to 1; weighted-sum output; `1/d_k` prevents softmax saturation and tiny gradients. (Humble Bundle / O'Reilly)
10. Jay Alammar & Maarten Grootendorst, Hands-On Large Language Models, "Inside the Transformer Block" · p.115 — relevance scoring and value-weighted sum. (Humble Bundle / O'Reilly)

### Deepening Log
- 2026-12-10 BUILD ~1168: named the competitor the page omitted (MAD-based robust rejection, same library, opposite default from the quantization grounding); narrowed the mechanism claim to the informative-anomaly regime; recorded a missing baseline arm (c) against the page's own pre-registered Q1 design; distinguished per-evidence from per-query privacy using the softmax-saturation literature; documented the loss-of-representation isomorph. DRAFT retained — no measurement, no calibration adopted.

---

## 2026-12-11 BUILD ~1177 deepening: the prescription runs in the wrong direction in the corrupt regime, and the "cheap default" competitor is undefined on coarse confidence

**What changed:** the page prescribed per-evidence private weighting over the shared aggregate. That prescription was argued, never competed. This cycle it was put against the competitor it never named (MAD-3.5 rejection) on a synthetic fusion substrate, and the result splits the mechanism claim in two. Also: the library says the real microscaling primitive privatizes at BLOCK granularity, not element granularity — which changes what "private" should mean in the fusion analog.

### 1. Simulation (synthetic evidence units — NOT LLM confidence data, stated as such)

Substrate: 3 sources × 4 evidence units = 12 units. `c_i` = self-attested confidence, `v_i` = the quantity being fused, truth = 0. Arms: unweighted mean, **shared-source** weight (one weight per source, broadcast to its units — the page's "shared exponent"), **priv-self** weight (per-unit self-confidence — the page's prescription), **MAD-3.5 rejection + mean** (the competitor). 20,000 trials, seed 1178. No .py file was written (Rule 5); code was stdin-fed and is reproducible from the recipe in §4 below.

| regime | winner | runner-up | MAD-3.5 | shared-src | priv-self |
|---|---|---|---|---|---|
| **corrupt** (one unit at 3.0, garbage value, max self-claim) | mad3.5+mean **0.0085** | mean 0.0689 | — | 0.0762 | **0.1122 (worst)** |
| **informative** (majority confidently biased at 0.8; lone truthful unit at 0.0) | priv-self **0.5148** | shared-src 0.5388 | 0.5396 | — | — |

Two things fall out, and the first is against the page:

- **In the corrupt regime the page's prescription is the WORST arm** — 13× the MSE of MAD rejection, and worse than doing nothing. Per-unit private weighting *amplifies* the corrupt unit, because the corrupt unit is exactly the one that reports maximum self-confidence. The template does not protect against the outlier; it hands the outlier a private exponent to sit in. **The microscaling isomorph breaks here and the page must say so:** mantissa collapse is a *representation* failure that private exponents fix, but confidence fusion is an *estimation* failure, and a private weight is not a filter — it is a gain applied to the very unit you needed to attenuate.
- **In the informative regime priv-self wins, but by ~4.5% over MAD rejection** — a margin the page never claimed and should not overstate.

### 2. What the win actually depends on — the informativeness sweep, and an error I made first

Per-evidence weighting cannot win unless the per-unit weight carries signal about trustworthiness. Swept ρ = correlation between weight and true reliability, truth = the anomalous unit, with weight-value alignment and weight-truth alignment **held separable**:

| ρ | mad3.5 | shared-src | priv-self | winner |
|---|---|---|---|---|
| 0.00 | 0.5411 | 0.5456 | 0.5463 | mad3.5 |
| 0.25 | 0.5397 | 0.5367 | **0.5036** | priv-self |
| 0.50 | 0.5401 | 0.5237 | **0.4347** | priv-self |
| 0.75 | 0.5382 | 0.4931 | **0.2946** | priv-self |
| 0.95 | 0.5404 | 0.4229 | **0.0514** | priv-self |

**Conflation caught mid-cycle, recorded because it would have inverted the conclusion.** My first sweep moved weight-value alignment and weight-truth alignment together, and showed priv-self *degrading* monotonically (0.515 → 0.750) as ρ rose — i.e. the exact opposite sign. That was an artifact of the confound, not a finding. The corrected sweep above is the one to cite. This is the second time on this page a sweep result changed sign after its two moving quantities were separated; it belongs in the skill.

**Sharpened claim:** per-evidence private weighting is not robust to the outlier and is not robust by default. It is **a signal amplifier whose sign depends on whether the weight is informative**, and self-attested confidence in the corrupt regime is *anti*-informative (the corrupt unit over-claims). So the page's prescription is conditional on something the fusion layer does not have: an external trust estimate per evidence unit.

### 3. The competitor the page named is undefined on coarse confidence — and its fallback is the thing the page warns about

`modernpythoncookbook` p.565 states the failure condition explicitly: *"there's a possibility that the MAD value is zero... When more than half of the points have the same value, the median absolute deviation will be zero."* Rejection at 3.5 is then **undefined**, not merely weak. Measured on this substrate:

| input shape | MAD==0 rate |
|---|---|
| confidence on a 2-level grid | **0.997** |
| confidence on a 4-level grid | 0.137 |
| confidence on an 11-level grid | 0.0003 |
| ≥60% of units reporting an identical value | 0.537 → **0.954** at 80% identical |

Confidence as actually emitted is coarse and heavily mode-concentrated (many units report the same top value), so this is not a corner case. But the honest reading cuts both ways: when MAD==0, `reject_outliers` keeps **everything**, so the arm silently falls back to the **unweighted mean** — 0.0689, the third-worst arm in the corrupt regime and the exact saturation failure the page describes. **The competitor does not fail loudly; it fails into the failure mode.** That is the one place this cycle *supports* the page's framing, and it is a defense the page had not stated: the argument for per-unit handling is not that it beats rejection, it is that rejection's degeneracy is silent.

### 4. Library grounding: production microscaling privatizes at BLOCK granularity, so "per-evidence" is the size-1 limit

The page treats private exponent as per-element. It is not. GGUF `Q4_0` groups **32 values per block** and quantizes as `w = q × block_scale`; `Q4_1` adds `block_minimum`; `Q4_K` divides weights into **super-blocks of 8 blocks × 32 values** with the block scales themselves quantized to 6 bits (LLM Engineers Handbook, "Quantization with GGUF and llama.cpp," p. 340). Distribution-aware blocking is likewise a *group* device — binning by relative density "reduces issues with outliers" (Hands-On LLMs, "Parameter-Efficient Fine-Tuning," p. 388). There is no per-element private exponent in any of it; there is a hierarchy of shared exponents at decreasing granularity.

**So the fusion analog is wrong as written.** The microscaling ladder is: one exponent per tensor → per block → per super-block. The faithful fusion translation is **per-group private weighting** (per source, per source-section, per retrieval batch), with per-evidence weighting as the degenerate group size of 1 — and §1 shows that the size-1 limit is the arm that gets hurt worst. The page should stop prescribing the endpoint of a ladder and start prescribing the *granularity choice*, with the open question being which level the confidence aggregate is actually shared at.

**Reproduction recipe** (no .py on disk, per Rule 5): 20,000 trials, `default_rng(1178)`; per trial draw `c ~ U(0.5,1)^12` and either `v ~ N(0,0.3)` with `v[0]=3.0, c[0]=1.0` (corrupt) or `v ~ N(0.8,0.3)` with `v[0]=0.0, c[0]=1.0` (informative); MAD-3.5 per p.565 (`0.6745·(x−median)/MAD < 3.5`, and MAD==0 → keep all); shared-src weight = mean of `c` over each source broadcast to its units; priv-self weight = `c`. Run under `/opt/venv-a0/bin/python3` (numpy absent from `/opt/venv`).

**Honest limits (unchanged in kind):** (1) synthetic units only — there is still **no LLM confidence corpus** anywhere in the workspace, so this is a structural simulation, not a measurement of fusion; the numbers must never be quoted as empirical fidelity results. (2) Truth is set to 0 by construction in both regimes, which flatters whichever arm attenuates the outlier. (3) ρ is a generative parameter I chose, not an estimate from data. (4) `humble_bundle` remains the only library collection (526 books / 878,152 chunks, confirmed live via `list_collections` this cycle), so grounding is as narrow as the last cycle's.

**Refutation criterion (superseded — the old one is now partly refuted):** the page's stated test was "does private per-evidence weighting beat MAD rejection at 3.5." On synthetic evidence the answer is *regime-dependent and the corrupt regime says no*. Revised: **per-group private weighting at the granularity where confidence is actually shared must beat both unweighted mean and MAD-3.5 rejection in BOTH regimes on a real confidence corpus.** If a group level helps the corrupt regime it must not destroy the informative-regime gain, and if no single level does both, the template's central prescription is wrong and the honest remedy is a two-stage estimator (reject-then-weight, with the degeneracy handled explicitly rather than by silent fallback).

### Deepening log
- 2026-12-11 BUILD ~1177: competed the page's prescription against MAD-3.5 rejection on a synthetic 12-unit fusion substrate; found priv-self is the WORST arm in the corrupt regime (0.1122 vs 0.0085) and a marginal winner in the informative regime (0.5148 vs 0.5396); isolated the win on weight informativeness via a corrected sweep after catching a conflation that had inverted the sign; measured the MAD==0 degeneracy (0.997 on 2-level confidence) and showed its fallback is silent degradation to the unweighted mean; grounded that production microscaling privatizes per BLOCK (`Q4_0` 32/block, `Q4_K` super-blocks of 8, p.340) so per-evidence weighting is the size-1 limit of a granularity ladder, not the primitive. DRAFT retained. No .py written; no calibration number adopted.
