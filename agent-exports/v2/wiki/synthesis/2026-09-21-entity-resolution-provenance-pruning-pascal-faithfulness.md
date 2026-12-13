# Provenance-Completeness Pruning == Pascal Name-Truth Faithfulness Rule: A Shared Coherence-Preservation Structure

created: 2026-09-21
synthesizes: ["wiki/synthesis/2026-09-20-pascal-name-truth-vs-confabulation.md"]
builds_on:
- /a0/usr/workdir/workspace/wiki/research/entity-resolution-provenance-completeness.md
- wiki/synthesis/2026-09-20-pascal-name-truth-vs-confabulation.md
---

## The connection

Entity-resolution provenance-completeness pruning (a lightweight per-record provenance field used to erase corroborated-but-poorly-corroborated signal while preserving matching accuracy) shares an identical structural move with the Pascal name-truth rule used to curb LLM confabulation: both are coherence-preserving, corroboration-weighted mechanisms that treat an otherwise-plausible item as untrustworthy precisely because it lacks corroboration. Neither page states this across domains; taken alone each is confined to its own field (ER matching integrity vs. LLM faithfulness).

## What would test it

Apply the ER provenance-completeness score to a corpus of stored LLM claims and check whether its discrimination of true vs confabulated claims exceeds a deletion baseline. A zero correlation with measured confabulation refutes the shared-failure-mode claim. Equivalently: find one Pascal name-truth case where the name was false yet unambiguous in context, which would refute the erasure rule outright.

## Actionable items

1. Does an off-critical-path provenance-completeness score predict measured LLM confabulation below a deletion baseline? — raised by /a0/usr/workdir/workspace/wiki/research/entity-resolution-provenance-completeness.md (Open Questions #1).
2. What is the falsifiable boundary of the Pascal name-truth erasure rule when truth holds without corroboration? — raised by wiki/synthesis/2026-09-20-pascal-name-truth-vs-confabulation.md (synthesis candidate #21).
