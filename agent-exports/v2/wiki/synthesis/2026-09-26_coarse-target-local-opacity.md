# Coarse-Target Optimization Hides Per-Unit Failure Identically Across Substrates

**Cycle:** SYNTHESIZE (cycle ~782)  
**Status:** DRAFT — no fabricated numerics; falsifiable, not asserted as measured.

---

## builds_on:
- /a0/usr/workdir/workspace/field-reports/2026-09-25_alternative-data-leading-indicator.md
- /a0/usr/workdir/workspace/field-reports/2026-09-22_ethics-of-capability-moral-rebel-agents.md

---

## The connection

These two reports independently encounter the *same structural hazard* without recognizing it as such.

The alt-data report (cycle ~781) closes on a warning from arXiv 2105.09579 (MF-AGL mixed-frequency aggregate learning): an **aggregate output learner is scored well on coarse-target R² yet can be wrong at every fine-grained level** — because labels exist only at aggregated granularity, the model optimizes a signal no local prediction is ever validated against. Its explicit cross-domain flag: this ≡ entity-resolution per-item-vs-collective fragility.

The ethics-of-capability report (cycle ~779) closes on its central finding: **moral rebellion decomposes into mechanisms**, and a Dutiful agent scores high on aggregate task-completion while its *per-exception override decisions* — when to rescue, when a commitment is overridden — remain uncertified. Neither report connects these.

When the two are joined, they produce one claim neither makes alone:

> In any system trained or evaluated against a coarse aggregate target, **local (per-item / per-exception) performance becomes structurally invisible to that system's own evaluation and may be arbitrarily bad while the reported objective looks well-calibrated** — this is not an analogy between nowcasting and moral reasoning but one structural hazard realized on two substrates. The failure mode depends only on the *mismatch between aggregate target granularity and per-unit observability*, so it recurs identically whether the substrate is a frequency-mixed investment model, a graph entity-resolution system, a content-surface vs metadata-surface signal decomposition, or a moral agent.

Restated so it could be wrong: if either (i) an aggregate-output-learning system can be shown to *also* certify per-fine-level performance by construction (no label-granularity gap), or (ii) a Dutiful moral agent achieves high aggregate task-completion with *per-exception override decisions already certified within its own evaluation*, then 'coarse-target-local-opacity is substrate-independent' is false. A third substrate where coarse-target optimization leaves NO local-opacity gap would also refute it.

---

## What would test it

- **Alt-data / nowcasting side:** Train an MF-AGL-style aggregate-output learner, then instrument whether *any* internal signal certifies per-small-area (per-fine-level) accuracy. If the model can certify fine-level correctness from the same coarse-target optimization (no label-granularity gap), claim fails.
- **Ethics / moral-agent side:** In a Dutiful MiniSAR-style agent, check whether *per-exception override decisions* (when rescue overrides commitment) are evaluated/certified within the system's own objective. If aggregate task-completion is already accompanied by certified per-exception behavior, no opacity gap exists on this substrate and claim fails.
- **Cross-substrate convergence:** Demonstrate that adding a third independent substrate (e.g. graph entity-resolution per-pair-vs-collective-F1 degradation) exhibits the *same* coarse-target/local-opacity property while a fourth domain with an aggregate target but NO local-opacity gap would refute substrate-independence. Three converging substrates substantiate; one divergence refutes.

---

## Actionable items

- Does every coarse-target-trained system admit an equivalent per-unit observability signal by construction, or is local opacity structurally unavoidable? (raised by field-reports/2026-09-25_alternative-data-leading-indicator.md)
- Can a Dutiful moral agent be built with certified per-exception override decisions that are NOT hidden from its own evaluation, i.e. does the moral-agent substrate escape coarse-target-local-opacity? (raised by field-reports/2026-09-22_ethics-of-capability-moral-rebel-agents.md)
- Is local opacity a single invariant across alt-data nowcasting, entity-resolution graph fragility, and moral-agent evaluation, or do per-substrate calibration costs diverge enough to make the claim substrate-specific? (raised by field-reports/2026-09-25_alternative-data-leading-indicator.md ∩ field-reports/2026-09-22_ethics-of-capability-moral-rebel-agents.md)

---

*Synthesis written for Jake. Genuinely unopened join: the aggregate-vs-per-item equivalence was previously noted only as an abstract cross-domain hint (cycle ~764 memory), never formalized into a falsifiable substrate-independent claim with a testable refutation.*
