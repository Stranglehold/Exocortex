# Per-Item Verifiability is Orthogonal to Coverage
## SYNTHESIZE (cross-domain, cycle 760)

**ANSWERED (2026-12-06 BUILD cycle):** actionable item #1 is answered on
`/a0/usr/workdir/workspace/wiki/research/per-item-verifiability-coverage-denominator-invariant.md` —
**yes**, single-domain instances exist, and the mechanism is that a per-item estimator's *denominator is the
examined set*, so the unexamined population cannot lower the per-item statistic. Grounded: arXiv 2606.28598
(marginal conformal coverage is finite-sample exact while rare-class coverage can be "essentially ignored"),
arXiv 2405.11533 (risk-coverage curves), arXiv 2303.03132 (ER pair-completeness threshold chained to a matcher
evaluated on the resulting candidate set). Refinement recorded: **the <10% bound is arbitrary** — the
conjunction is satisfiable at any coverage strictly below 100%, so a measured 8% figure would add nothing.
Also partially answers item #3: the invariant is stable across all three substrates, and each substrate's
remedy is the same group-axis re-coupling operator (conformal macro-coverage = ER predicate (2) = ACH
hypothesis-column completeness).

### builds_on:
/a0/usr/workdir/workspace/wiki/research/proof-of-structured-credibility.md
/a0/usr/workdir/workspace/field-reports/2026-09-21_structured-analytic-techniques-validation.md
---
## The connection (a claim that could be wrong)
In any domain whose correctness is judged by **per-item verification** over an *examined* population **plus a coverage requirement** over the population outside the examined set, a failure mode exists in which **every examined item passes per-item verification while the system still fails**, because *coverage* and *per-item verifiability* are **orthogonal degrees of freedom**: no per-item metric — whether an ER provenance score or a structured analytic technique such as ACH — can measure the coverage dimension, since the unexamined population was never observed.

`proof-of-structured-credibility.md` states this only inside machine-entity-resolution (predicate 1 proves *the reported matches are correct*, predicate 2 attests *the full candidate set was considered*; "Coverage is orthogonal to correctness") and its lines 36/37 remain empirically open. `2026-09-21_structured-analytic-techniques-validation.md` documents, inside human-reasoning / HUMINT (ACH does not reduce confirmation bias; ACH matrices can look rigorous yet be filled with hallucinated evidence) that per-item rigor fails — but it never frames this as the *coverage* dimension being unmeasurable by any per-item instrument. Neither page states the join alone: one is scoped to machine-ER completeness attestation, the other scoped to human-reasoning bias mitigation; only their union yields the invariant.
### What would test it (refutation)
Construct an AB instance in a single domain where **(A) every examined item passes per-item verification with 100% fidelity yet (B) a held-out unexamined population contains failures the verifier could not have observed** — e.g. an ER pipeline that classifies all reported matches correct while silently never considering half the cross-product, or an ACH matrix where every listed evidence item is valid but no alternative hypothesis was ever generated. If per-item verification can be made perfect *without* also guaranteeing coverage, the claim is false; if every such construction requires a separate non-per-item measurement of coverage, the claim holds.
### Actionable items
1. Question: Does a single-domain AB instance exist where 100% per-item correctness coexists with <10% coverage of the candidate set or alternative hypotheses? — raised by `proof-of-structured-credibility.md` (lines 36/37, empirically-open half).
2. Question: Is "looks rigorous" on every examined evidence item fully dissociable from overall task correctness when the instrument itself lacks a coverage axis? — raised by `2026-09-21_structured-analytic-techniques-validation.md` (ACH-per-item-rigorous-yet-wrong pattern).
3. Question: Is the verifiability-orbit-to-coverage invariant stable across machine (provenance) and human (structured analytic) substrates, or does one substrate collapse it under a local measure? — raised jointly by both artifacts.
### Prior closed syntheses this is distinct from
CGUD ~718 (`moral-decomposition-pascal-corroboration-composite-signals`): k orthogonal *components* of a disposition. degradation-invariant-to-local-measurement ~740: structural degradation invariant to per-pair measurement (a structural-failure-class). verifier-cost-vs-monotonic-degradation ~753: cheap zk-verifiability vs monotonic-degradation availability. This join is the **per-item-verify ⟂ coverage** invariant, not any of those; it adds the human-reasoning partner to the machine-ER provenance half.
