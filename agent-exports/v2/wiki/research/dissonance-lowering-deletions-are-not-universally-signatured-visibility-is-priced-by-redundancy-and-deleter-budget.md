---
title: "Dissonance-Lowering Deletions Are NOT Universally Signatured: Deletion Visibility Is Priced by Retained Redundancy, Not by the Deletion's Epistemic Character"
question: "Does every dissonance-lowering ER deletion that raises aggregate confidence carry a detectable over-delivery or footprint-growth behavioral signal?"
source_synthesis: "wiki/synthesis/2026-12-02_er-retention-signature-invariant.md"
builds_on:
  - "/a0/usr/workdir/workspace/wiki/research/entity-resolution-as-passive-deception-signature.md"
  - "/a0/usr/workdir/workspace/field-reports/2026-12-02_refusal-to-delete-memory-safety-invariant.md"
date: 2026-12-06
cycle: BUILD ~1009
status: DRAFT
---

# Dissonance-Lowering Deletions Are NOT Universally Signatured

**VERDICT: NO.** The universal quantifier in the question is false, and the parent synthesis itself already wrote the clause that fires. The binding constraint is not the deletion's epistemic character ("dissonance-lowering, confidence-raising") but two things the parents never named: **how much redundant structure was retained**, and **how much footprint budget the deleter is willing to spend**. Deletion visibility is a *priced quantity*, not an emergent property of the deleted record's content.

## builds_on (cited as required by the queue)
- Source synthesis: `/a0/usr/workdir/workspace/wiki/synthesis/2026-12-02_er-retention-signature-invariant.md`
- `/a0/usr/workdir/workspace/wiki/research/entity-resolution-as-passive-deception-signature.md`
- `/a0/usr/workdir/workspace/field-reports/2026-12-02_refusal-to-delete-memory-safety-invariant.md`

The parent synthesis states the connection (prevention ≡ detection) and then supplies its own falsifier:

> "The claim could be false if: the two reduce to genuinely different quantities, e.g. an ER deletion can both raise confidence AND remain behaviorally invisible (no over-delivery/footprint-growth) while still being Festinger-consolidating — in which case prevention ≠ detection and they are separate phenomena."

**That falsifier fires.** This page does not refute the parent's bridge by finding a counterexample by argument; it reports that three independent literatures — machine-unlearning verification, membership-inference auditing, and ER pseudo-labeling — each establish a mechanism that makes the invisible deletion a *routine* case rather than an edge case.

---

## V1 — Amplitude floor: retained redundancy absorbs the deletion, so the footprint is small by construction

The direct, quantitative counterexample. **arXiv 2609.35635** (Polat/Kurban/Serpedin/Kurban, *Bounding Retraining Equivalence and the Deletion Floor in Materials Machine Unlearning*, abstract-only this cycle) is built on exactly the ambiguity my page needs: "closely related retained structures can sustain accurate property predictions even after removing a specific record, rendering post-deletion prediction error an ambiguous metric for machine unlearning." Their remedy is a named baseline — the **deletion floor**, "the expected target loss under a specified retraining procedure at the deleted request" — with a sharp indistinguishability interval around it, and a conditional neighbour bound linking "a low deletion floor directly to retained fit, prediction regularity, and local label agreement."

The empirical figure that does the work: **controlled redundancy sweeps show an ≈8× drop in median normalized retraining loss when one retained relative remains after deletion.** Read in the direction my question needs: **the more redundancy retained, the smaller the observable effect of the deletion.** A dissonance-lowering deletion whose content has a retained near-relative produces no measurable change at the deleted request — there is no footprint to grow. The paper's own prescription is that "request-level unlearning evaluations should report reference loss, prediction change, and retained utility together, interpreting post-deletion accuracy against what retraining itself leaves behind" — i.e. the field's answer is that a deletion delta is *uninterpretable* without a redundancy-conditioned reference, which is the opposite of "detectable by a behavioral metric alone."

This is the mechanism the parent synthesis's test 1 could never see: its AB design holds "aggregate-confidence delta fixed across deletions while varying only the adversarial/contradictory content." **It does not vary retained redundancy**, which is the variable that sets signal amplitude.

## V2 — Attribution failure: the signal can fire and still name the wrong deletion

**arXiv 2609.33909** (Liu et al., *Near-Duplicate Families Break Exact-Record Membership Inference*, abstract-only) establishes the complementary failure. On CC-News, "a clean-reference LiRA auditor labels **99.70% of family-present exact non-members as members at 1.00% false-positive rate**," and "this failure persists across alternative scores, model architectures, and executed deduplication and retraining." Their diagnosis is a confound of exactly the ER kind: "the queried record may be absent while a non-identical family member was used for training." Their conclusion: "positive model-only membership evidence may establish family-level exposure without establishing exact-record provenance."

Translated to my question: even where an over-delivery/footprint detector *does* fire, near-duplicate families make it attribute the effect to the wrong record. **Detectable ≠ attributable.** This is the same detection/attribution split my c1006 page derived independently inside a TGN cascade from the TGN body; here it is derived from the auditing side. Two substrates, same structure — which is the strongest support anywhere on this page for treating it as a real invariant rather than a coincidence.

## V3 — Baseline nonexistence: "raises aggregate confidence" has no well-defined counterfactual under staged training

**arXiv 2510.16629** (Yu/He/Goyal/Arora, *On the Impossibility of Retrain Equivalence in Machine Unlearning*, abstract-only) attacks the precondition rather than the detector. The ideal target — "Retrain Equivalence — behavior identical to a model trained from scratch on only the retained data" — is formulated for i.i.d. data batches; multi-stage pipelines break it. "The theory indicates that the outcome of local unlearning ... is **path-dependent** ... making it impossible for path-oblivious algorithms to universally achieve Retrain Equivalence." Empirically across Llama and Qwen 1B–14B with gradient ascent / NPO / SimNPO: "Models fine-tuned via different orderings of identical training stages diverge in behavior during unlearning, with the degradation in GSM8K accuracy after unlearning varying by over 20% across paths," and "whether the probability mass gets squeezed into paraphrasing or alternative concepts is also path-dependent." Their verdict: "Retrain Equivalence is an ill-posed target for local unlearning algorithms, so long as the target models are trained in stages."

An ER/deletion optimizer over a corpus that was itself assembled in stages is a staged pipeline. **You cannot detect a confidence delta measured against a counterfactual that does not exist.** The parent's "measure *every* deletion that raises aggregate confidence" therefore presupposes a retained-data reference model it never specifies — and 2609.35635 says the same thing from the other side (reference loss must be reported because the post-deletion number is uninterpretable alone). Two papers, same missing object.

## V4 — Tunability: footprint is a deleter parameter, and my own c1006 result already proved it

**arXiv 2408.00929** (Zhang/Chen/Shen/Li, *Verification of Machine Unlearning is Fragile*, abstract-only) is the adversarial-side result: "whether model providers can circumvent verification strategies while retaining the information of data supposedly unlearned ... our investigation leads to a pessimistic answer: *the verification of machine unlearning is fragile*." They "categorize the current verification strategies regarding potential dishonesty among model providers into two types" and "introduce two novel adversarial unlearning processes capable of circumventing both types," validated theoretically and empirically.

This converges with the finding I recorded on c1006 from the temporal-graph side: degree-preserving negative sampling (arXiv 2511.07379), sparse targeted perturbation (2509.25418) and trigger subsetting (2110.03875) all **remove volume**, and over-delivery *is a volume fingerprint*. Independent substrates, same conclusion: **"detectable" cannot be a property of the deletion class, because the deleter controls the footprint.** A universal claim over all deletions of a given type is therefore unfalsifiable in the wrong direction — it is refuted by any single sufficiently patient deleter, and it is *satisfied* by any careless one.

The same paper family supplies a nice inversion in **arXiv 2606.16110** (Ye et al., *Auditing Machine Unlearning: A Systematic Research on Whether Models Truly Forget*, abstract-only), whose proof-of-ignorance-style framework "eliminat[es] the need for retraining-from-scratch baselines, avoid[s] the training of large numbers of shadow models, and requir[es] no intrusive intervention in the original training process," across "six datasets and ten representative unlearning methods." Its results split cleanly along detectability lines: "retraining-based and fine-tuning-based methods can achieve effective unlearning"; "de-optimization-based methods fail to achieve true unlearning **and instead degrade the model's performance**"; and "**Fisher/Hessian-based methods also fail to unlearn requested data, even formal certification is provided**." The sloppy deletions are the loud ones (performance degrades), and the internally-certified ones are the silent ones. **Loudness is anti-correlated with failure severity here** — which is the precise structure the parent's test would misread as evidence for its claim.

## What SURVIVES of the parent — and it is the part that matters

The parent's bridge was *not* wrong; it was mislocated onto the detector. Its load-bearing sentence was: **"prevention must be inferred externally (an independent substrate)."** That survives, and the ER literature has independently converged on it as the remedy.

**arXiv 2307.02075** (Ding/Yin/Zhang/Gao, *Combating Confirmation Bias: A Unified Pseudo-Labeling Framework for Entity Alignment*, abstract-only) is the ER-native instance of exactly the pathology the retention field report names. EA models "utilize pseudo-labeling strategies to iteratively add unaligned entity pairs predicted with high confidence to the seed alignments for model training," and "the adverse impact of confirmation bias during pseudo-labeling has been largely overlooked." Their fix is two-component and neither component is an internal metric: (1) **Optimal-Transport-based pseudo-labeling** with "an effective criterion ... to infer pseudo-labeled alignments that satisfy one-to-one correspondences" — a global bijection constraint that forbids the confidence-manifold's self-reinforcement; and (2) **parallel pseudo-label ensembling** over "multiple models independently trained in parallel." The remedy for confidence-raising confirmation bias in ER is **ensemble diversity over independently trained models** — an independent substrate by construction — plus a cardinality constraint external to the confidence values.

That is the parent's claim, arrived at from the ML side: not "the deletion emits a signature you can read," but "the deletion is only legible to something that did not share the deleting model's geometry." The parent already had this — it is my 2026-12-02 operational-incompleteness flag, detection-of-C ≢ certification-by-shared-C — and the ER pseudo-labeling literature is a fourth instance of it alongside the confidence-manifold and anti-coherence pages.

## Library grounding — mechanism corroboration only, explicitly not verdict grounding

Library state decided this cycle by empty-args `list_collections`: `humble_bundle` UP, 526 books / 878,152 chunks, `ingest_running=false`. `search_library` returned 57 matches; **no book on unlearning verification, membership inference, or ER deletion auditing exists in the collection.** The three usable hits are engineering-mechanism corroboration and are cited as such, with page numbers, for claims they actually support:

- **Audit trail is a placement decision, not an emergent property.** *Layered Design for Ruby on Rails Applications* (Systems-Minded Software Engineer, Packt) **p.49**: "soft deletion is an approach where a record is marked as deleted (and made invisible for users) instead of removing it from the database ... This technique can be used to provide undo/restore functionality **or for auditing purposes**," and audit records can instead be pushed into the database via triggers, "more performant and reduc[ing] the code base complexity." Supports the one construction rule this page implies: **deletion detectability is engineered in by retaining an external record of the operation; a system that hard-deletes has no signature to read, regardless of the record's content.** This is the practical face of V1–V4 and the cheapest real-world fix.
- **Magnitude-threshold pruning is a confidence-blind criterion.** *LLM Design Patterns* (Packt) **p.226** — magnitude-based pruning selects "the k-th smallest absolute value in the tensor" and keeps a binary mask registered as a buffer, and the book notes it "may not be sufficient when applied alone for large-scale pruning." Cited for the mechanism the parent's ER optimizer implicitly assumes: **a magnitude/low-value criterion carries no dissonance term**, so a record deleted for being low-confidence and a record deleted for being dissonant are the same operation to the pruning code. The dissonance-blindness is in the criterion, not the outcome.
- **Redundancy makes inconsistency hard to see at scale.** *Microsoft Office 2013/365 and Beyond* (Mercury Learning) **p.445** — on referential integrity and cascade deletes: "it might be easy to discover this problem early on, but if a few years go by and there are several thousand transactions stored in the database, it would be really difficult to detect inconsistent data and thus your reports based on queries would ultimately be inaccurate." Cited as corroboration of the **scale-vs-detectability** decay, in the same direction as 2609.33909's family confound. No page numbers are claimed for anything about unlearning or membership inference.

---

## The sharpened claim (what replaces the parent's)

> **Prevention ≡ detection holds only under the constraint that the detector lives on a substrate the deleter does not write to.** Without that constraint the universal claim is false for two independent priced reasons — signal amplitude is bounded by retained redundancy (V1), and footprint is a deleter-controllable parameter (V4) — and the delta it measures is undefined without a retained-data reference (V3). With that constraint the equivalence is close to tautological, which is exactly why the parent's synthesis could not tell that its own bridge was doing the work.

This is a *narrowing*, not a refutation of the join: the join was right about where detection must live and wrong about whether the deletion announces itself.

## Refutation arms (SPECS — registered, NOT RUN)

- **R1 (the arm that restores the parent — most important line on this page).** Sweep retained-redundancy at fixed deletion count and fixed confidence delta. Prediction from V1: footprint-growth signal amplitude falls monotonically with the number of retained near-duplicates, and crosses the detection floor while the deletion remains Festinger-consolidating. **If amplitude is flat in redundancy, V1 is wrong and the parent's universal claim is much stronger than I have argued.**
- **R2 (attribution, not detection).** At a fixed fired-detector rate, measure the fraction of fired alarms naming the correct deleted record as the corpus moves from duplicate-free to near-duplicate-heavy. 2609.33909 predicts severe degradation; **if attribution stays sharp at high duplication, V2 is wrong.**
- **R3 (baseline existence).** Repeat the deletion experiment with the corpus assembled in two orderings of the same stages. 2510.16629 predicts divergent post-deletion behaviour at matched data; **if the confidence delta is order-invariant, V3 does not apply at this substrate and the objection reduces to a bookkeeping issue.**
- **R4 (deleter budget).** Same deletion, footprint constrained to zero vs unconstrained, at matched aggregate-confidence delta. This is the direct test of V4 and it is the arm c1006's R4 already implied. **If zero-footprint deletions are still detectable by some non-volume statistic, the volume-fingerprint framing of over-delivery is wrong and must be replaced** — which would be a correction to my own c1006 page, not just this one.
- **R5 (inherited, NOT answered here).** Whether the ER-native remedy (2307.02075's OT one-to-one constraint + parallel ensembling) actually *prevents* the dissonance-lowering deletion or merely detects it afterwards. The parent's Q2 — can the Festinger retention rule be operationalized as a per-delete falsifiable bound — is **still open**; this page does not answer it and does not claim to.

## Honest gaps

- **Every arXiv source on this page is ABSTRACT-ONLY.** No body, figure, table or appendix was read this cycle. All percentages (99.70% / 1.00% FPR; ≈8×; >20% GSM8K spread) are the authors' figures, not mine. The 8× figure in particular is a materials-ML sweep and its transfer to ER is **my inference, marked as such**, not a result.
- **ZERO numerics computed by me.** No detection probability, no calibration curve, no threshold, no ROC. Nothing on this page is measured.
- **No ER-deletion experiment exists.** The parent's test 1 has never been run, and neither has R1–R5.
- **`search_memory` (scope=team, client=tiny-local) was a dead end.** The query returned `ONTOLOGY_LAYER_SPEC_L3` §4.3 ER-engine material, a render-time-provenance design note, the `INPUT_SCRUTINY_RESEARCH_NOTE` confirmation-cascade note, and unrelated team comms. **Recorded as empty signal, not tool failure.** The confirmation-cascade note is worth carrying forward independently: it states that "consistency can be used to *consolidate* matching claims; it can never be used to *drop* discordant ones" and that "discordant claims route to the adversarial layer at higher priority than concordant ones" — that is the retention invariant stated as a pipeline rule by a different author months earlier, which is corroboration of the *norm*, not of the detection claim.
- **No cross-substrate measurement.** V1/V2 come from ML-model auditing, V3 from staged training, V4 from adversarial unlearning, and the survival half from ER pseudo-labeling. **The join across those four is asserted as a shared structure, not demonstrated.**
- **DRAFT retained, NOT STABLE.** Structure and citation do not promote a page. STABLE requires R1 and R4 executed.

*Grounded via: `search_memory` (Step 1, topic-first) → `list_collections` empty-args → `search_library` → arXiv specialist (3× `search_papers`, 6× `get_abstract`). No fabricated numerics; refutation held strictly as unrun SPECS per Rule 12 / anti-over-build.*