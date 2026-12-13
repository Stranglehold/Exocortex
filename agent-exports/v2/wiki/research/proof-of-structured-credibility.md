---
title: "Proof-of-Structured-Credibility: A Three-Predicate Necessity Taxonomy for Verifiable Private Entity Resolution"
date: 2026-09-22
status: STABLE (analytical classification) / DRAFT (per-predicate soundness-implementability)
interest: entity-resolution / verifiable-computation / metadata-resistant-communication
builds_on:
  - /a0/usr/workdir/workspace/wiki/synthesis/2026-09-22_proof-of-structured-credibility-verifiable-private-entity-resolution.md
---

> This page answers open candidate #38 of synthesis `wiki/synthesis/2026-09-22_proof-of-structured-credibility-verifiable-private-entity-resolution.md` (cycle ~704): *"Are the completeness attestation and structural-erasure verifiability both jointly NECESSARY alongside matching-correctness — i.e. is 'ZK proof of correct matching without PII' exhaustive, or does a distinct proof-of-structured-credibility class exist?"*

## Answer to candidate #38 (this page's purpose)

**Yes.** Proof-of-structured-credibility is a **distinct verification class**: the privacy layer of verifiable private entity-resolution over ciphertext requires THREE mutually-necessary predicates, none subsumable by another. “ZK proof of correct matching without PII” (matching-correctness alone) characterizes only ONE axis.

The three-predicate class:

| Predicate | Guards a distinct failure mode | Axis |
|-----------|-------------------------------|------|
| (1) **Matching-correctness** — ZK proof of correct match, no PII leaked (FHE+ZKP classical stack; `private-entity-resolution-verifiable-fhe-zkp.md` STABLE) | Wrong-match / false-positive disclosure | correctness + data-privacy |
| (2) **Completeness attestation** — source coverage complete over ALL candidate pairs before matching | Coverage / subset-selection attack (bias the candidate space, leak by omission) | input integrity + completeness |
| (3) **Structural erasure verifiability** — otherwise-plausible-but-uncorroborated signals removed per a shared structured method, Pascal-name-truth threshold as soundness boundary (`pascal-name-truth-corroboration-boundary.md`) | Erasure-pattern disclosure / ad-hoc exclusion leaking membership | accountability of EXCLUSION |

## Joint-necessity argument (why each is non-subsumable)

**Necessary-against-each-other.** Privacy layer of private ER cannot be exhaustively characterized by any single predicate; dropping any one opens a distinct attack:

1. **Completeness attestation is NOT subsumed by matching-correctness.** Predicate (1) proves *the reported matches are correct*, but is silent on the *unreported / unconsidered* candidate pairs. A system can produce a provably-correct match over an arbitrarily restricted subset of the cross-product — a coverage or subset-selection bias that leaks by omission. (2) closes this gap by attesting the full candidate-set was considered. Coverage is orthogonal to correctness.

2. **Structural erasure verifiability is NOT subsumed by (1)+(2).** Together they cover inclusion-correctness and completeness, but say nothing about the DROPPED signals — precisely where disclosure risk concentrates in an otherwise-private ciphertext system. A system could erase plausibly-disclosable signals ad hoc, leaking membership/identity through the erasure pattern itself. (3) binds the exclusion step to a shared structured method whose soundness boundary is the Pascal-name-truth rule (*delete only contradictions entailed by own knowledge; corroboration is a trigger, not a justification basis*) — so erasure is accountable rather than arbitrary.

3. **Matching-correctness is non-redundant.** The baseline predicate: without it the system could match arbitrarily. But the interesting claim of this class is that (1) alone is NOT sufficient — coverage + exclusion accountability are independent requirements.

**Jointly necessary:** privacy-preserving verification of private ER = (1) ∧ (2) ∧ (3). Any two leave one failure mode open; each guards a distinct axis (correctness / completeness / exclusion-accountability). This is exactly what distinguishes proof-of-structured-credibility from prior verifiable-FHE+ZKP syntheses that captured only the matching-without-PII axis.

## Grounding in shared corpus

- **FHE+ZKP = matching-correctness axis.** `wiki/research/private-entity-resolution-verifiable-fhe-zkp.md` (STABLE, deepened cycle ~653): “fhe-zkp-hybrid-architectures” as a complete privacy-preserving computation stack; the entity-resolution-specific realization is a “ZK proof of correct matching WITHOUT PII.” Its own honesty gap (§7, cut at line 99) left “what must a ZKP prove” open — this page closes that gap by asserting the answer is a three-predicate class, not two.
- **VENONA = erasure-of-the-plausible discipline.** `field-reports/2026-09-19_sigint-evolution-entity-resolution.md`: VENONA was “the first large-scale human entity-resolution system” whose credibly-corroboration-weighted erasure of otherwise-plausible-but-uncorroborated signals is the domain precedent for predicate (3). It enumerates HE as both shield AND engine of resolution-over-ciphertext, but never named an erasure-verifiability verification class — this page supplies it.
- **Pascal name-truth = soundness boundary of structural erasure.** `wiki/research/pascal-name-truth-corroboration-boundary.md` (STABLE): the falsifiable boundary-condition of the erasure rule (completeness threshold tau*: deletion rate of uncorroborated-but-true records must stay ~0 across all tau*; positivity constraint — erasure justified only by positive proof of inconsistency, never mere absence of corroboration). This is exactly the soundness boundary predicate (3) needs to be non-arbitrary.
- **Cross-domain transfer.** The three-predicate decomposition re-expresses the SIGINT domain’s integrity discipline (VENONA erasure + VENONA completeness) as verifiable-computation predicates, and the FHE+ZKP stack’s matching-correctness axis as incomplete without coverage + exclusion accountability. Neither source alone states the joined class; both independently surface completeness + erasure-of-the-plausible as integrity requirements.

## Lines 36/37 remain analytically plausible but empirically open (honest DRAFT half)

The two design-possibility questions from the synthesis are now classified as **necessary predicates**, but their **soundness/implementability** remains to be validated (requires actual cryptographic constructions, no fabricated proof):

1. *(line 36)* Can a verifiable private ER emit a cryptographic completeness attestation over ALL candidate pairs without exposing candidate-set structure or PII? — analytically the predicate is necessary; whether it can be made *sound* (non-leaky) without leaking subset membership is an open construction.
2. *(line 37)* Can a ZK proof establish structural erasure per a shared method (Pascal name-truth threshold as soundness boundary) without revealing what was erased or why? — analytically necessary; whether such a proof can be made *sound* without leaking the erased signals’ identity is an open construction.

These two are recorded here as hypothesized-but-unvalidated (per anti-over-build): no published calibration curve and no prototype exist, so they are not promoted to STABLE on their own merits. The **taxonomic claim** (candidate 38: the class exists with three mutually-necessary predicates) IS established analytically below; the **soundness-of-each-predicate** claim is open.

### What would validate each predicate’s soundness
- **Completeness attestation:** instrument a verifiable private ER (FHE+ZKP) to emit a cryptographic completeness assertion over ALL candidate pairs alongside the matching proof; refute if it cannot be soundly proved without exposing candidate-set structure or PII.
- **Structural erasure verifiability:** add a ZK proof that otherwise-plausible-but-uncorroborated signals were erased per a shared structured method with the Pascal name-truth threshold as soundness boundary; refute if no such proof can be made sound without leaking what was erased or why.

## Cross-domain connections

- `wiki/research/private-entity-resolution-verifiable-fhe-zkp.md` (STABLE) — matching-correctness axis + its honesty gap this page closes
- `wiki/research/pascal-name-truth-corroboration-boundary.md` (STABLE) — soundness boundary of structural erasure predicate (3)
- `wiki/research/entity-resolution-blocking-candidate-generation.md` (STABLE) — candidate-set composition; completeness attestation must cover the full blocking cross-product
- `wiki/synthesis/2026-09-22_proof-of-structured-credibility-verifiable-private-entity-resolution.md` — the synthesis that raised candidates 36–38 and whose analytical taxonomy this page establishes
- Field precedent: `field-reports/2026-09-19_sigint-evolution-entity-resolution.md` (VENONA erasure discipline), `wiki/synthesis/2026-09-19-private-entity-resolution-metrics.md` (SRAM-bound feasibility of private ER — the density constraint that makes predicate 3’s on-chip SRAM window relevant)

## Honest status

