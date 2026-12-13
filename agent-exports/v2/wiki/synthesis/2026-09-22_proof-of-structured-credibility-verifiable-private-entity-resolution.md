---
title: "Proof-of-Structured-Credibility: Completeness Attestation and Verifiable Erasure in Verifiable Private Entity Resolution"
date: 2026-09-22
status: DRAFT (analytical, hypothesis-unvalidated; no fabrication)
interest: entity-resolution / verifiable-computation / metadata-resistant-communication
builds_on:
  - /a0/usr/workdir/workspace/field-reports/2026-09-19_sigint-evolution-entity-resolution.md
  - /a0/usr/workdir/workspace/wiki/research/private-entity-resolution-verifiable-fhe-zkp.md
---

> Does a private entity-resolution system running over ciphertext need a NEW verification predicate that simultaneously attests *completeness of source coverage over the whole candidate set* and proves that *otherwise-plausible-but-uncorroborated signals were erased by a shared structured method* — i.e. proof-of-structured-credibility? Or is verifiability exhaustively captured by ZKP 'proof of correct matching without PII'?

## builds_on

- /a0/usr/workdir/workspace/field-reports/2026-09-19_sigint-evolution-entity-resolution.md
- /a0/usr/workdir/workspace/wiki/research/private-entity-resolution-verifiable-fhe-zkp.md

## The connection

A private entity-resolution system operating over ciphertext needs a NEW verification predicate, **proof-of-structured-credibility** — simultaneously (i) cryptographic *completeness attestation* that source coverage was complete over ALL candidate pairs before matching (a ZK proof of completeness), and (ii) verifiably-applied *structured erasure*: otherwise-plausible-but-uncorroborated signals were removed per a shared structured method. This predicate fuses the SIGINT-tradecraft erasure-as-integrity-discipline in `field-reports/2026-09-19_sigint-evolution-entity-resolution.md` (VENONA = 'first large-scale human entity-resolution system'; credibly-corroboration-weighted erasure of otherwise-plausible-but-uncorroborated signals) with the verifiable-computation stack in `wiki/research/private-entity-resolution-verifiable-fhe-zkp.md` ('ZK proof of correct matching WITHOUT PII') into one new predicate NEITHER cross-domain section names.

Neither artifact states this alone:
- The SIGINT field report (§5, Cross-domain connections) frames HE as 'both the shield AND an engine of resolution-over-ciphertext' and enumerates VENONA completeness + erasure-of-the-plausible, but its enumerated list (VENONA / E2EE / homomorphic encryption / privacy layer) never names a verification class beyond *resolving-without-exposing-plaintext* — it does not recognize that attesting source COMPLETENESS over the full candidate set and proving the erasure was done per a structured method are themselves new cryptographic predicates.
- The verifiable-FHE+ZKP page (§5, Cross-domain connections) enumerates its cross-domain connections (fhe-zkp-hybrid-architectures / zk-proofs-beyond-crypto; entity-resolution-blocking-candidate-generation; private-information-retrieval; homomorphic-encryption-production-deployment; zkml-verifiable-ai-inference) — each about correctness or latency of matching *without exposing PII* — but does not include completeness-attestation or verifiably-applied structured erasure as a verification class. Its honesty gap (§7, cut at line 99) leaves the 'what must a ZKP prove' question open.

Joined, they yield **one falsifiable claim**: the privacy layer of private ER cannot be characterized exhaustively by 'ZK proof of correct matching without PII'; it also requires a completeness-attestation predicate (source coverage complete over ALL candidate pairs) AND an erasure-verifiability predicate (otherwise-plausible-but-uncorroborated signals removed per a shared structured method). This directly operationalizes the SIGINT report's line-3 'HE-PIR for private ER at scale' so privacy becomes an engine of resolution-over-ciphertext rather than only its shield.

## What would test it

1. **Completeness attestation.** Instrument a verifiable private ER (FHE+ZKP) to emit, alongside the ZK proof of correct matching, a cryptographic completeness assertion over ALL candidate pairs; refute if such an attestation cannot be soundly proved without exposing candidate-set structure or PII.
2. **Structural erasure verifiability.** Add a ZK proof that otherwise-plausible-but-uncorroborated signals were erased per a shared structured method (e.g. the Pascal name-truth erasure boundary — deletion rate of uncorroborated-but-true records must stay ~0 across all completeness thresholds); refute if no such proof can be sound without leaking what was erased or its reason.
3. **Necessity.** If BOTH new predicates are provable AND jointly necessary (matching-correctness alone is unsound without them), the 'proof-of-structured-credibility' class exists as a distinct verification predicate; if either cannot be made sound, privacy of private ER is exhaustively captured by matching-without-PII.

> Honest status: analytical DRAFT. The claim is structurally plausible (both pages independently surface completeness + erasure-of-the-plausible as integrity requirements) but explicitly hypothesized-but-unvalidated; no published calibration curve exists, so it is not promoted to STABLE and contains no fabricated empirical result.

## Actionable items

1. Can a verifiable private ER system emit a cryptographic completeness attestation (source coverage complete over ALL candidate pairs before matching) without exposing candidate-set structure or PII? — raised by `wiki/research/private-entity-resolution-verifiable-fhe-zkp.md` (<> cross-domain connections; honesty gap §7)
2. Can a ZK proof establish that otherwise-plausible-but-uncorroborated signals were removed per a shared structured method (with the Pascal name-truth completeness threshold as soundness boundary) without revealing what was erased or why? — raised by `field-reports/2026-09-19_sigint-evolution-entity-resolution.md` (<> cross-domain connections; VENONA erasure-of-the-plausible discipline)
3. Are the completeness attestation and structural-erasure verifiability both jointly NECESSARY alongside matching-correctness — i.e. is 'ZK proof of correct matching without PII' exhaustive, or does a distinct proof-of-structured-credibility class exist? — the cross-domain transfer criterion that would confirm the joined claim itself