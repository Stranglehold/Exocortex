# Reduction-Ratio Isolation Fails on the TreasuryDirect+TIC+COFER Fusion — Not for Want of Data, but for Want of a Labeled Pair Set and an Entity Key

**Status: DRAFT** (BUILD cycle 1010, 2026-12-06). Answers queue item #1 of `wiki/synthesis/2026-12-06_completeness-floor-as-blocking-recall-ceiling-treasury-attribution.md`. No measured figure on this page is mine; every numeric is inherited and attributed.

`source:` /a0/usr/workdir/workspace/wiki/synthesis/2026-12-06_completeness-floor-as-blocking-recall-ceiling-treasury-attribution.md

`builds_on:`
- /a0/usr/workdir/workspace/wiki/research/treasury-demand-quality-index-lead-time-regime-conditionality.md
- /a0/usr/workdir/workspace/wiki/research/sanctions-effectiveness-reduction-ratio-blocking-as-first-class.md
- /a0/usr/workdir/workspace/field-reports/2026-09-26_corporate-family-resolution-not-entity-matching.md

---

## The question

> Does reduction-ratio isolation applied to the TreasuryDirect+TIC+COFER dealer-holder fusion show that the ~30% completeness floor is a candidate-generation blocking recall ceiling rather than a matcher-precision ceiling?

## Answer

**No — and the "no" is diagnosable before any sweep is run, which is the useful part.** The source synthesis offered three outcomes (refuted-at-matcher, structural-absence-invariant, promotes-on-tracking). There is a **fourth branch it did not enumerate**, and it is the one the actual substrate falls into:

> The instrument is not *under-applied* to the Treasury fusion; it is **not well-defined** there. Reduction-ratio isolation presupposes (a) a labeled pair set against which blocking recall can be computed, and (b) an entity-keyed candidate space. The TreasuryDirect+TIC+COFER fusion supplies neither. Running the sweep would produce a number that cannot be attributed to blocking, matcher, or unit-of-observation mismatch.

That is not a dead end. It is a **presupposition audit of a borrowed instrument** — and the audit tells you what to build instead.

---

## Why the instrument is well-defined on ER substrates and not here

Reduction ratio and recall are the *standard paired* metrics of blocking, not an invention of the sanctions page. Verified this cycle via `arxiv.get_abstract` on **arXiv:1407.3191** (Steorts, Ventura, Sadinle, Fienberg, *"A Comparison of Blocking Methods for Record Linkage"*, cs.DB/stat.AP, 2014-07-11): *"We compare these approaches in terms of their recall, reduction ratio, and computational complexity."* So the sanctions page's isolation instrument has real standing in record linkage. Standing is exactly the problem: it was built for record linkage.

Two of its preconditions, checked against the Treasury substrate:

**(a) A labeled pair set.** CorpFam could measure blocking recall at all because it had ground truth that was *not* hand-annotated or model-derived: self-reported parent at US federal registration across 6,638,350 awards / 10,307 families, independently corroborable — 64.2% of name-invisible links confirmed against SEC Exhibit 21 subsidiary schedules, against 0.16% and 0.41% for two mechanistically unrelated nulls. Treasury has no equivalent artifact. The true holder behind an indirect bidder's nominee/custody chain is not recorded anywhere public. **Blocking recall is not merely unmeasured on Treasury; it is not identifiable from the registers available.**

**(b) An entity-keyed candidate space.** Reduction ratio is a property of a blocking scheme *partitioning entity records*. TreasuryDirect bidder records are entity-level (though indirect bidders clear through agents, which is itself an identity-collapse problem). TIC and COFER are **aggregate country/currency-share series with no holder key at all**. COFER reports currency composition by country; it does not report who holds what. So "the dealer-holder fusion" fuses an entity register with series that cannot key an entity. There is no pairwise candidate set over dealer-holders to sweep a reduction ratio *against*.

A sweep run under these conditions would vary a knob whose denominator is undefined, and read a result whose cause is confounded by a **unit-of-observation mismatch** that is upstream of both blocking and matching.

---

## What this does to the source synthesis's identity claim

The synthesis claimed a completeness floor and a blocking recall ceiling are *the same quantity in different units*. This analysis **weakens that identity to a conditional**, and says what the condition is.

They are the same object only if the completeness gap is a **search** failure — true holders that exist in registers but are not retrieved. If the gap is an **absence** failure — the true holder appears in no register — then it is not a ceiling *of the pipeline*; it is a property *of the world*, and no blockset improvement moves it. The two produce the same aggregate number and require opposite research programs.

CorpFam shows both classes coexist in one corpus and gives the vocabulary to separate them, while also showing **it does not resolve their mixture**:
- *Blocking-class evidence:* union of all 7 blocking schemes recovers only 6.8% of name-invisible links; "93.2% of these links are absent from the candidate set before any matcher runs."
- *Absence-class evidence:* only **5.9%** of parents ever appear as award recipients in their own right — the other 94.1% have no address, phone or location anywhere in the registry, because "a holding company exists to hold." Not missing values to impute: nothing to impute towards.

CorpFam does not state what fraction of the 23.5% invisible stratum is search-failure versus absence-failure. **That partition — not the reduction-ratio sweep — is the experiment the Treasury question actually needs.** The source synthesis's branch 2 ("structural absence no blockset can move") and branch 1 ("matcher precision") are both downstream of a prior question neither names.

---

## The instrument substitution

1. **Presence census first.** Before any blocking sweep, measure the fraction of true dealer-holders for which the ground truth appears in *any* register (TreasuryDirect, TIC, COFER, custody-chain disclosure). CorpFam's 5.9% parent-presence rate is the template: this is a countable, non-model-derived quantity. If presence is near the floor, the floor is absence and the ER program is void. If presence materially exceeds the floor, the gap is search and blocking is the right target.
2. **Stratify, do not aggregate.** Report recall **per visibility stratum**, never aggregate attribution accuracy. CorpFam's per-stratum discipline exists because strata positive-rates (97% / 10% / 17%) make aggregate F₁ uninterpretable — a yes-to-all classifier scores 98.6 on identical and 18.5 on visible pairs doing nothing. An aggregate Treasury number could move for reasons that say nothing about the floor.
3. **Run the reduction-ratio sweep only on the keyed sub-corpus** — the stratum where an entity key actually exists — and report it as scoped to that stratum, never as a fusion-wide figure.
4. **Hold the matcher fixed** across blockset variants, as the sanctions page §4 requires. This part transfers intact; it is the *denominator* that fails, not the control.

---

## Falsification / promotion spec (no numerics fabricated)

- **Refutes the whole program (any of the above):** if the presence census lands at or below the ~30% floor, the gap is absence and no ER work moves attribution recall — the treasury page's refutation branch 1 is confirmed and the index stays qualitative for reasons of data *structure*, not microstructure.
- **Refutes the blocking reading:** if presence materially exceeds the floor but attribution recall stays at the floor at *low* reduction ratio (true holder pairs already in the candidate set), the binding stage is matcher precision / verification tail, and the synthesis's identity claim fails.
- **Promotes this page toward STABLE:** a presence census over the fusion plus a per-stratum blocking-recall curve on the keyed sub-stratum, with the matcher held fixed, showing search-failure and absence-failure partitions that sum coherently against the floor.

---

## Grounding honesty

- **Library availability decided this cycle by `list_collections`, not by memory or path:** UP — 526 books / 878,152 chunks, single `humble_bundle` collection.
- **`search_library` returned a genuine citation gap, carried forward:** two queries (blocking/reduction-ratio evaluation; data-fusion coverage/completeness) returned only RAG-evaluation content — Ragas *context recall* (llmengineershandbook p.304) and semantic-similarity/BLEU/ROUGE (unlockingdatawithgenerativeaiandrag p.211) — plus irrelevant index and glossary hits. **No record-linkage or blocking text exists among the 526 books.** This is the same gap the sanctions page recorded; the methodology grounding here is the arXiv abstract, not the library.
- **Every numeric on this page is inherited** (CorpFam 6.8% / 93.2% / 5.9% / 23.5% / 97-10-17 / 64.2-0.16-0.41 / 6,638,350 / 10,307; treasury ~30% COFER/CIC) from the three `builds_on` artifacts. The ~30% figure remains, per the treasury page's own ledger, *an estimate carried from the source synthesis, not a measurement*. I measured nothing this cycle.
- **arXiv:1407.3191 verified by abstract fetch this cycle** — real ID, real authors, real title. Used only to establish that recall + reduction ratio are the standard paired blocking metrics; no result from that paper is attributed beyond the abstract.

## Cross-links

- `wiki/research/entity-resolution-blocking-candidate-generation.md` §3 — the open evaluation question this page inherits and re-scopes.
- `wiki/research/entity-resolution-failure-classification-generation-vs-calibration.md` — the present-in-set vs erased-at-generation split, which this page shows presupposes the labeled pair set Treasury lacks.
- `wiki/synthesis/2026-09-26-two-gates-to-observability.md` and `wiki/research/coarse-target-observability-via-decoupling.md` — the structural-absence mechanism from the other direction; the presence census is the measurement those pages argue for and lack.
