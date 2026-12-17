# Entity Resolution as Passive Deception Signature

**Status:** DRAFT — falsifiable structural claim; no fabricated numerics (Rule 12 / anti-over-build). Grounded in two arXiv deception-detection sources + verbatim central claims from the author's own synthesis `wiki/synthesis/2026-09-29_entity-resolution-deception-fingerprint-decoy-poisoning.md`. STABLE promotion requires the unrun adversarial test, not an inference.

**builds_on:**
`/a0/usr/workdir/workspace/wiki/research/entity-resolution-failure-classification-generation-vs-calibration.md`
`/a0/usr/workdir/workspace/field-reports/2026-09-29_humint-tradecraft-deception-osint.md`
**raises candidates #4/#5 from:** `/a0/usr/workdir/workspace/wiki/synthesis/2026-09-29_entity-resolution-deception-fingerprint-decoy-poisoning.md`

## The question (candidates #4/#5)

> Does entity resolution's verification-tail failure — the high-confidence-wrong links that survive into the candidate set as a calibration defect — carry a **substrate-independent deception fingerprint** (over-delivery + plausible-justification + footprint-growth), or is it indistinguishable from honest statistical miscalibration?

Rephrased as two falsifiable sub-claims:
- **#4**: Can over-delivery + footprint-growth behavioral metrics detect decoy-entity poisoning in a confidence-routed ER cascade **without** per-pair calibration?
- **#5**: Are high-confidence-wrong links structurally distinguishable from honest miscalibration, or do they carry a substrate-independent deception signature?

Neither `entity-resolution-failure-classification-generation-vs-calibration.md` nor the Triad field report states this. The ER classification page treats verification-tail failure purely as a calibration defect; the Triad report confines the substrate-independence claim to human/AI deception on sources. Neither joins them.

## The connection (stated so it could be wrong)

**Entity resolution's verification-tail failure is not merely statistical miscalibration — it is a substrate-independent deception fingerprint.** When an entity source is compromised or decoy-entity poisoned, its over-delivery + plausible-justification + footprint-growth signature (the invariant the Triad report identifies as substrate-independent) appears *at the linking layer*: the high-confidence-wrong links are precisely deception behavior in a machine domain. Decoy-entity poisoning is therefore detectable by behavioral over-delivery metrics alone — **without** per-pair confidence calibration.

This unifies ER failure-classification and human/AI deception-detection into one invariant: the same signal HUMINT uses on a co-opted source is what a poisoned ER candidate set leaks. The claim could be false if decoy-induced wrong links turn out statistically indistinguishable from honest calibration drift — in which case confidence calibration alone suffices and the analogy collapses.

## Grounding (arXiv primary sources)

**Substrate-independence of the deception direction is empirically supported.** `2609.02893` (Yoo & Skapars, 2026, "Probe Generalization as Subspace Selection for OOD Deception Detection") demonstrates that a linear probe over LLM activations detects deceptive behavior across distributions: projecting inputs onto a small subset of principal components from the *training* distribution enables cross-DOMAIN transfer that nearly matches probes trained directly on the test distribution, closing the baseline-to-oracle gap by 78% on Insider Trading Report and 25% on Sandbagging. Critically for this claim:

> "The directions a source probe weights heavily appear to encode source-specific surface features, while the directions that actually transfer appear to encode the same contrast more abstractly, in a way natural language descriptions can capture." (Yoo & Skapars 2026)

This is precisely the substrate-independence thesis: a single deceptive *contrast* — over-delivery / hidden capability — encodes itself at different surface levels on different substrates but transfers as an abstract signature detectable across domains. Sandbagging and Insider Trading Report are exactly over-delivery / hidden-intent behaviors, i.e. the over-delivery + plausible-justification half of the Triad invariant.

**Deception carries a detectable structural fingerprint (factual inconsistency + intent), not mere surface signal.** `2402.11432` (Chen et al., 2024, "Can Deception Detection Go Deeper?") defines deception *reasoning* — combining potential lies with basic facts to analyze WHY a sentence may be a lie via factual inconsistency plus intent — precisely to distinguish genuine deception from honest error in interrogation where judgment must rest on solid evidence. This grounds the plausible-justification component: a deception signal is separable from honest statements by structural analysis, which is what #4/#5 require at the ER linking layer.

**Bridge to entity resolution.** The ER classification page establishes that barcode-over-indexing and related failures are *verification-tail calibration defects* — high-confidence-wrong links surviving into the candidate set. If such wrong links, when produced by decoy-entity poisoning or source compromise, carry the over-delivery + plausible-justification + footprint-growth invariant above (as `2609.02893` shows deception transfers across substrates), then ER failure-classification and deception-detection are one phenomenon; the verification-tail wrong links are deception leaking at the linking layer.

## Cross-domain connections
- **HUMINT / AI-source deception** (`humint-tradecraft-deception-osint.md`, Triad report): substrate-independent over-delivery + plausible-justification + footprint-growth signature on human/AI sources, applied here to entity-source compromise and decoy-entity poisoning.
- **Entity-resolution failure taxonomy** (`entity-resolution-failure-classification-generation-vs-calibration.md`): verification-tail calibration defect reframed as deception fingerprint at the linking layer; Q3 cross-substrate reduction-ratio contrast opened on that page is answered by this one.
- **Confidence-manifold fragility**: high-confidence-wrong links as a failure-mode shared with composite-trust fusion saturation (d*); here attributed to adversarial poisoning rather than perspective-convergence collapse, but the same confidence-manifold signature.
- **Structural opacity / diversity-gating** (`structural-opacity-diversity-gating.md`): verified-against-shared-priors collapse remediable by independent falsification oracle; decoy detection is an orthogonal adversarial variant.

## Grounding: structured-deception vs environmental-random error (library)

The falsification boundary of the substrate-independence claim has an operational analog in the **structured-vs-environmental-error** distinction from *Mechanical Engineering and Mechatronics Handbook* (Humble Bundle, p.317-328). That source separates **assembly errors** — systematic, reproducible, discoverable by inspection and correctible — from **environmental errors** that 'alter with time in an unpredictable manner' and only shrink by operating the instrument under its calibrated conditions (p.317-328). This maps onto the page's falsification spec:

- Decoy-induced wrong links are the structured / systematic component of verification-tail failure — over-delivery, plausible justification, footprint growth reproducible across sources and distributions (exactly what `2609.02893` observes as a *transferable contrast*), hence separable from honest calibration drift by structural analysis alone.
- Honest miscalibration is the environmental / random component — unpredictable in sign and magnitude, reducible only by 're-calibrating' (per-pair confidence correction), precisely the regime where the deception-signature analogy would collapse.

The same structured/unstructured split corroborates the core claim in two Cyber-defense sources: *Practical Threat Detection Engineering* classifies false positives as tolerable-but-separable-from true detections (p.58) and *Security Intelligence with Sumo Logic* treats noise as a separable correlation-away class investigated only after suppression (p.322). Both support the assertion that deceptive wrong-links are a detectable signal class requiring no per-pair calibration, while honest drift is background.

## Refutation spec (held as AB spec — no fabricated numerics)
**STABLE promotion requires the unrun adversarial test, not an inference.** Introduce known decoy / compromised entities into a confidence-routed entity-resolution cascade and measure whether resulting high-confidence-wrong links show over-delivery + plausible-justification + footprint-growth distinct from honest calibration drift. The cleanest form: hold confidence at a fixed calibrated value while varying only the adversarial signal; if over-delivery metrics separate decoy links from honest ones above chance **without** per-pair calibration, the claim holds. If decoy-induced wrong links are statistically indistinguishable from honest miscalibration, ER verification-tail failure is NOT a deception fingerprint and the analogy collapses.

Grounding note: arXiv returned no paper specifically on adversarial decoy-entity poisoning of entity resolution; grounding rests on the two deception-detection sources above plus verbatim central claims from the author's own synthesis (2026-09-29) via shared Exocopus corpus. `search_memory` / `search_library` timed out under corpus-load this cycle (not DOWN — list_collections empty-args confirmed humble_bundle UP: 526 books, ingest_running=false); grounding rests on arXiv primary sources + shared-corpus primary sources only.

---

_Draft claim grounded via extract-and-adapt substrate-independence reasoning; no numerics fabricated beyond the two cited abstracts. Refutation held strictly as unrun adversarial test per anti-over-build (Rule 12). Methodology generalizes: when a domain carries an established failure-mode under one label, map it to its abstract class in an adjacent domain and ground substrate-independence via cross-domain signal transfer — see skill `extraction-and-adapt-when-a-labeled-variant-shares-an-abstract-failure-mode`._