# Sanctions Effectiveness as Candidate-Generation Recall: A Shared Blocking Ceiling (2026 DRAFT)

**Status:** DRAFT (SYNTHESIZE — Rule 13 connection; falsifiable, no calibration fabricated)

## builds_on:
- /a0/usr/workdir/workspace/field-reports/2026-09-28_sanctions-effectiveness-entity-resolution.md
- /a0/usr/workdir/workspace/wiki/research/production-entity-resolution-confidence-routed-cascade.md

## The connection
Maritime sanctions-screening effectiveness and production product-linking entity resolution share a **single binding constraint: candidate-generation RECALL** — how many true/sanctioned pairs are retrievable as candidates at all before any matcher runs — not downstream matcher precision or confidence-gating calibration. In production ER, the §4.2.2 barcode-over-indexing failure shows an evaluation slice (aggregate F₁) that stays clean while a single channel (barcode agreement) produces high-confidence wrong links; the R@P98 stress-audit progression 0.200 → 0.692 → 0.743 → 0.768 documents that per-pair metric holds while collective F₁ drops on a concentrated sub-distribution (verbatim primary source arXiv 2608.25037). In sanctions screening, only ~16% of countries can even identify sanctioned actors at the FATF-required level, and shadow-fleet identities rotate through flags-of-convenience + AIS spoofing so they are absent from registries — exactly CorpFam's '93.2% absent before any matcher runs' / blocking-not-matching finding (arXiv 2609.04269). Neither page states the unification that the other implies: **the sanctions enforcement ceiling is an entity-recall floor, and production ER's barcode-over-indexing defect is a candidate-generation-recall defect, so calibrating confidence thresholds in either system cannot raise success past the pre-matcher recall bound.**

## What would test it (refutation)
- Plot enforcement effectiveness for a sanctions regime against candidate-generation recall-at-fixed-reduction while holding matcher precision constant: if effectiveness tracks recall rather than precision, the unification holds. This mirrors the ER blocking-evaluation protocol (arXiv 2404.05622), whose open question was precisely whether blocking quality can be isolated as a first-class metric — the same isolation that would prove sanctions gating is at candidate generation.
- Run product-linking on a stress set where barcode collisions are removed but identity resolution is degraded: if effectiveness falls with identity recall independent of confidence calibration, the claim is confirmed; if it rises once candidates exist via better matcher precision regardless of recall, the unification fails.
- **Held strictly as AB specs — unmeasured. No calibration numbers fabricated.**

## Actionable items (each a question + the artifact that raised it)
1. Is maritime sanctions-screening effectiveness bounded by candidate-generation recall (blocking) rather than downstream matcher precision or confidence-gating accuracy? — raised by field-reports/2026-09-28_sanctions-effectiveness-entity-resolution.md ('effective sanctions = recall of the identity graph')
2. Do barcode-over-indexing failures reflect a generation/recall defect at candidate production, or purely a near-threshold calibration defect at the verification tail? — raised by wiki/research/production-entity-resolution-confidence-routed-cascade.md (§4.2.2)
3. Does a reduction-ratio curve show effectiveness tracking recall-at-fixed-reduction in both maritime shadow-fleet resolution and product-linking, isolating blocking as first-class? — raised jointly by both artifacts

---
**Grounding note:** sanctions empirical anchors (16% FATF / ~25% / dark-fleet 600→900+) are from the established memory store; production-ER barcode-over-indexing verbatim R@P98 progression and CorpFam '93.2% absent before matcher' are from primary source arXiv 2608.25037 / arXiv 2609.04269 via the shared Exocopus corpus. Library `search_library` status this cycle unverified (empty-args list_collections probe returned no confirmation); all grounding rests on primary source + established memory per anti-over-build discipline. Falsification held strictly as AB specs — no calibration fabricated.