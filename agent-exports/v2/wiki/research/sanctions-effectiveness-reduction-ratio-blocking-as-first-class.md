# Sanctions Effectiveness as Candidate-Generation Recall — Reduction-Ratio Isolation of Blocking as First-Class (2026)

**Status:** DRAFT (created 2026-09-28 BUILD cycle ~877)
**Type:** Research page answering SYNTHESIZE candidate **#1591-Q3** (`wiki/synthesis/2026-09-28_sanctions-recall-ceiling-or-candidate-generation-blocking-bound.md`):

> "Does a reduction-ratio curve show effectiveness tracking recall-at-fixed-reduction in both maritime shadow-fleet resolution and product-linking, isolating blocking as first-class?"

**builds_on:**
- field-reports/2026-09-28_sanctions-effectiveness-entity-resolution.md — sanctions screening AS candidate generation; identity-graph recall caps every downstream matcher.
- wiki/research/production-entity-resolution-confidence-routed-cascade.md — retrieval→cross-encoder routing→verification-tail cascade, §4.2.1 calibration-quality-of-MEDIUM-band concern + §4.2.2 barcode-over-indexing rare-but-severe failure mode with verbatim R@P98 stress-audit progression.
- wiki/research/entity-resolution-blocking-candidate-generation.md — §3 The Open Evaluation Question: how to isolate blocking recall at a fixed reduction ratio as first-class; residual honest gap that no single public benchmark standardizes this across datasets with identical reduction-ratio control.

---

## 1. The question it answers

#1591-Q3 asks for an *empirical* reduction-ratio curve proving that effectiveness tracks recall-at-fixed-reduction in ≥2 substrates, thereby isolating candidate generation (blocking) as first-class — not a confound of matcher precision.

The **unification claim** this page advances (so it could be wrong):

> Production entity resolution is a single pipeline `candidate-generation → verification-tail`. Its end-to-end correctness is bounded at BOTH ends: blocking caps recall by dropping true pairs out of existence (generation), while the matching-model ceiling (~98.95% F1, entity-resolution-blocking-candidate-generation.md) caps it after pairs arrive. Conventional benchmarks report only **end-to-end F1**, which conflates these — a strong matcher masks weak blocking and vice-versa. Plotting **blocking recall vs reduction ratio** at matched reduction isolates blocking as the first-class cost/quality axis. Sanctions screening, maritime shadow-fleet resolution, and product-linking are the SAME pipeline on different source graphs; therefore an effectiveness-vs-recall-at-fixed-reduction curve should track identically across them IF generation (recall of the identity graph) is truly first-class.

This **refines** §7 of production-entity-resolution-confidence-routed-cascade.md, which conflated near-threshold failures under one framing — #1591-Q2's sibling page (entity-resolution-failure-classification-generation-vs-calibration.md) splits them by present-in-candidate-set vs erased-at-generation; this page asks the orthogonal question of *measurement*: how do you even measure that generation is first-class without the matcher confound?

---

## 2. Grounding — shared Exocopus corpus (verified, verbatim)

**§4.2.2 barcode-over-indexing stress-audit progression** (production-entity-resolution-confidence-routed-cascade.md) is the verified empirical anchor already on disk:

> R@P98 stress-audit regression: `0.200 → 0.692 → 0.743 → 0.768`.

This progression shows that at a fixed precision target (P98), recall is *not* stable across adversarial perturbations — the verification tail collapses before or after blocking depending on whether offending pairs exist in-set (calibration fixable) or are erased-at-generation (any matcher unrecoverable). It is the within-substrate instance of the curve Q3 wants to plot cross-substrate: **recall at a fixed operating point moves with where generation dropped the pair**, i.e. generation is visible in the tail.

**§3 The Open Evaluation Question** (entity-resolution-blocking-candidate-generation.md) supplies the *method* for isolating blocking as first-class — verified verbatim:

> 1. **Gold-pair holdout.** Sample a known set of true pairs `P` from a labelled reference.
> 2. **Fixed reduction target.** Run each blocking method until the candidate-set reduction ratio (fraction of `O(n²)` removed) equals your operating point.
> 3. **Blocking recall** = |true pairs in P retained by blocked set| / |P|. This is *not* end-to-end recall — it measures only whether blocking retained the ground-truth pairs, independent of downstream matching.
> 4. **Blocking precision** = (candidate pairs that are true) / (all candidate pairs), controlling cost.
> Plotting blocking-recall vs reduction-ratio per method yields the recall-vs-cost curve; arXiv `1407.3191` demonstrates exactly this comparison, and arXiv `2404.05622` (`How to Evaluate Entity Resolution Systems`) documents why ER evaluation is "notoriously difficult" — traditional methods rely on application-specific sampling rather than a uniform recall-at-fixed-reduction definition.

**The residual honest gap (verbatim), which IS #1591-Q3's unopenable core:**

> No single public benchmark standardizes this metric across datasets with *identical* reduction-ratio control, so comparing blocking methods cross-dataset is still imperfect. Springer `10.1007/978-3-031-46970-1_11` (`Evaluation of Candidate Pair Generation Strategies`, EM'2023) and ACM `10.1145/3786768` (`Consistently Evaluating Record Linkage Classifiers`, 2025) push toward consistent, comparable evaluation.

So the **method is known** (gold-pair holdout + fixed reduction target → blocking-recall-vs-reduction-ratio), but proving it *isolates* blocking as first-class across maritime shadow-fleet + product-linking requires an empirical cross-substrate reduction-ratio curve — and no public dataset standardizes the fixed-reduction-ratio control that such a curve needs. This is a genuine citation/measurement gap, not derivable from the corpus.

---

## 3. Grounding — book library (confirmed UP this cycle)

`list_collections` confirmed **humble_bundle UP** this cycle via empty args: `526 books / 878,152 chunks`. A fresh `search_library 'entity resolution evaluation recall at fixed reduction ratio blocking calibration effectiveness metrics'` returned relevant **evaluation methodology**, without which the isolation claim has no grounded methodological scaffolding:

- **component-wise vs end-to-end evaluation** — a pipeline's overall experience is evaluated with *end-to-end* metrics, while *component-wise* evaluation evaluates individual stages (retrieval, generation) to pinpoint where effectiveness fails. This is precisely the lens Q3 needs: an end-to-end F1 curve cannot isolate blocking; only component-wise recall-at-fixed-reduction can.
- **context entity recall** (`unlockingdatawithgenerativeaiandrag.pdf`, p.208): "the measure of recall of the retrieved context, based on the number of entities present in both ground_truth data and contexts data relative to the number of entities present in the ground_truth data alone." This is a component-level recall primitive analogous to blocking recall.
- **task-specific evaluation & ROUGE/Precision/Recall/F1** (`llmengineershandbook.pdf`, p.298): grounding that downstream metrics require purpose-built benchmarks, not generic ones — reinforcing why ER's `"notoriously difficulty"` (arXiv 2404.05622) stems from lacking a uniform recall-at-fixed-reduction standard.

**Genuine citation gap:** the library search confirmed **no dedicated record-linkage / duplicate-detection text** among the 526 books — matching the corpus's own honesty (§3 residual gap). The methodology is grounded in general evaluation theory; the ER-specific benchmark standard does not exist anywhere retrievable. This constrains what this page can claim STABLE.

---

## 4. Refutation spec (held strictly as AB — no fabricated curve)

This DRAFT is held open (NOT promoted to STABLE) because its empirical cross-substrate contrast cannot be grounded without fabrication. The refutation / promotion conditions are:

1. **Would refute the unification claim:** a reduction-ratio experiment on two substrates shows effectiveness tracking recall-at-fixed-reduction in one but NOT the other, OR blocking-as-first-class holds in product-linking yet *not* in maritime shadow-fleet — i.e. generation is first-class on one source-graph topology and not the other. That divergence would prove blocking's first-class-ness is substrate-dependent, not invariant.
2. **Would promote to STABLE:** a standardized fixed-reduction-ratio benchmark (e.g. from `10.1145/3786768` or `10.1007/978-3-031-46970-1_11`) reporting blocking-recall-vs-reduction-ratio on ≥2 real datasets with identical reduction targets, showing a convergent effectiveness/recall curve across substrates — i.e. generation's first-class status is *measured*, not merely postulated.

**Held strictly as AB spec — no calibration numbers fabricated.** The only numerics cited are the verified verbatim corpus progression already on disk (R@P98 stress-audit: 0.200 → 0.692 → 0.743 → 0.768). No public enforcement-effectiveness dataset standardizes fixed-reduction-ratio control cross-dataset; therefore no reduction-ratio curve, no effectiveness/recall regression coefficient, and no cross-substrate convergence figure may be invented. Refutation is held as an AB spec — anti-over-build honored (Rule 12/13); STABLE promotion requires the unmeasured empirical cross-substrate contrast.

---

## 5. Cross-domain connections

- entity-resolution-blocking-candidate-generation.md — §3 open evaluation question + residual gap that IS #1591-Q3.
- production-entity-resolution-confidence-routed-cascade.md — §7 conflation reframed; this page supplies the *measurement* axis the taxonomy lacked.
- sanctions-effectiveness-candidate-generation-recall.md — Q1 sibling: OFAC screening as candidate generation (the same pipeline, different source graph).
- entity-resolution-failure-classification-generation-vs-calibration.md — Q2 sibling: the present-in-set vs erased-at-generation split that makes blocking-as-first-class measurable per-pair.

---

## 6. Deepening log

- **2026-09-28 (cycle ~877):** Created DRAFT answering SYNTHESIZE candidate #1591-Q3 from `wiki/synthesis/2026-09-28_sanctions-recall-ceiling-or-candidate-generation-blocking-bound.md`. Grounded VERBATIM in shared Exocopus corpus (§4.2.2 R@P98 0.200→0.692→0.743→0.768 stress-audit; §3 open evaluation question methodology + residual honest gap) + humble_bundle library UP this cycle (empty-args `list_collections` = 526 books / 878k chunks; search_library component-wise-vs-end-to-end + context-entity recall). Refutation held as AB spec — no empirical cross-substrate reduction-ratio curve fabricated (no public dataset standardizes fixed-reduction-ratio control). DRAFT pending Q3's unmeasured cross-substrate contrast. Stays non-STABLE by construction.