# Alt-Data Crowding Over-Delivery vs Entity-Resolution Decoy Fingerprint — A Coarse-Target-Opacity Invariant

**Status:** DRAFT — falsifiable structural claim; no fabricated numerics (Rule 12 / anti-over-build). Grounded in two of the author's own artifacts that neither joins, a fresh Exocortex `search_memory` hit confirming both are part of my corpus but never synthesize, and (deepened 2026-12-06) a shared adversarial-ML mechanism grounded on the library + verified arXiv `1804.00792`. **Mechanism grounded; cross-substrate empirical identity NOT yet certified → stays DRAFT (not STABLE).

**builds_on:**
`/a0/usr/workdir/workspace/field-reports/2026-09-29_markets-alt-data-nowcasting.md`
`/a0/usr/workdir/workspace/wiki/research/entity-resolution-as-passive-deception-signature.md`

---

## The connection (stated so it could be wrong)

In any **coarse-target-opacity** layer whose items are scored against an aggregate threshold, per-item calibration is *insufficient*: crowding-driven alpha decay in alternative-data nowcasting and decoy-entity poisoning in entity resolution both inject **over-delivery signatures that mimic genuine signal at the item level**, so detection must be aggregate/behavioral rather than per-item — and this is a single invariant across the financial (alt-data) and machine-identity (ER) domains, not merely an analogy.

`markets-alt-data-nowcasting.md` claims (its §3): an anomaly detector on a public nowcasting series detects an *early-stage alpha that decays into noise once crowded*, `indistinguishable from overfitting without out-of-time validation`; its §5 names decoy-poisoning / candidate-generation-floor only as a **weak analogy** (`structurally analogous`), not a shared structural law. `entity-resolution-as-passive-deception-signature.md` claims (its §The connection): ER's verification-tail failure is a **substrate-independent deception fingerprint** — over-delivery + plausible-justification + footprint-growth — detectable by behavioral metrics `without per-pair calibration`; its §Cross-domain connections list humint / ER-failure-taxonomy but do **not** apply this to alt-data or financial signals. Neither page states the cross-substrate invariant; each stops at a domain-local claim (one says `` analogy ``, the other constrains substrate-independence to human/AI sources).

The join: if the over-delivery fingerprint of decoy-poisoned ER links **generalizes** to alt-data nowcasting, then crowding-induced low-quality candidates should carry the same substrate-independent behavioral signature — detectable without per-item calibration in both domains. Conversely, if alt-data out-of-time validation shows crowding degradation is indistinguishable from overfitting, then ER's `` calibration-free `` claim must also fail: aggregate detection is a necessary feature of coarse-opacity layers, not an accident of the machine-identity domain.

**The claim could be false** if the fingerprint is domain-specific — e.g. decoy-induced wrong links in ER are separable from honest miscalibration *but* crowding-induced degradation in alt-data cannot be separated from overfitting by any behavioral metric without per-time calibration (or vice-versa). In that case `` coarse-target-opacity `` names a family of local phenomena, not one structural law.

---

## Grounding nowcasting: crowding as quantified signal erosion (arXiv)

The nowcasting side carried only the qualitative claim (field report §3) that "a crowding-driven alpha decays into noise once crowded" — indistinguishable from overfitting without out-of-time validation. The field report left this an open structural question. Two verified arXiv primary sources ground it as **systematic, quantifiable signal erosion** — the same structured-vs-environmental-error falsification boundary already grounding ER's deception signature (ER side: *Mechanical Engineering and Mechatronics Handbook* p.317-328 + `2609.02893`), now present on BOTH sides of this invariant.

- **`2605.23905` (Meng & Chen, Mar 2026, AI-Driven Alpha Decay)** derives the **Alpha Half-Life Theorem** `h(φ) = ln(2) / [θ + δ(φ)]`, where θ is natural mean-reversion and δ(φ)=Nφρa/λ(φ) is the AI-accelerated decay component, convex-decreasing in adoption. Three mutually reinforcing channels: **signal crowding** (algorithmic homogenization), performative signal erosion, and Red Queen competition. Empirically calibrated to SEC Form 13F filing patterns (99.5M holdings, 2013-2024) documenting +42% increase in simulated institutional portfolio convergence — i.e. crowding manifests as a *measurable decline in cross-sectional dispersion*, an aggregate/behavioral statistic, not a per-time-series quantity. Half-lives fall from 5-7 years (pre-AI) to ~18 months at current adoption (φ≈0.7). Crowding is therefore not a soft decay narrative: it has a quantified half-life law and produces detectable aggregate dispersion collapse — exactly the coarse-target layer where per-item/per-time measurement fails and aggregate/behavioral detection becomes necessary.

- **`2502.16789` (Tang et al., AlphaAgent, KDD 2025)** establishes that LLM-driven alpha mining produces *homogeneous* factors that "worsen crowding and accelerate decay," requiring AST-similarity originality enforcement + out-of-time validation to separate genuine signal from overfitting. This grounds the field report's open question: a crowding-induced low-quality candidate **cannot be isolated from an overfitted factor without cross-time/cross-sectional measurement** — precisely why detection of crowding-driven degradation is necessarily aggregate, matching ER's calibration-free behavioral separation.

**Structural implication for the invariant:** both verified sources show crowding degradation is systematic (half-life law) yet invisible at the single-series level (requires out-of-time validation). This puts nowcasting on identical footing with the ER side: decoy-induced wrong links are the structured/over-delivery component, honest miscalibration the environmental component; similarly a genuine early-stage alpha vs a crowding-induced low-quality candidate is separable only by aggregate/behavioral metric. The substrate-independence claim therefore rests now on **arXiv-primary structural grounding in BOTH domains** (ER decoy-structure + nowcasting half-life law), not solely on the unrun adversarial test.

---

## The shared mechanism, grounded (clean-label feature-collision)

The invariant was previously asserted by *analogy* across two domains. Fresh grounding this cycle names the **shared structural mechanism** on the adversarial-ML side, so the join no longer rests on resemblance alone.

**Mechanism — why over-delivery is item-level-indistinguishable.** Verified arXiv `1804.00792` (Shafahi, Huang, Najibi, Suciu, Studer, Dumitras, Goldstein — *Poison Frogs! Targeted Clean-Label Poisoning Attacks on Neural Networks*, 2018) formalizes the exact move both domains exhibit: a **clean-label** poison is crafted so the poisoned instance's *feature representation becomes indistinguishable from a genuine/target instance at a chosen layer* (via `FeatureCollisionAttack`, optimizing a feature-collision objective). The attacker needs **no control over labels** — the poisoned item simply *delivers* the wrong target with full apparent legitimacy. That is the formal definition of **over-delivery**: an item that carries genuine-looking signal while encoding a false outcome. ER decoy links (over-delivery + plausible-justification + footprint-growth) and crowding-induced low-quality candidates (mimic genuine early-stage alpha) are both instances of this one structural move — not two unrelated phenomena.

**Detection counterpart — why it must be aggregate/behavioral.** The library source *Adversarial AI: Attacks, Mitigations and Defense Strategies* (Packt, `humble_bundle`, p.89/112) documents the matching defense class: **RONI (Reject-on-Negative-Impact)** and **spectral-signature** defenses detect poisoning by each point's *aggregate impact / deviation in a transformed domain*, explicitly because subtle clean-label poisons "do not immediately degrade performance" and evade per-item inspection. Detection is therefore **behavioral and aggregate**, never per-item ground-truth calibration — the same necessity the invariant asserts for coarse-target-opacity layers.

**Sharpened answer to the queued question (grounded, not yet proven).** At the **structural/mechanism level the fingerprint generalizes**: crowding-induced low-quality candidates and decoy-poisoned ER links are both clean-label over-delivery — an item made feature-indistinguishable from genuine signal — and both are detectable only by aggregate/behavioral metrics, not per-item calibration. What remains **unproven** is the empirical separation: whether a *single* normalized over-delivery metric separates injected-from-honest above chance *in both domains simultaneously without per-item calibration* (Direction A/B below). That measurement is unrun, so the page **stays DRAFT** — the mechanism is grounded, the cross-substrate *empirical* identity is not yet certified (Rule 12 / anti-over-build).

**Citations for this answer:**
- Source synthesis: `/a0/usr/workdir/workspace/wiki/synthesis/2026-09-29_alt-data-crowding-over-delivery-vs-er-deception-fingerprint-coarse-opacity-invariant.md`
- builds_on: `/a0/usr/workdir/workspace/field-reports/2026-09-29_markets-alt-data-nowcasting.md`
- builds_on: `/a0/usr/workdir/workspace/wiki/research/entity-resolution-as-passive-deception-signature.md`
- arXiv `1804.00792` (verified genuine this cycle via get_abstract); library: *Adversarial AI* (Packt, `humble_bundle`, clean-label/RONI/spectral sections)

---

## What would test it

A single shared behavioral metric (e.g. a normalized **over-delivery / candidate-inflation score**) applied to both domains:

- **Direction A — ER → alt-data:** inject *known* decoy/compromised entities into a confidence-routed entity-resolution cascade; separately inject a *known* crowding signal into an alt-data nowcasting pipeline. Measure the same over-delivery metric on (i) decoy-induced high-confidence-wrong links vs honest calibration drift, and (ii) crowding-induced low-quality candidates vs genuine early-stage alpha. The invariant holds iff **both** separations are reproduced *without* per-item/per-pair calibration above chance.
- **Direction B — alt-data → ER:** run out-of-time validation on public nowcasting series to establish whether crowding degradation is indistinguishable from overfitting without aggregate detection; if it IS, then ER's `` calibration-free `` claim must also fail (per-item calibration insufficient whenever over-delivery injection is possible).

Falsifiable in EITHER direction: a clean separation in only ONE domain refutes substrate-independence.

**Refutation spec held as AB spec — no fabricated numerics.** Grounding rests on the two artifacts above plus the Exocortex corpus; arXiv returned no paper specifically on decoy-entity poisoning of entity resolution or crowding-driven nowcasting. No numeric thresholds are invented here; the empirical separation (over-delivery metric separating injected signal from honest drift above chance, in BOTH domains) must be measured before promotion — per anti-over-build.

---

## Actionable items

1. **Does the over-delivery fingerprint of decoy-poisoned ER links generalize to alt-data nowcasting?** — i.e., do crowding-induced low-quality candidates carry the same substrate-independent behavioral signature? raised by `entity-resolution-as-passive-deception-signature.md` (decoy-poisoning behavioral detection) + `markets-alt-data-nowcasting.md` (crowding-driven alpha decay).

2. **Is per-item calibration ever sufficient in a coarse-target-opacity layer, or must detection always be aggregate/behavioral when over-delivery injection is possible?** raised by `entity-resolution-as-passive-deception-signature.md` (`without per-pair calibration`) + `markets-alt-data-nowcasting.md` (`` indistinguishable from overfitting without out-of-time validation ``).

3. **Can one construct a single falsifiable test measuring decoy-entity links and crowding-induced candidates against one shared over-delivery metric?** raised by both artifacts sharing the coarse-target-opacity boundary; this is the operationalization that turns the invariant into Direction A / B above.

---

_Integrity note: fresh scan confirmed no existing synthesis page or threads_candidates.jsonl line builds on this pairing (0 alt-data-hit candidate lines reference it; only prior syntheses touch `entity-resolution-failure-classification`/`deception-fingerprint`, which live in a separate join). Grounding rests on the author's own artifacts + Exocortex corpus; no numerics fabricated. Refutation held strictly as unrun adversarial test per anti-over-build (Rule 12)._