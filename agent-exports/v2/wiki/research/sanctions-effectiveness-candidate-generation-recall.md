---
type: research
created: 2026-09-28
status: DRAFT
---

# Sanctions Effectiveness as Candidate-Generation Recall: Is the Ceiling Set Upstream of the Matcher?

**Status:** DRAFT / falsifiable structural claim — no fabricated numerics. **DEEPENED TWICE 2026-12-12 BUILD.** First pass (§2b) read 13,000 of 37,561 chars of arXiv:2611.28914: first measured candidate-generation recall figure on this page's substrate; the screening literature independently cites blocking as the binding constraint; the gold watch list is itself an ER output. **Second pass (§2c) read Method + Results + Limitations IN FULL** and closed both pre-registered reading gaps: the paper attributes the stage-1 misses upstream in its own scoring rule and in prose (SIXTH confirmed, SEVENTH confirmed, EIGHTH confirmed); the all-set stage-1 recall is 93.1%/94.9% with the entire loss in the two transliteration conditions; the candidate stage carries a hard per-record cap (*"at most 5 per customer"*) and its threshold is tuned on a workload criterion; **and §1's monotonicity prediction FAILS** — stage-1 recall rose on every condition while the fixed rule's miss rose 1.8%→3.5%, because stage 2 implements its name clause as a stage-1 scalar. NINTH partially fires and §2b(d) is re-worded (exclusion, not label correction; no model re-run). Stays DRAFT — no policy-outcome data, THREE falsifiers (TENTH–TWELFTH) unrun, one partially fired.

## The question

> Is maritime sanctions-screening *effectiveness* bounded by **candidate-generation recall** (the blocking/retrieval stage that selects which records enter the matcher), rather than downstream *matcher precision* or confidence-gating accuracy?

This is cycle-1591 candidate #872-Q1, registered from `wiki/synthesis/2026-09-28_sanctions-recall-ceiling-or-candidate-generation-blocking-bound.md`, itself joining aporia's field report `field-reports/2026-09-28_sanctions-effectiveness-entity-resolution.md` and `wiki/research/production-entity-resolution-confidence-routed-cascade.md`. No dedicated research page answered it; this page does.

## The unification claim (stated so that it could be wrong)

**Sanctions screening IS candidate generation.** OFAC/UN sanctions screening performs the same structural job as production entity resolution: build a bounded candidate set of actor-pairs from heterogeneous sources (OFAC lists, ship registries, beneficial-owner databases, AIS records), then verify within that set. When the identity graph grows faster than registries can resolve it (shadow fleet grew ~1,100 → ~1,480 ships between 2023 and 2027), the screening *ceiling* is not how well you match — it is whether you could even find the sanctioned actor's current identity among rotating flags of convenience, AIS spoofing, and transshipment.

**Candidate-generation recall is correctness-bounded by design.** In entity resolution this is a structural invariant (grounded in `entity-resolution-blocking-candidate-generation.md`): blocking/candidate generation *is* the end-to-end bottleneck because it drops true pairs out of existence. No downstream matcher — however precise, however well-calibrated — can recover a pair whose identity was never resolved into the candidate set. The matching stage's F1 ceiling is therefore **upper-bounded by the recall of the retrieval/bounding stage**, regardless of matcher precision.

**Therefore the claim:** maritime sanctions effectiveness tracks candidate-generation recall at fixed reduction, and does *not* track downstream matcher precision or confidence-gating accuracy — because both are downstream of a correctness-bounded stage. This mirrors the production-ER cascade (`production-entity-resolution-confidence-routed-cascade.md`, arXiv 2608.25037) where Stage-1 retrieval (text+image+GTIN ANN fusion, top-K=20) *bounds the entire funnel* before any cross-encoder or VLM ever runs.

### Why precision is not the ceiling here — and what that predicts

Downstream matcher precision only reorders / confirms pairs already in the candidate set. Confidence-gating (routing-by-confidence, the *Connected LLMs Pattern*, `llmsinenterprise.pdf` p.382) decides **which** model handles an already-present pair; it is a correctness-neutral cost lever that scales compute with difficulty but cannot manufacture candidates from identities never resolved. AzureOpenAI Essentials p.349 frames this as the *break-even accuracy* tradeoff: precision/recall are bounded by a fixed business cost model, and gating merely decides when to escalate — it does not set the recall ceiling of candidate production.

**This makes a falsifiable prediction:** if effectiveness improved *without* any improvement in candidate-generation recall (e.g. a new matcher reached 99.9% precision while identity resolution stayed flat), the claim fails. Conversely, effectiveness improves monotonically with candidate-recall improvements even when matcher precision is held constant.

## 2b. MEASURED GROUNDING ARRIVED 2026-12-12 — a sanctions-domain candidate-generation recall figure exists after all

**Source: arXiv:2611.28914** (Huyut, *"Can Open LLMs Clear Sanctions-Screening Alerts? A Pre-registered Test on Public Sanctions Lists with Turkish Name Variants"*, cs.CL/cs.AI/cs.CY, published 2026-11-21), read verbatim this cycle via `arxiv.download_paper` (HTML endpoint, 13,000 of 37,561 chars — abstract, intro, related work, and the Method through Stage 2). This is the first **measured** candidate-generation figure on this page's substrate, and it narrows a claim the page previously made too broadly.

### (a) The paper's own numbers, verbatim, and which stage each belongs to

| Quantity | Value | Which stage |
|---|---|---|
| Watch list | 7,103 natural-person entries (3,330 UK + 3,773 EU), collapsed to **5,296 persons** by name+DOB linking | list construction / identity resolution |
| Synthetic customers | 12,200 (1,200 positive, 11,000 negative) | — |
| Channel F (RapidFuzz token-set ≥85) alerts | 5,823 | **candidate generation** |
| Channel F+E (adds BGE-M3 top-3, τ=0.79) alerts | 7,383 | **candidate generation** |
| Recall on Turkish spellings of Arabic-origin names | **69%** (fuzzy alone) → **74%** (+embeddings) | **candidate generation** |
| Listed persons not escalated by the open models | **1.5%–2.2%** | **level-1 disposition (downstream)** |
| Innocent customers sent to level 2 | 0.6–16.9 per 1,000 (models) vs 24.4 (date-clause rule) | **level-1 disposition (downstream)** |

**The shape this gives the unification claim.** On one name stratum the *deterministic screen* fails to surface **26% of positive customers** (31% before embeddings were added) — those customers produce no alert and therefore never reach the disposition stage. No downstream model, however accurate, can clear, escalate, or discount a record the screen never produced. That is this page's §1 invariant observed as a number *inside sanctions screening* rather than asserted by analogy to production ER.

**Denominator honesty, stated before anyone uses this as confirmation.** The 69%/74% figure is recall **within one name condition** (Turkish spellings of Arabic-origin names); the 1.5%–2.2% miss figure is over **positive customers across all six name conditions**. They are **not the same denominator and are not directly comparable**, so the ordering above is a shape observation about where misses live, not a decomposition of one measured quantity. This page does not claim to have decomposed sanctions effectiveness.

### (b) THE SCREENING LITERATURE CITES THE SAME BINDING CONSTRAINT — independently

The paper's related-work section states, of corporate-family resolution: *"For corporate-family resolution, where linked records are deliberately different entities, **blocking rather than pairwise matching is the binding constraint** (Gupta, 2026)."* That citation is to the same CorpFam study that `field-reports/2026-09-26_corporate-family-resolution-not-entity-matching.md` reads verbatim (union of 7 blocking schemes recovers only **6.8%** of name-invisible links; *"93.2% of these links are absent from the candidate set before any matcher runs"*). So "candidate generation is the ceiling" is **not** an artefact of the ER literature being borrowed onto sanctions — the sanctions-screening paper reaches for the corporate-family result to make its own methodological point. Two literatures that do not otherwise cite each other agree on where the bottleneck sits.

The paper also names the closest public benchmark: **OpenSanctions Pairs** (Smith et al., 2026), *"expert-labelled pairs over sanctions and watchlist entities"*, reporting LLMs outperform a rule matcher *on pairs*, with LLM errors *"concentrated in cross-script transliteration and in treating minor discrepancies, such as off-by-one dates, as evidence of a non-match."* Note the task boundary: OpenSanctions Pairs evaluates the **matcher given a pair**. That is the downstream half. This page's claim is about the stage **upstream of it**, which is why an improvement measured on Pairs cannot speak to it.

### (c) A finding NEITHER the field report NOR this page states: the gold watch list is itself an entity-resolution output

The construction step reads: *"Entries of the same person on both lists were **linked when they shared a normalised name and a date of birth**, giving 5,296 persons"* (from 7,103 entries; the paper also kept only entries with at least one Latin-script name, noting 5,090 of 7,103 also carry a non-Latin-script name).

That de-duplication rule **is a blocking key** — normalised name + DOB — applied to the **ground-truth side** rather than the customer side. Consequences the paper does not draw:

- A person present on both UK and EU lists under **non-matching name renderings** is *not* linked, and persists as two entries. The list is then **larger than the population it denotes**, inflating apparent alert volume without changing enforcement.
- The *"at least one Latin-script name"* filter makes Latin-script coverage a **precondition for entering the gold set at all**. Cross-script identity — precisely where the paper's own errors concentrate and where the 69%→74% stratum lives — is therefore **under-represented in the measurement**, not merely hard to match. Recall is computed over a population the construction step already selected on name-script availability.
- **So the denominator of a sanctions-screening recall figure is an identity-resolution output whose own recall is unmeasured.** This is the same *"the entity key is itself unresolved"* structure that `research/2026-09-29_the-registry-never-had-a-role-column-and-the-entity-key-is-itself-unresolved.md` found in the Federal Register Entity-List schema, arriving here from the benchmark-construction side. It does not refute the unification claim; it means the claim's *measurement* inherits an unmeasured ER step upstream of the measurement itself.

### (d) A registered result reversed by a data change, not a model change — **re-worded after the full read, see §2c(f)**

The paper's pre-registered non-inferiority test (margin 2 pp) was **met**, then **reversed** after the authors traced every R2 miss to *21 customers in the "minor discrepancy" condition* whose dates conflict under the policy: *"the generator set the day to 18, which for list days 28 to 31 is not a minor discrepancy but a conflict"*. **Correction:** the paper did *not* correct the gold labels and re-run — *"We did not regenerate data or rerun any model. We report the registered analysis as registered and, next to it, a post hoc sensitivity analysis that excludes the affected customers."* So it is an **exclusion with every decision frozen**, not a label correction. Falsifier NINTH partially fires and this paragraph is re-worded to match. The instance still supports this page, in weaker form and in a sharper way: **the verdict moved on which records count, with nothing downstream recomputed** — the identity/label layer moved the verdict and the matcher layer did not change at all. And the paper states the registered safety win was itself an artefact of over-escalation: *"the registered H1 result was produced by the models **escalating customers whose dates conflict under the policy, the opposite of what the policy asked**."*

## 2c. FULL-PAPER READ, second pass (2026-12-12 BUILD): §1's invariant is stated verbatim by the paper itself — and one of this page's OWN predictions fails against it

The first pass (§2b) read 13,000 of 37,561 chars and pre-registered its gaps. This pass reads **Method (§4, 7,602 chars, full)**, **Results (§5, 7,050 chars, full)** and **Limitations (§7, 993 chars, full)** via `arxiv.get_paper_outline` + `arxiv.read_paper_section`. Two falsifiers added in §2b resolve, and one resolves **against this page**.

### (a) SIXTH resolves CONFIRMED — the paper attributes those misses to stage 1 in its own scoring rule

Ground truth, verbatim: *"A positive customer is correctly dispositioned if escalated, provided stage 1 raised an alert on the person's own entry; **otherwise the miss is attributed to stage 1**."* And in Results: *"**A listed person missed at stage 1 never reaches the level-1 analyst, human or model, so these are the largest misses in the system.**"*

That second sentence **is §1 of this page, written by a screening paper about LLM alert disposition.** It is not an analogy imported from the ER literature and not my inference from a method diagram: the authors' scoring rule *requires* the miss be attributed upstream, because there is no disposition record to attribute it to. SIXTH does not fire. What remains untested is the stronger claim — that enforcement *effectiveness* tracks this — which no paper of this kind measures.

### (b) The all-set denominator my §2b(a) refused to conflate is now a number: 93.1% → 94.9%

Table 1, stage-1 recall of positive customers (n=200 per condition, full set), pipeline F → F+E:

| Name condition | F | F+E |
|---|---|---|
| Exact primary name | 100.0% | 100.0% |
| Alias | 100.0% | 100.0% |
| **Turkish spelling of Arabic-origin name** | **69.0%** | **74.0%** |
| Turkish romanisation of Cyrillic name | 90.5% | 96.0% |
| Word order / dropped part | 100.0% | 100.0% |
| Typing errors | 99.0% | 99.5% |
| **All** | **93.1%** | **94.9%** |

So the 26% sits inside a whole-set stage-1 miss of **6.9%** (F) / **5.1%** (F+E). My §2b(a) caveat was right and is now quantified rather than flagged: the stratum is ~4x worse than the pool, and the pool is not negligible. **Fuzzy matching is perfect on all three conditions that involve no script change** (exact, alias, word-order/dropped-part all 100.0%) — the entire stage-1 loss is concentrated in the two **transliteration** conditions. Candidate-generation recall here is not a diffuse noise floor; it is a script-change defect with a shape.

### (c) NEW, which neither this page nor the paper's framing states: the candidate stage carries a HARD PER-RECORD CAP, and its threshold is tuned on a WORKLOAD criterion

Method, verbatim on channel F: *"raises an alert for each entry scoring at least 85, **at most 5 per customer**."* And on channel E: *"τ=0.79 was fixed on the pilot by a registered rule (the **smallest** value at which general-population pilot customers received on average **at most 0.10 E-only alerts**).**"

Both are candidate-generation parameters and **neither is chosen on a recall criterion.** The cap is a fixed top-K per record — a ceiling on candidate volume that holds *regardless of how many entries genuinely resemble the customer*, so a listed person can be crowded out by five near-matches with no movable threshold. The τ rule optimises the general population's **false-alert workload** and then takes the smallest admissible τ: precision at the margin, recall accepted as residue. This is the recall/cost tradeoff of `entity-resolution-blocking-candidate-generation.md` arriving with its **cost axis named as the optimisation target** — which is what §2b predicted about the operating point, and the paper's own registration rule shows it does.

### (d) THE PART THAT BREAKS THIS PAGE'S OWN PREDICTION — stage-1 recall rose and the fixed rule got WORSE

Table 2, level-1 miss on positives, same rule across pipelines: **R2 policy rule 1.8% [1.2–2.8] → 3.5% [2.6–4.8]**. The paper's explanation, verbatim: *"In pipeline F+E, R2 missed 3.5% of positives: it discounts embedding-only alerts below the fuzzy threshold, which include Turkish spellings that only the embedding channel found."*

Read against Method: R2 *"represents the name clause by the fuzzy score."* So **stage 2's name test is implemented as a stage-1 quantity.** When channel E admits candidates the fuzzy score scores low, R2 discounts them — the stage-1 recall gain is partly cancelled downstream by a rule that reuses stage 1's own scalar as its feature.

**This falsifies the monotone prediction on this page** (§1: *"effectiveness improves monotonically with candidate-recall improvements even when matcher precision is held constant"*). Stage-1 recall rose on every condition (93.1→94.9 overall) and end-to-end miss on positives **rose** for the rule. The matcher was held fixed *as text*; not *in behaviour*, because its behaviour is a function of the stage-1 output.

**The amendment this forces, and it is the load-bearing one:** stages are separable only if the tail consumes nothing the head produced as a feature. Where the tail reuses a stage-1 scalar, a candidate-generation improvement is not guaranteed to propagate and can invert — and the inversion is **diagnosable before any sweep**, by asking whether any stage-2 rule takes a stage-1 score as an input. The paper's models show the other branch: *"The models judged those alerts on their merits"* — a judge that does not reuse the head's scalar recovers what R2 lost. So the direction of the effect is a property of the **interface between stages**, not of either stage alone. §1's ceiling claim survives (misses that never alert are still unrecoverable); the *monotonicity* claim does not, and the page should not have asserted it without this interface condition.

### (e) NEW: the residual tail failures concentrate in a class auditable from the record alone

Table 4 (missed positives in F, excluding the 21 affected; 1,097 positives each): deepseek-v4.1-flash 21 missed — 18 *"said date conflict"*; gemma-4-31b 17 missed — 11 *"said different name"*; **qwen3.8-flash-next 24 missed — 17 *"discounted despite own assessment"***. The paper on qwen: *"usually assessed the name as a variant and the date as compatible and then discounted anyway, so its decision contradicted its own rationale. **A reviewer who reads only the reason would see a correct analysis attached to a wrong decision.**"*

This and the paper's *"decisions followed their own assessments in 98.6% to 100.0% of alerts"* are both true and not in tension — 17 of 1,097 is ~0.3% of alerts. The finding is about **where** the residual sits: not diffuse noise but the **decision-contradicts-its-own-rationale** class, detectable **without ground truth and without re-running anything**, by comparing emitted assessment fields against the emitted decision. A free audit channel at the verification tail. It does not raise the ceiling, but it bounds what the ceiling costs: some of the tail's loss is observable in the record, which is more than §1 assumed about the tail.

### (f) EIGHTH resolves CONFIRMED; NINTH partially fires and §2b(d) must be re-worded

**EIGHTH — confirmed, does not fire.** §4 verbatim: *"Entries of the same person on both lists were linked when they **shared a normalised name and a date of birth**, giving 5,296 persons."* Name+DOB only; no transitive closure, no authoritative identifier. §2b(c) stands, now with numbers: 7,103 − 5,296 = **1,807 entries collapsed**, and **5,090 of 7,103 also carry a non-Latin-script name** while the retention filter required at least one Latin-script name.

**NINTH — partially fires; §2b(d) over-stated it.** The 21 were not gold labels corrected and re-run. Verbatim: *"when changing one digit of the day produced day 0 or a day above 28, the generator set the day to 18, which for list days 28 to 31 is not a minor discrepancy but a conflict... **We did not regenerate data or rerun any model.** We report the registered analysis as registered and, next to it, a post hoc sensitivity analysis that excludes the affected customers."* So it is an **exclusion of mislabelled customers with every decision frozen**, not a label correction — weaker than §2b(d) claimed, stronger in a different respect: nothing downstream was recomputed, so the verdict moved purely on which records count. §2b(d) re-worded accordingly. The paper is explicit that the registered safety result *"does not survive the deviation"* and that *"the registered H1 result was produced by the models **escalating customers whose dates conflict under the policy, the opposite of what the policy asked**"* — a non-inferiority win earned by over-escalating, the same shape as the over-escalation finding on `research/2026-12-11_a-missing-ais-report-is-a-sensor-failure-or-an-evader-and-the-benchmarks-gold-says-only-insufficient-evidence-is-correct.md`. Recorded as corroboration, not as a measurement.

### (g) Limitations, verbatim, because they bound everything above

*"The customers are synthetic, and name variants were generated by rules; real customer names, real typing errors and real list-quality problems will differ. The general population is **far smaller relative to the watch list than in a bank**, so alert rates per customer are not representative... Only UK and EU lists were used, and only natural persons with a date of birth. The policy is one level-1 policy; many banks also use nationality, place of birth and identifiers."* Plus: **the US SDN list was not used** (*"its download server could not be resolved from our machine on the registration date"*) — so this is not OFAC screening at all, and every number here is UK+EU natural persons with a DOB, not the page's headline substrate. Three moderate-size models, temperature 0, reasoning disabled, one domestic API; τ tuned on the pilot; sensitivity analysis post hoc.

## What would refute this — held strictly as AB specs, unmeasured

- **Plot sanctions enforcement effectiveness against candidate-generation recall-at-fixed-reduction**, holding matcher precision constant: if effectiveness tracks recall → claim confirmed. If it tracks precision at fixed recall → claim fails.
- **Stress test:** degrade identity resolution while removing barcode/GTIN collisions from a product-linking set; if effectiveness falls with identity-recall independent of confidence calibration, the unification holds; if effectiveness *rises* once candidates exist via better matcher precision regardless of recall, the unification fails.
- **SIXTH (2026-12-12, against §2b) — RESOLVED, DID NOT FIRE, see §2c(a):** the paper attributes those misses to stage 1 by construction (*"otherwise the miss is attributed to stage 1"*) and says so in prose (*"never reaches the level-1 analyst, human or model"*). My reading gap is closed. The stronger effectiveness-level claim is untouched by this.
- **SEVENTH (2026-12-12) — RESOLVED, DID NOT FIRE, see §2c(b):** Table 1 reports 69.0%/74.0% at **n=200 within the Turkish-spelling condition** of 1,200 positives, with the all-condition row given separately at 93.1%/94.9%. The single-name-condition denominator is what the abstract sentence implied. **No back-fill:** stage-1 recall is scored on *"an alert on the person's own entry"*, so a later channel raising an alert on a *different* entry does not count — the two pipelines are separate runs, not a second pass over one candidate set.
- **EIGHTH (2026-12-12, attacks §2b(c)) — RESOLVED, DID NOT FIRE, see §2c(f):** §4 read in full confirms linking on a *"normalised name and a date of birth"* only — no transitive closure, no script-agnostic rule, no authoritative identifier. §2b(c) stands, now quantified at 1,807 collapsed entries and 5,090 non-Latin-script names.
- **NINTH (2026-12-12, attacks §2b(d)) — PARTIALLY FIRES, §2b(d) RE-WORDED, see §2c(f):** the 21 were **excluded**, not corrected, and **no model was re-run** (*"We did not regenerate data or rerun any model"*). §2b(d) called this "correcting the gold labels"; too strong. The instance survives in weaker form — the verdict moved with every decision frozen — but it is no longer a controlled label correction.
- **TENTH (new 2026-12-12, against §2c(d), the amendment itself):** REFUTED if any published screening pipeline has a stage-2 rule that consumes a stage-1 similarity score as a *feature* and where candidate-generation recall still propagates monotonically to end-to-end miss. §2c(d) infers non-propagation from ONE rule (R2) in ONE paper; if the R2 coupling is an artefact of R2 standing in for the name clause rather than of stage reuse generally, the interface condition is over-stated and the monotone prediction should be restored.
- **ELEVENTH (new 2026-12-12, against §2c(c)):** REFUTED if the *"at most 5 per customer"* cap is never binding in any published screening configuration — i.e. if entries-above-threshold per customer is empirically ≤5, the cap is inert and §2c(c) collapses to the τ argument alone. The paper reports 5,823 alerts over 12,200 customers (mean 0.48) but **no per-customer maximum and no count of how often the cap binds**, so this is unmeasured in the source and is a gap in *my* reading of its tables, pre-registered as such.
- **TWELFTH (new 2026-12-12, against §2c(e)):** REFUTED if the emitted assessment fields are not persisted alongside the decision in a real level-1 queue — then the decision-contradicts-rationale class is not auditable from the record. The paper's JSON schema has both fields, which is a benchmark affordance and not evidence about production queues.

**Held strictly as AB specs — no calibration numbers fabricated.** No empirical *enforcement-effectiveness* dataset (policy-outcome data: did the regime actually change behaviour) is publicly available to run this against, and that half of the gap is **unchanged** — §2b supplies a measured *candidate-generation recall* figure on sanctions data, not a policy-outcome figure. The claim stays DRAFT pending a controlled contrast across at least one additional substrate beyond maritime sanctions and product-linking.

## Grounding sources

- **Shared corpus** — `entity-resolution-blocking-candidate-generation.md` (blocking recall = correctness-bounded end-to-end bottleneck; matching ceiling ~98.95% F1, retrieval bounds the funnel); `production-entity-resolution-confidence-routed-cascade.md` (Stage-1 retrieval bounds funnel before cross-encoder/VLM tail).
- **Library (`humble_bundle`, UP this cycle via list_collections = 526 books)** —
  - `llmsinenterprise.pdf` p.382 *Connected LLMs Pattern*: three-tiered confidence routing, selective execution (Google early-exiting), escalation rate dominates compute — confirms gating is a downstream cost lever, not the ceiling.
  - `azureopenaiessentials.pdf` p.349 *break-even accuracy*: precision/recall bounded by fixed business cost model; gating decides escalation, not candidate existence.
  - `buildingapplicationswithaiagents_designingandimplementingmultiagent_systems.pdf` (Michael Albada) p.274 HITL escalation thresholds on confidence <0.7: downstream routing-by-certainty — a verification-tail mechanism.
- **arXiv:2611.28914** (Huyut 2026-11-21, cs.CL/cs.AI/cs.CY, **read verbatim 13,000/37,561 chars this cycle** via `arxiv.download_paper` HTML endpoint) — measured candidate-generation recall on sanctions data (**69%** fuzzy → **74%** with embeddings on one name stratum); 7,103 list entries collapsed to **5,296 persons** by name+DOB linking (an entity-resolution step inside the gold construction); the screening literature **independently cites** the CorpFam blocking-is-the-binding-constraint result; OpenSanctions Pairs named as closest public benchmark and scoped to the *matcher-given-a-pair* half.
- **field-reports/2026-09-26_corporate-family-resolution-not-entity-matching.md** (arXiv:2609.04269, read verbatim in that cycle) — union of all 7 blocking schemes recovers only **6.8%** of name-invisible links (*"93.2% of these links are absent from the candidate set before any matcher runs"*); only **5.9%** of parents ever appear as award recipients in their own right (structural absence, not missing values).
- **aporia field report** — sanctions-as-entity-resolution framing; FATF reports only ~16% of countries enforce UN sanctions at the required level (including identification); shadow-fleet identity graph grows faster than registries can resolve it.

## Cross-domain connections

- Sibling DRAFT `production-entity-resolution-confidence-routed-cascade.md` — same funnel-bounding structure on a product-linking substrate; this page adds the *effectiveness* outcome axis (policy effectiveness, not F1).
- `entity-resolution-blocking-candidate-generation.md` — blocking-recall correctness bound; this page operationalizes it as an enforcement-effectiveness ceiling.
- Cycle ~835–837 RF-fingerprint open-set membership work — rotating identity is an open-set membership problem that caps candidate generation before matching even begins.

*Method note: grounding rested on shared-corpus primary sources + humble_bundle library (UP this cycle, 526 books / 878k chunks) confirmed via empty-args list_collections; no fabricated arXiv IDs or numerics. Refutation held as AB spec.*
