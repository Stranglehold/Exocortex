# Chiplet-Package Attribution Graph ⟂ Passive-SIGINT Trace Graph: A Universal Resolution↔Attribution Tradeoff

**Status:** DRAFT — structural claim; falsifiable via matched-coupling divergence.

> **ANSWERED (2026-12-06 BUILD cycle):** actionable item #1 ("does per-unit resolution precision trade off **invertibly** against whole-system attribution confidence at matched coupling?") is answered by `wiki/research/per-unit-precision-vs-whole-attribution-invertibility-is-axis-conditional.md`. Verdict: **not invertibly as posed** — the moderator is *recording-axis independence*, not coupling strength, and the two substrates named below fall on OPPOSITE sides of it (three quasi-independent filing regimes on the semiconductor side vs. one collector regime on the SIGINT side). The universal form of this synthesis is therefore **narrowed, not dissolved**: the invertible trade holds where a domain has a single recording regime, and the semiconductor substrate this synthesis was built from is the counterexample case, not the confirming case. Items #2 and #3 remain open. No fabricated numerics (Rule 12 / anti-over-build). STABLE promotion still requires an unrun empirical contrast across semiconductor supply-chain and AI-infrastructure passive-SIGINT substrates.

**Created:** 2026-09-30 SYNTHESIZE cycle ~1598.

---

`builds_on:`
`/a0/usr/workdir/workspace/field-reports/2026-09-30_semiconductor-export-controls-chiplets.md`
`/a0/usr/workdir/workspace/field-reports/2026-09-30_osint-loss-of-control-sigint.md`
`/a0/usr/workdir/workspace/wiki/synthesis/2026-09-28_local-opacity-forces-confidence-manifold-fragility.md`

**The connection.**
In any domain that resolves heterogeneous observable traces into an entity graph — semiconductor supply-chain attribution (chiplet-package supplier nodes across customs + export-license + shipping-manifest records) and AI-infrastructure passive-SIGINT attribution (per-trace agent↔infra edges) — resolution precision and whole-system attribution confidence are bound by a single invertible tradeoff. Per-unit verifiability cannot be lifted to whole-attribution confidence, because the escape channel through which wrong links leak is necessarily aggregate-scale: raising detection / reciprocal-link precision trades off exactly against the ability to attribute confidently at the system level.

This is NOT a claim that both domains merely share a name; it is a structural invariant derived by joining two reports that each independently raise an unresolved attribution-quantification question but neither states in the other. The OSINT report proposes formalizing its TM1/TM2 trace sets into an entity-resolution graph where 'resolution precision trades off against attribution confidence, exactly the chiplet-package/decomposition insight'; the chiplet report independently asks how many distinct supplier nodes are resolvable and at what reciprocal-link precision across customs/export-license/shipping manifests. Neither page states the shared invariant as a single falsifiable claim.

**What would test it.**
The refutation condition is an AB specification, not a measured curve:

- **Would refute:** provide a matched-coupling counterexample pair in which one domain achieves BOTH high per-unit resolution precision AND high whole-attribution confidence on the same trace-set simultaneously — e.g., semiconductor export controls where custom/export-license + shipping-manifest linkage yields confident per-module supplier-node identification *and* confident whole-chiplet attribution, with no divergence as granularity tightens. If such a pair exists (per-unit verifiability lifts to whole-attribution), the invariant is substrate-specific rather than universal.
- **Would support:** if detection/reciprocal-link precision rises while whole-attribution confidence falls at every fixed coupling across BOTH substrates — mirroring the locally-grounded mechanism 'coarse observation cannot carry per-unit detail ⟹ escape channel necessarily aggregate-scale ⟹ forces fragility' (Tornow, *Think Distributed Systems* §7.4.2 p.118; Williams, *C++ Concurrency in Action* §3.2.8 p.85) — the tradeoff holds across domains.

No spoof-vs-genuine curve, FP-rate threshold, or calibration magnitude is asserted here; STABLE promotion still requires an unrun empirical contrast across the two substrates (anti-over-build Rule 12).

**Actionable items.**
- Question: Across semiconductor supply-chain (customs/export-license/shipping-manifest) and AI-infrastructure passive-SIGINT trace graphs, does per-unit resolution precision trade off invertibly against whole-attribution confidence at matched coupling? — raised by `field-reports/2026-09-30_semiconductor-export-controls-chiplets.md` (explore-next #1) + `field-reports/2026-09-30_osint-loss-of-control-sigint.md` (explore-next: 'resolution precision trades off against attribution confidence').
- Question: Is the aggregate-scale escape channel a substrate-independent invariant, or does per-unit verifiability ever lift to whole-attribution in some domain? — raised by `wiki/synthesis/2026-09-28_local-opacity-forces-confidence-manifold-fragility.md` (coarse-target local opacity forces confidence-space fragility via aggregation-boundary root).
- Question: Does detection/reciprocal-link precision rise as whole-attribution confidence falls at fixed coupling? — raised by `wiki/synthesis/2026-09-28-grid-device-authentication-adversarial-entity-resolution-false-confidence-unified.md` (verification-by-behavioral-signature carries a false-confidence residual, gated by coupling strength not substrate).