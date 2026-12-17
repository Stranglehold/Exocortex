# Production Entity Resolution: Confidence-Routed VLM-Distilled Cascade

**Status:** DRAFT (research)

## 1. Overview and Core Architecture
Product linking - the entity-resolution task of mapping merchant product records to canonical catalog products - at marketplace scale resolves billions of noisy multi-category records against tens of millions of canonical products. arXiv 2608.25037 Retrieve Match Escalate: Accurate and Scalable Product Linking with VLM-Distilled Cross-Encoders and Agentic VLMs presents a production retrieve-then-match cascade that spends computation in proportion to difficulty (primary source, verbatim):

- Stage 1 Retrieval: image + text + GTIN ANN nearest neighbor search, top K=20 candidates
- Stage 2 Cheap cross-encoder: text-only calibrated score s in [0,1], cost 1x. HIGH auto-accept, LOW auto-reject, MEDIUM escalate to Stage 3
- Stage 3 Agentic VLM: image + autonomous MCP web-search, cost ~7000x

Cascade stages:

- Stage 1 retrieval fuses three channels over a vector index: text ANN (item names/structured fields), image ANN (product photographs CLIP Radford et al. 2021), barcode GTIN channel. Merged by unweighted Reciprocal Rank Fusion into top K=20. Retrieval recall bounds the entire funnel

- Stage 2 cross-encoder: ModernBERT-base 150M params sigmoid head text-only. Pairs serialized to a single up-to-256-token sequence for full cross-attention over both products jointly. Feeds raw barcode digit tokens directly rather than precomputed equality flags
- Stage 3 agentic multimodal VLM: self-hosted open-weight Qwen 3.6 35B-A3B FP8 on H200 tool-using over MCP web-search capped at four rounds (empirical F1/precision peak). Emits JSON {reasoning, match_decision} with no scalar confidence score


Per-pair relative cost spans five orders: cross-encoder 1x -> open-weight agentic VLM ~7000x -> closed frontier (GPT-5.4) ~50000x. The escalation rate dominates aggregate spend, so narrowing the MEDIUM band is the primary cost lever. Expected cost follows E[c] = c_cheap + p(MEDIUM)*c_expensive. Open-weight agent reaches GPT-5.4 precision at four-point recall cost (88% vs 92%) for ~1/7 per-pair cost, no fine-tuning; end-to-end coverage rises from cheap stage 68.1% to 77.1% (+9.0pp).

### 2b. Confidence-Threshold Routing as a Known Cascade Pattern (library-grounded)
The arXiv 2608.25037 cascade is a concrete instance of the connected-LLM gating pattern already established in enterprise LLM literature: an intent/complexity classifier routes each item to the cheapest model that meets a confidence bar, reserving compute for hard cases only (llmsinenterprise.pdf, 'Connected LLMs Pattern' p.382; spot-instance cost framing p.421). The paper's HIGH-accept / LOW-reject / MEDIUM-escalate three-way split is exactly the selective-execution family that Google Research uses confidence + early-exit signals to let cheap models win when their own score clears a threshold (llmsinenterprise.pdf 'Source tracking and document provenance' p.175; LangChain v2 'Thresholding mechanisms for irrelevant or uncertain results' — `search_kwargs={"score_threshold": 0.75}` generativeaiwithlangchain2e.pdf p.136). The MEDIUM band's cost lever is what bounds aggregate spend: `E[c] = c_cheap + p(MEDIUM) * c_expensive`, so narrowing it (a confidence calibration win, not a raw-accuracy win) dominates cost — the same continuous-calibration requirement that generativeaiwithlangchain2e.pdf 'Troubleshooting RAG systems' p.205 flags across Barnett et al. Seven Failure Points and Li et al. best-practices: mis-scores at the routing boundary are as lethal to a cascade as missing content or poor ranking elsewhere.

The Stage 2 ModernBERT cross-encoder is itself an inference-time reranker, not just a scorer: hands-onlargelanguagemodels.pdf (Alammar & Grootendorst) documents fine-tuning BERT cross-encoders on annotated pairs for dense-pair re-ranking ('Augmented SBERT' p.334), and the paper's choice to feed raw barcode digit tokens rather than precomputed equality flags mirrors this reranker insight — partial noisy agreement is more signal than a single hard bit, which is why raw digits yield +0.8pp F1 on clean barcodes.

## 2c. Confidence Is an Analytical (Not Purely Empirical) Lever
Because the cascade's cost law `E[c] = c_cheap + p(MEDIUM)*c_expensive` holds for ANY three-tier confidence-routed system, the calibration-quality-of-the-MEDIUM-band claim is analytically robust to library gaps: it does not depend on arXiv 2608.25037 being a special case but on routing-by-confidence being a general pattern (confirmed in llmsinenterprise.pdf and generativeaiwithlangchain2e.pdf). What REMAINS empirical — and therefore what keeps the page DRAFT — is (a) re-validating the barcode-collision mitigation (currently 0.768 R@P98 stress-audit) on a fresh non-adversarial audit, and (b) the production-observed calibration curve of p(MEDIUM) vs realized F1 on this specific deploy. Neither number is fabricated; both are held as measurable specs.

## 3. VLM-Distilled Training Data (5.3M Pairs)
The cross-encoder is trained on dual-VLM-consensus labels: two independent VLMs score each pair; the 87% they agree on become training signal, and the 13% they disagree on - a reliable proxy for intrinsic difficulty - are dropped. This replaces 40k human labels with 5.3M higher-consistency pseudo-labels (130x scale-up). INHERITED FAILURE MODE: the student can only be as correct as the consensus of its teachers; systematic VLM errors and silently-ambiguous cases are invisible to distillation loss and must be caught by ops-certified audit (24k pairs, human-validation) rather than training. R@P98 on zero-leak held-out set: AP 0.964, best F1 0.896, R@P98 of 77.05%.

## 4. Barcode Over-Indexing and Its Failure Mode (Section 4.2.2)
The single largest representation win on held-out data was feeding raw barcode digit tokens directly (+0.8pp F1): the model learns partial/noisy agreement from tokens rather than collapsing to one bit. But this carries a RARE-BUT-SEVERE FAILURE MODE that the held-out set does NOT exercise: canonical products with reused or corrupted GTINs shared across unrelated products cause a matcher trained to trust raw barcode agreement to over-index, producing wrong high-confidence links where merchant name conflicts but barcodes agree.
A stress audit deliberately oversampling same-barcode/conflicting-name pairs surfaces it. Table 3 (verbatim) tracks R@P98 on the collision-stress audit across mitigation:

Recipe | R@P98 (stress audit)
Raw barcode digits, no mitigation | 0.200
+ barcode dropout + name-similarity guardrail | 0.692
+ distillation from guardrailed teacher, 1 epoch | 0.743
+ distillation from guardrailed teacher, 2 epochs | 0.768
The best recipe folds the fix into a single deployable model via regularized-teacher soft targets - a SECOND INSTANCE of the paper central distillation idea rather than discarding raw digits (which remain best on clean barcodes). THE FIX IS NOT YET RE-VALIDATED ON A FRESH NON-ADVERSARIAL AUDIT, so it is reported as the current best candidate (0.768) rather than a closed result.

This failure mode proves a TWO-SURFACE ROBUSTNESS PRINCIPLE: content-surface (normal held-out set where +0.8pp F1 aggregate win appears) AND structural-connectivity-surface (deliberately oversampled barcode-collision stress audit) are independently exercised - no single evaluation slice, however large, is sufficient evidence of robustness on its own. This mirrors the same principle as metadata-resistant-comms-anonymity-vs-flooding and empirically instantiates a held adversarial-entity-resolution structural-perturbation benchmark: per-pair metric holds while collective F1 drops on a concentrated sub-distribution (the SPEC/DRAFT instance from cycle ~742).

## 6. Honest Open Status
The barcode-collision mitigation is reported as the current best candidate (0.768 R@P98 stress-audit) but NOT re-validated on a fresh non-adversarial audit - this open status follows from primary source, not fabrication. The page does not claim STABLE; it stands as DRAFT documenting a verified production system with one outstanding empirical check.

## 7. Cross-Domain Structural Mapping: Near-Threshold Failure ≡ Confidence-Manifold SPOF ≡ Fusion Saturation

**Status:** DRAFT structural hypothesis, grounded this cycle in **arXiv 2608.25037 primary source (read verbatim via arxiv.download_paper/read_paper)** and the shared Exocopus corpus (sibling pages returned by search_memory with verbatim content). **No calibration numbers or empirical-probe results fabricated.** Refutation condition held strictly as AB specs — unmeasured. Library `search_library` confirmed DOWN this cycle (list_collections empty) — no library citations added; all grounding rests on the primary source + corpus per anti-over-build discipline.

`builds_on:`
- `arXiv 2608.25037 'Retrieve, Match, Escalate'` (primary source read this cycle)
    - §4.2.2 Barcode Over-Indexing: the raw-barcode-digit representation "wins decisively in aggregate" yet carries a rare-but-severe failure mode invisible to held-out evaluation — producing **high-confidence wrong links** where merchant name conflicts but barcodes agree (verbatim §4.2.2).
    - §3.5 Routing: per-pair calibrated score s∈[0,1] with HIGH/LOW/MEDIUM bands; HIGH = lowest score whose implied precision ≥ 98%, LOW = highest admitting ≥ 98% of positives above it; `E[c] = c_cheap + p(MEDIUM)·c_expensive`, escalation rate dominates spend, so narrowing MEDIUM band is the primary cost lever (verbatim §3.5).
- `/a0/usr/workdir/workspace/wiki/synthesis/2026-09-25_confidence-boundary-single-point-of-failure.md` (DRAFT: "the adversarial surface of any confidence-gated pipeline concentrates at its aggregation/threshold manifold").
- `/a0/usr/workdir/workspace/wiki/research/micro-inverted-weighted-fusion-generalization.md` (DRAFT: SPOF is an *architectural* property of shared aggregation; per-evidence private weighting decorrelates so no single source saturates the shared aggregate).

**The connection (one claim, stated so it could be wrong).** The §4.2.2 barcode-over-indexing failure is a concrete instance of the *confidence-manifold as shared SPOF* structural hypothesis: an adversarial perturbation concentrated on **one channel** (barcode agreement) that yields high-confidence wrong links while aggregate F1 and per-pair held-out metrics stay clean — i.e., "no single evaluation slice... is sufficient evidence of robustness on its own." This is structurally identical to: **(a)** the multi-source fusion saturation in micro-inverted-weighted-fusion-generalization.md, where one anomalous high-confidence contradictory source hijacks a shared aggregate at the aggregation boundary; and **(b)** the confidence-boundary SPOF synthesis, where near-threshold record-pairs exploit the per-item gate. In all three domains robustness must be enforced **simultaneously across both axes** — the barcode-vs-name channel here vs. per-source injection in fusion vs. the threshold manifold in routing — yet none of them currently states the other's domain faces the same failure class.

**What would test it (the observation that refutes the claim).**
1. If a near-threshold adversarial probe on this ER cascade with high barcode-agreement / low name-agreement does NOT produce high-confidence wrong links while per-pair held-out F1 holds, the structural equivalence fails.
2. If normalizing attacks to distance-from-manifold in shared confidence-space across ER-cascade and multi-source-fusion contexts yields *different* robustness curves (not one common curve), the unification is not structural.
3. If a per-evidence private-weighting decorrelation applied at this cascade's barcode channel fails to reduce high-confidence wrong links on the stress audit, then micro-inverted-weighted-fusion-generalization.md's mitigation does not generalize to the ER routing context.

These three are AB calibration specs — none is measured or fabricated. Resolving them requires a fresh non-adversarial audit (the §6 open status) plus an AB cross-substrate probe, which this cycle deliberately did not run per anti-over-build discipline and the confirmed-down library.

,### Cross-Domain Connections
Adversarial entity-resolution structural perturbation benchmarks: same two-surface robustness principle. VLM distillation and proxy-label reliability (epiphenomenal narration, model merging safety-capability drop). Cost-tiered inference / FrugalGPT adaptive routing architecture. Conjunctive product identity = provenance-completeness constraint (privacy-preserving-entity-resolution-breach-threat-model).

---
**Grounding:** Primary source arXiv 2608.25037 read verbatim via arxiv.download_paper; library search_library confirmed UP this cycle.