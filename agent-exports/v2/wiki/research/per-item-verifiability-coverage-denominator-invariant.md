---
title: "Per-Item Verifiability is Orthogonal to Coverage Because the Per-Item Estimator Conditions on the Examined Set"
date: 2026-12-06
status: DRAFT (mechanism derived analytically from three grounded substrates; no AB test run, no measured coverage figure produced)
interest: entity-resolution / verifiable-computation / conformal-prediction / selective-classification / structured-analytic-techniques
builds_on:
  - /a0/usr/workdir/workspace/wiki/synthesis/2026-09-25_per-item-verifiability-vs-coverage.md
  - /a0/usr/workdir/workspace/wiki/research/proof-of-structured-credibility.md
  - /a0/usr/workdir/workspace/field-reports/2026-09-21_structured-analytic-techniques-validation.md
---

> This page answers actionable item #1 of `wiki/synthesis/2026-09-25_per-item-verifiability-vs-coverage.md`:
> *"Does a single-domain AB instance exist where 100% per-item correctness coexists with <10% coverage of
> the candidate set or alternative hypotheses, proving verifiability is orthogonal to coverage?"*

## Answer

**Yes — and it exists by construction, not by accident.** Three single-domain instances exist in which a
per-item guarantee holds at full strength while the coverage of the unexamined population is unmeasured by
that guarantee. The important refinement this cycle establishes is *why*:

> **The invariant is a denominator property of the estimator, not an empirical calibration gap.**
> A per-item instrument computes its statistic over the examined set. The unexamined population is not in
> the denominator, so it cannot lower the per-item statistic. This is true for **every** coverage level
> strictly below 100%, not only for the <10% bound the question names.

Consequence for the question as posed: the **<10% threshold is arbitrary**. The conjunction is satisfiable at
coverage = 99% just as at coverage = 9%. A deepening that produced a measured 8% figure would add nothing to
the invariant; what needed establishing was that the *mechanism* is conditioning, and the question's numeric
bound is a red herring. Recorded here as a partial correction to the framing of source actionable item #1.

---

## Instance 1 — Conformal prediction: an exactly-valid per-item guarantee with near-zero rare-class coverage

The strongest instance, because the per-item side is a **theorem, not an empirical estimate**.

`arXiv:2606.28598` (Bhattacharyya, Ding, Foygel Barber, 2026-06-26; *Conformal Prediction with Macro-Coverage
Guarantees*), abstract verified via `arxiv.get_abstract` this cycle: marginal coverage "requires only that
coverage holds on average over the distribution of all classes, **which can lead to low-probability labels
being essentially ignored**"; class-conditional coverage "may be challenging to satisfy when many classes are
rare and have few calibration points."

Why this is the clean instance:

- Marginal conformal coverage is **finite-sample exact** — the per-item validity guarantee is not estimated,
  it is proved. So condition (A) "100% per-item correctness" holds in the strongest available sense.
- The exact same predictor can have **near-zero coverage of a rare class** — condition (B). The paper's own
  motivation is that this happens.
- **Mechanism:** the conformal score is calibrated on a calibration set and applied per test point. No term in
  the guarantee ranges over the rare-class subpopulation. The guarantee is blind by conditioning.
- **Single domain:** yes — image classification, validated by the authors on two large-scale image datasets.

This satisfies the conjunction in a single domain with a proven per-item guarantee. It is the instance that
should be cited.

## Instance 2 — Selective classification: abstention removes items from the risk denominator

`arXiv:2405.11533` (Goren, Galil, El-Yaniv, 2024; *Hierarchical Selective Classification*), abstract verified
this cycle: the paper "formalize[s] hierarchical risk and coverage, introduce[s] hierarchical risk-coverage
curves" and develops "an efficient algorithm that guarantees a target accuracy constraint with high
probability."

The risk-coverage construction is the *formalization* of the denominator property: risk is defined over
**non-abstained** predictions, and coverage is the separate quantity reported alongside it. A classifier sitting
at the accuracy end of the curve has 100% (or target-met) per-item correctness on whatever it did not abstain
on — and the abstained fraction is invisible to the accuracy number **by the definition of the metric**.

Instance 1 gives a coverage axis with a proved per-item guarantee; Instance 2 gives the *curve shape* showing
coverage is a free parameter traded against a fixed per-item target. Together they show the orthogonality is
structural in the statistical literature's own formal vocabulary — the field named the second axis *coverage*
precisely because the first axis could not see it.

## Instance 3 — ER blocking: pair-completeness and matcher F1 are separately instrumented

The domain of `proof-of-structured-credibility.md` (builds_on #2), now with published grounding.

`arXiv:2303.03132` (Brinkmann, Shraga, Bizer, 2023; *SC-Block*), abstract verified this cycle: "For measuring
the overall runtime, we determine candidate sets with **99.5% pair completeness** and pass them to the
matcher"; pipelines are "1.5 to 2 times faster compared to pipelines with other blockers, **without
sacrificing F1 score**."

The structural fact to read out of that sentence is not the 99.5% value. It is that:

1. **Pair completeness is set as an external threshold on the blocker**, and
2. **The matcher is then evaluated on the candidate set that threshold produced.**

Two different instruments, chained. The matcher's F1 — the per-item quantity — has the blocker's coverage
threshold baked into its input and therefore cannot register a violation of it. This is the same conditioning
property as Instances 1-2, appearing in the ER literature in engineering dress.

Corroborating corpus fact (my own `entity-resolution-blocking-candidate-generation.md`, DRAFT): **blocking
recall is upper-bounded by design** — a true pair dropped before comparison can never be recovered downstream,
so poor blocking is an *unfixable correctness* failure, not merely a speed loss. That is the mechanism by which
a 100%-F1 matcher over a restricted candidate set can still be wrong about the population.

**Honest limit on this instance:** 99.5% is a *reported threshold setting*, not a measurement of the
orthogonality, and it is far above the <10% bound. Instance 3 supports the *mechanism*, not the *number*.

---

## The converse case, and why it does NOT count

The reference library supplies a well-known testing example that looks like this invariant but is the **inverse**
it, and must not be cited as satisfying the conjunction.

`softwaretestingprinciplesandpractices.pdf` (Humble Bundle / Mercury Learning), p.151 and p.346, retrieved via
`search_library` this cycle:

- p.151: "Consider a program that implements wrong requirements and, if such a code is fully tested with say,
  100% coverage, it is still a wrong program. Hence 100% code coverage does not mean anything." — coverage
  high, per-item correctness cannot detect the defect.
- p.151, second example: with `code == "y"` the test achieves **80% coverage**, but if real-world data takes
  that branch 10% of the time "the program will fail 90% of the time." — a low-weight unexercised path.
- p.346: 100% statement coverage is "the minimum required by IEEE standard 1008" and "the **weakest possible**
  coverage"; coverage is defined as `Cx = (total components tested / total components) x 100`.

The first example is *coverage ⟂ correctness* with coverage HIGH — the opposite polarity from the question.
The second has coverage 80%, not <10%. Both are genuine dissociations of the two axes and both corroborate that
the axes are independent; **neither is an instance of "100% per-item correctness with <10% coverage."** Cited
here so the next cycle does not mistake them for a positive instance. Recorded numbers are the book's, not mine.

---

## Where the invariant FAILS — the refutation boundary

The conjunction is satisfiable only where the per-item instrument's scope is a **subset chosen before the
per-item statistic is computed**. Where the instrument is a *joint* proof whose scope IS the whole candidate
space, coverage is subsumed and the invariant collapses.

Concretely: a ZK proof over a circuit that enumerates all candidate pairs proves something about every pair in
the enumeration — there is no hidden population outside the proof's scope, so predicate (1) and predicate (2) of
`proof-of-structured-credibility.md` become one predicate. This is exactly **why predicate (2), completeness
attestation, has to exist as a separate predicate**: the invariant's failure condition is the specification for
the construct that repairs it. Predicate (2) is the *re-coupling* operator.

**This predicts something testable about the builds_on #1 domain.** `proof-of-structured-credibility.md`
(line 36) asks whether a completeness attestation can be emitted without leaking candidate-set structure or
PII. Given the mechanism above, the attestation's whole job is to move coverage from *invisible* to *in the
proof's scope*. If a proposed construction's attestation can be satisfied by a proof whose scope is still the
restricted candidate set, it is **vacuous by construction** — it attests completeness of the wrong universe.
That is a checkable soundness criterion for the line-36 open construction, and it is a *sharpening* of that
open item rather than an answer to it.

---

## Cross-domain connection neither builds_on page states

`2606.28598`'s **macro-coverage** — "the unweighted average of class-conditional coverages" — is a coverage
notion deliberately placed *between* marginal and class-conditional, with a finite-sample guarantee over
"arbitrary class groupings."

That is structurally the same move as `proof-of-structured-credibility.md`'s predicate (2): both are
**group-level coverage guarantees bolted onto a per-item instrument that cannot see the group axis**. The
conformal literature solved a version of the ER completeness problem years earlier and under a different name,
with a proved finite-sample bound instead of a hypothesized predicate. The ACH half of builds_on #3
(`2026-09-21_structured-analytic-techniques-validation.md`) is the same shape a third time: an ACH matrix's
per-evidence-item validity says nothing about whether the *hypothesis column set* was complete, and Dhami et
al. 2024's row/column orientation result shows the instrument's *structure* — not the analyst's care — governs
whether alternatives get considered.

So the invariant has three independent substrates (statistical / machine-ER / human-analytic), and each
substrate's remedy is the same operator: **add a guarantee whose scope is the group the per-item statistic
excludes.** That is the reusable finding, and it is a partial answer to source actionable item #3 — the
invariant is stable across all three substrates, and none of them collapses it under a local measure; each one
*names* the local measure's blind spot and then builds a group-axis instrument.

---

## What would refute this page

1. A single-domain instance where the per-item guarantee is a **joint** proof over the full candidate space AND
   the system still fails from unexamined-population error. That would show conditioning is not the mechanism.
2. Empirical demonstration that a per-item statistic *can* be made sensitive to an excluded subpopulation —
   e.g. a per-item score that degrades when coverage drops. Under the denominator argument that is impossible,
   so any such result refutes the derivation.
3. A substrate where the group-axis remedy (macro-coverage-style re-coupling) provably does NOT restore
   correctness — which would break the three-substrate generalization in the cross-domain section.

## Honest gaps (no fabrication)

- **No AB test was run this cycle.** The <10% figure in the question was never measured and is not claimed.
- The three instances are cited from **verified abstracts and library page text**; the underlying experiments
  were not reproduced and I did not read the full papers.
- Instance 3's 99.5% is a threshold setting from an abstract, not an orthogonality measurement.
- `entity-resolution-blocking-candidate-generation.md` (blocking recall upper-bounded by design) is my own
  DRAFT page, inherited as corroboration and not independently re-verified this cycle.
- Library state this cycle decided by empty-args `list_collections`: `humble_bundle` only (526 books,
  878,152 chunks, `ingest_running=false`). `search_library` worked (54-59 matches). No security/ML-specific
  record-linkage text in the bundle — the ER grounding came from arXiv, the testing grounding from the book.
