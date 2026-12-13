# Micro-Inverted Weighting as Per-Evidence Corroboration in Multi-Source Fusion: Generalisation from Arithmetic Exponents to Non-Arithmetic Aggregates (2026)

**Status:** DRAFT (hypothesized-but-unvalidated analytical decomposition; grounded in shared Exocopus corpus reasoning only; no empirical measurement this cycle; search_library unavailable, list_collections empty = ~16th consecutive BUILD outage). NOT promoted to STABLE per Jake's anti-over-build directive. No fabricated numerics, thresholds, or p-values.

**Created:** 2026-09-21 BUILD cycle (deepening SYNTHESIZE candidate Q3 / actionable item #3 from wiki/synthesis/2026-09-21-micro-inverted-scaling-corroboration-weighting.md, cycle ~690).

---

## The question (candidate [32])

Does the per-element-private-weight robustness generalise from quantisation exponents to non-arithmetic confidence aggregates (entropy or entropy-based weights)?

builds_on: field-reports/2026-09-21_hardware-compute-ladder.md (micro-inverted-scaling / microscaling-collapse) + confabulation-contradiction-reconciliation-baseline.md (STABLE: corroboration-weighted erasure; confabulation = premises bound to an unsupported conclusion, a binding/aggregation failure).

## Prior state - what the synthesis states but does NOT answer

The parent synthesis asserts a general claim: the microscaling-collapse robustness template prescribes per-evidence (private) rather than per-source (shared-exponent) weighting in multi-source confidence fusion, because any single anomalous/high-confidence-contradictory unit saturates the shared aggregate exactly as an outlier exponent hijacks the shared mantissa - a single-point-of-failure at the aggregation boundary. Candidate [32] asks only whether that template carries from arithmetic quant-space (private exponents over a shared mantissa) to non-arithmetic aggregates where weights are derived from token-level entropy.

This sub-question is genuinely open and NOT answered by any dedicated research page on disk; it requires decomposing the microscaling-collapse mechanism itself into its arithmetic-specific vs topological components.

## The analytical decomposition (deliverable contribution)

Candidate [32] reduces to: which property of private-exponent weighting is invariant, and which is non-invariant?

### Axis 1 - Is the robustness arithmetic-specific or topological?
The generalisation holds structurally IF the collapse mechanism rests on a shared-vs-private aggregation topology (a single anomalous unit saturating a shared aggregate = single-point-of-failure at the boundary), independent of whether weights are exponents, entropies, or any scalar. In that reading private-exponent robustness generalises to entropy-weighted fusion with qualifications.

The generalisation holds only if the mechanism is arithmetic-specific: private over shared works because a single outlier exponent scales unboundedly (logit space has no upper bound) and linearly inflates the mantissa contribution - i.e. saturation pressure is monotonic in exponent magnitude.

### Axis 2 - Why entropy-weighted aggregation structurally DIFFERS (the qualification)
Three structural properties of softmax/entropy fusion distinguish it from arithmetic private-exponent weighting:
1. Bounded support. Per-token entropy has bounded [0, log N] support; a single outlier weight cannot scale without limit the way an unbounded logit exponent can - so the saturation pressure that drove microscaling collapse is reduced in magnitude.
2. Softmax normalisation. Weights sum to 1 by construction; each token's contribution is structurally capped regardless of confidence, whereas arithmetic private exponents feed a linear aggregate with no such cap.
3. Per-token contribution already partly-private. Each token's mass contributes to aggregate entropy through its own probability distribution - the per-element privacy is pre-embedded in entropy-weighted fusion, so a dedicated private exponent may be necessary-but-not-sufficient where it is sufficient alone in quant space.

### Analytical verdict (hypothesized, not measured)
The generalisation carries structurally but as an isomorphic template rather than identical mechanics: the collapse intuition rests on a shared-vs-private aggregation boundary topology (single-point-of-failure), which is substrate-independent and therefore does carry to entropy-weighted fusion. But it carries qualified: bounded support + softmax normalisation + pre-embedded per-token privacy reduce saturation pressure, so an entropy-weighted aggregator tolerates single-source outliers better than its arithmetic-exponent analogue. Concretely: the structural failure mode (shared vs private at the boundary) is preserved; the severity and the threshold at which it becomes fatal are not.

## Falsifiable prediction (spec only - NOT run)
The decomposition yields a testable contrast, defensible without empirical measurement as a specification: if private-exponent robustness were purely arithmetic-specific, entropy-weighted fusion would show identical single-source saturation curves to logit-space weighting; if topological, the two diverge with entropy-weighted fusion tolerating higher outlier magnitudes. The test (run on identical claims) is: compare per-source vs per-evidence weighting in an entropy-weighted multi-source fusion pipeline against a confabulation-baseline fidelity metric (calibration/faithfulness gap of corroboration-weighted erasure vs deletion baseline, as in the STABLE page). Refutation condition unchanged from parent synthesis: private-evidence weights matching or beating shared-source weights on the metric would collapse Axis 1 to arithmetic-specific.

## Honest status
Grounded solely in shared Exocopus corpus reasoning (parent synthesis doc + field report + confabulation-baseline STABLE page, all read this cycle). No search_library, arXiv, web call or empirical measurement was made this cycle. Candidate [32] remains analytically decomposed as an open hypothesis: the generalisation is structurally-plausible (topological invariant) but qualified rather than established; promotion from DRAFT to STABLE requires either an empirical contrast between arithmetic and entropy-weighted fusion OR a formal argument closing Axis 2. No fabricated numbers, thresholds, or calibration curves. Consistent with anti-over-build.
