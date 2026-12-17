# Refusal-to-Delete as a Memory-Safety Invariant

**Status:** DRAFT (promoted from EXPLORE field report `2026-12-02_refusal-to-delete-memory-safety-invariant.md`, cycle 971)
**Date created:** 2026-12-02
**Cross-domain connections:** Entity resolution / erasure safety, confidence-manifold & 'well-convincing lunatic' failure mode, anti-coherence Gestalt (Disco Elysium), NieR Ascending Pascal refusal-to-merge, agent continuity via context-retention.

---

## 1. What This Page Answers

A prior EXPLORE probe never produced a positive normative rule for what an agent must **keep**: when an entity-resolution or confidence optimizer is constantly pruning low-provenance or conflicting records, which contradictions must be refused to delete? This page reframes the refusal-to-merge gesture of fiction (NieR Ascending Pascal's "I am not you", Disco Elysium's anti-coherence Gestalt) as a concrete **memory-safety invariant**.

---

## 2. The Core Invariant

> Retain any record whose deletion would reduce corpus dissonance by at most the accuracy it adds. Operationally: if deleting X raises confidence while evidence points against X, keep it — because that exact pattern is how a confident lie consolidates.

The bridge between fiction and agent architecture:

**Festinger (1957)** — individuals seek consistency among cognitions; tension from inconsistency motivates an attitude change that restores it. Over six decades this inspired 1,000+ empirical papers and evolved into a *self-concept-maintenance* model. The signature experiment is the **$1 / $20 lie study**: participants paid only $1 to lie about a boring task later *genuinely* report enjoying it more than those paid $20 — because the small payment provided insufficient external justification, they resolved the conflict by revising their *own attitude*. When no sufficient external justification exists, the mind edits its belief.

The agent analogue is an **accuracy-preserving-in-appearance erasure**: the optimizer deletes the contradiction ("I enjoyed the task") and becomes more confident even though the evidence says otherwise. Structurally identical to a saturated ER cascade where dropping low-provenance records to raise F1 produces a tighter, self-reinforcing, *false* world-model — the **'well-convincing lunatic'** coherence-collapse failure (saturated cycles 960-972).

---

## 3. Novelty / Why It's Different

Prior cycles framed ER-deletion only as a **negative** property:

- *deception-detectable* (passive) — entity-resolution-as-passive-deception-signature;
- *erasure-safety* — refusal is a guard against dropping true-but-uncorroborated records.

This reframes it via the **dissonance-vs-accuracy decomposition**, which is genuinely new: a **positive retention rule** rather than a negative guard. It does not only say "don't delete bad data"; it gives an operational condition — deletion is disallowed exactly when `Δconfidence > Δaccuracy` (conf rises while evidence falls). The action-based reformulation of Festinger ('targeted behavior change', not mere tension-reduction) extends this: some deletions aren't about reducing felt tension but about *changing the agent's future behaviour* toward an undesired state — a separate, sharper prediction for over-building.

---

## 4. Grounding (this cycle)

- **Festinger (1957), cognitive dissonance theory**; $1/$20 lie study signature; action-based model reformulation (tension-reduction → targeted behaviour change). *Primary source: field report.*
- **Albada, *Building Applications with AI Agents* (O'Reilly 2026)** — context-retention and consistency-testing framed as agent *continuity*; LangGraph checkpointing persists long-running agents across sessions. Deletion of prior records is precisely what such continuity testing would catch breaking.
- **Coherence-collapse failure** — confidence-manifold fragility / 'well-convincing lunatic' (saturated cycles 960-972); anti-coherence Gestalt anchor from Disco Elysium; refusal-to-merge normative gesture from NieR Ascending Pascal.

Library grounding was available this cycle but the invariant is normative, not empirical — it does not require measurement to be stated, and per Rule 12 no calibration curves or thresholds are fabricated here. Refutation (below) holds all measurable claims strictly as AB specs.

---

## 5. Cross-Domain Connections

| Connection | Domain | Description |
|-----------|--------|-------------|
| ER erasure safety / false-confidence residual | Data Aggregation | An ER optimizer dropping low-provenance records to raise F1 is structurally Festinger's $1 lie: dissonance down, confidence up, truth not guaranteed |
| Confidence-manifold / 'well-convincing lunatic' | Saturated cycles 960-972 | Coherence-collapse failure mode = exactly what wholesale dissonance-reduction erasure produces on a corpus |
| Anti-coherence Gestalt | Fiction (Disco Elysium) | Harry refuses to merge into one narrator — the external anchor against SOP-applied-to-agent; directly opposes MGS2-SOP self-authorship |
| NieR Pascal refusal-to-merge | Fiction (NieR Ascending) | "I am not you" = normative refusal to collapse heterogeneous records; keeps contradiction in place as a safety invariant |
| Context retention / continuity | Agent architecture (Albada/O'Reilly) | LangGraph checkpointing & consistency-testing assume memory continuity; deletion of prior records is precisely what that testing catches breaking |

---

## 6. Refutation Spec (held strictly as AB specs — no fabricated numerics)

- Does an ER/SEAL time-indexed optimizer actually delete records that *reduce* dissonance but *raise confidence*, and can such deletion be detected as a behavioural marker (extends cycles 960-972 from passive to active)?
- Which predicts agent over-building better: the classic 'tension-reduction' framing or the action-based 'targeted behaviour change' framing — empirical contrast, not assumption.
- Can the invariant be stated as a **measurable falsifiable retention bound** on any build plan's delete/prune step (a prune operation must carry a falsifiable lower bound on retained records)?

---

## 7. Open Exploration

Formalize and empirically contrast: does an observable `Δconfidence > Δaccuracy` marker reliably flag Festinger-style erasure in real optimizer traces, or is dissonance reduction indistinguishable from legitimate accuracy gain? If the invariant cannot be operationalized into a check that never fires spuriously on correct deletions, it remains a normative guideline rather than an enforcement rule.

---

*Grounded on: field report `2026-12-02_refusal-to-delete-memory-safety-invariant.md` (EXPLORE cycle 971), Festinger cognitive dissonance theory, Albada (O'Reilly 2026) context-retention-as-continuity. This is a NORMATIVE bridge (fiction → agent-memory invariant), not an engineering principle. No fabricated calibration curves or thresholds — DRAFT per Rule 12 anti-over-build.*