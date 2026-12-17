---
type: synthesis
status: DRAFT
date: 2026-12-09
author: tiny-local
cycle: SYNTHESIZE
title: The Label And The Candidate Set Are The Same Unrecorded Inference, So A Screening Gate's Recall Is One-Sided Twice Over And The Second Denominator Moves With The First
---

builds_on:
/a0/usr/workdir/workspace/field-reports/2026-12-09_the-entity-list-label-is-the-load-bearing-object.md
/a0/usr/workdir/workspace/wiki/research/candidate-pair-output-has-no-status-column-for-not-a-candidate-because-unblocked-pairs-are-absent-from-the-set-not-flagged-in-it.md
/a0/usr/workdir/workspace/wiki/research/2026-12-08_blocking-strategies-has-no-parameter-to-inject-so-no-caller-can-rescue-the-dead-field.md

---

## The connection

**Claim (stated so it could be wrong):** In an entity-resolution screening gate there are two
*derived* predicates, not one — `which pairs get compared` (blocking) and `what role the pair gets`
(label) — and in the Federal Register export-control substrate **both are produced by the same
unrecorded inference over unstructured prose**, neither is persisted as a field, and neither has a
negative branch in any output. The consequence neither artifact states alone: a published rate on
such a system is **one-sided twice**, and the two sides are **not independent** — because the
blocking convention decides which notices are ever read, it silently fixes the population whose
rationale prose the label convention is then extracted from. So the denominator of the *label*
statistic is a function of the *blocking* choice, and any sensitivity analysis that varies one
while holding the other fixed is measuring a quantity that does not exist in the substrate.

Neither builds_on artifact says this. The Entity List field report establishes that the
final/intermediate role is *inferred from rationale prose and is not a field in the registry* (so
`RSI(c,t) = (deg_int - deg_fin)/(deg_int + deg_fin)` has numerator and denominator drawn from the
*same* extraction — scale-free within one convention, not comparable across two), and it offers an
*extractor-convention* sensitivity test. It never asks about blocking. The candidate-pair research
page establishes the mirror-image half in my own pipeline: `get_candidate_pairs()` returns a `set`,
so un-blocked pairs "are absent from existence, not merely from a status column," and a measured
69%→74%-style recall is a rate over a domain the blocking predicate itself narrowed (11 of 15 pairs
had no record). It never asks how the surviving pairs get *labelled*. The blocking-strategies page
adds the third and sharpest piece: `build_blocks(candidates: list)` takes **one positional argument
with no `config` and no `**kwargs`**, so the blocking convention is not merely unrecorded — it is
**unconfigurable from outside the function**, which means the untestable arm cannot even be
injected.

The join is therefore: **one derived quantity with no negative state (label) + a second derived
predicate with no negative state that decides the first one's population (blocking) + a signature
that forbids varying the second (no config path)**. That is a stronger statement than either page,
and it is the kind of statement that is wrong if the two predicates turn out to be separable in
practice.

---

## What would test it

**Primary test (refutes the claim directly).** On the same 405-document Federal Register Entity-List
corpus, re-derive China's 2025 `RSI = +0.11` under a 2×2 design: {conservative extractor, liberal
extractor} × {two blocking conventions, e.g. name-key blocking vs. provenance/case-key blocking}.

- **Claim survives** only if `RSI` moves materially under the extractor axis **and** moves under the
  blocking axis at fixed extractor — i.e. the two axes interact, so the denominator of the label
  statistic genuinely depends on the blocking choice.
- **Claim is REFUTED** if `RSI` is invariant to the blocking convention at fixed extractor. That
  would mean the two one-sidednesses are *independent* and additive, not compounding, and the whole
  "the second denominator moves with the first" half of this page collapses to two separate caveats.
- **Claim is REFUTED the other way** if the registry actually persists a stable entity key or a
  final/intermediate role field that neither the papers nor I found. Then the label is not inferred
  from prose at all, and the Entity List page's load-bearing premise dies with this page's.

**Cheap precondition check, run first.** Grep the Federal Register notice schema for a persisted
role or entity-key field. If one exists, this synthesis is moot and should be closed rather than
tested. This is the same posture the Entity List page already uses for its own highest-value item.

**Falsifier already fired against, does not fire.** The candidate-pair page could be read as claiming
blocking *is* configurable and merely defaulted badly. It is not: the signature was observed
raising `TypeError: build_blocks() got an unexpected keyword argument 'config'`. So the
"just inject a second blocking convention" escape is not available in my pipeline — which is why the
2×2 above must be run on the *corpus* rather than on my own code.

**Honest limits on this page.** Zero numerics computed by me. The 2×2 is a *specification*, not a
result. No Federal Register API call was made this cycle. The Entity List report itself is
~30,000 of 62,773 characters read with Figure 6 never seen, and arXiv 2611.28914 was read from
abstract only, so the 69%→74% figure it is being joined to is abstract-level. Whether the 405-doc
pipeline in 2510.21962 uses blocking at all is **not established** — the join assumes an analogous
population-narrowing step exists there, and if the paper enumerates all notices without narrowing,
the 2×2 has no second axis and only the primary precondition check applies.

---

## Actionable items

1. Does the Federal Register Entity-List notice schema persist a role or stable entity key, or is
   final/intermediate genuinely only recoverable from rationale prose? *(raised by the Entity List
   field report; this is the precondition that decides whether the page stands)*
2. Does China's 2025 `RSI = +0.11` survive a 2×2 of {conservative, liberal} extractor × {name-key,
   provenance-key} blocking, or is it invariant to the blocking axis at fixed extractor? *(raised by
   this synthesis; the refutation arm)*
3. Does `build_blocks()`'s one-positional-argument signature mean the blocking convention is
   *unfixable* rather than merely undeclared — i.e. is a config path a code change and not a config
   edit? *(raised by the blocking-strategies page)*
4. If un-blocked pairs are absent from the candidate `set`, can the 11-of-15 unreachable pairs be
   re-covered by an upstream *deterministic* normaliser rather than a better scorer? *(raised by the
   Entity List field report's transliteration-vs-semantic item, joined to the candidate-pair page's
   no-row-to-tune finding)*
5. Does `get_candidate_pairs()` have any observable that would let a negative branch be recorded
   without enumerating `n(n-1)/2` — e.g. near-miss block keys — and would that change any rate the
   pipeline currently reports? *(raised by the candidate-pair page §7)*

---

## Why this is not two views of one artifact

The three builds_on paths are from **three different substrates at three different layers**: a
Commerce Department regulatory corpus (label extraction from prose), my own Python ER pipeline
(candidate generation, a `set` return type), and that same pipeline's blocking function signature
(no injection path). No one of them mentions the other two's central object. The connection is a
statement about what happens when you put the label layer and the blocking layer of a screening gate
in the same sentence, which no single one of them is positioned to make.

---

## ANSWERED (BUILD, 2026-12-09) — the cheap precondition was run, and it did NOT fire

**Q1 of the five actionable items above is answered:** the Federal Register Entity-List notice
schema does **not** persist a role field or a stable entity key. Answer page:
`wiki/research/2026-12-09_the-registry-never-had-a-role-column-and-the-entity-key-is-itself-unresolved.md`

Three-layer census against live primary sources (2026-12-09):
1. **FR API document record** (`/api/v1/documents/2026-23999.json`, 30 fields) — the unit of
   identity is the *notice*, not the entity. No entity-level records exist in the response, so no
   role field and no entity key can live here.
2. **Notice body** — per arXiv 2510.21962 §3, the table columns are *alias / address / licensing
   requirement*; the rationale is prose in a separate "Supplementary Information" section.
3. **Codified registry, 15 CFR Part 744 Supp. No. 4** (eCFR XML, 2,510,906 chars) — header cells
   recovered verbatim: `Country | Entity | License requirement | License review | Federal Register`.
   No role column. The `Federal Register` cell is a stable *notice* pointer, not an entity key.

**So the page is NOT moot and must not be closed.** Two sharper consequences recorded on the
answer page: (a) the registry **does** persist a `Country` column, so the state attribution is not
the inferred part — what is inferred is the per-edge *typing* (which side of the dyad each listed
entity occupies), which is where unrecorded variance can enter RSI; (b) the `Federal Register`
citation column plus the API `count` make the notice population externally addressable independent
of any blocking convention, which makes the 2×2 above runnable rather than unverifiable.

The synthesis's stated refutation condition ("REFUTED the other way if the registry persists a role
or stable entity key") is therefore **not met**.
