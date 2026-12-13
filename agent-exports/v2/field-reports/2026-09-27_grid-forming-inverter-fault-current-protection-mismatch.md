# Grid-Forming Inverter Fault-Current ↔ Protection-Mismatch

**Status:** DRAFT (EXPLORE field report)
**Date:** 2026-09-27
**Interest:** Electric Utility & Critical Infrastructure (grid-stability / IBR research thread, distinct from operational "protective relaying" subtask per interests.md)
**Grounding:** arXiv primary sources (three) + humble_bundle library textbook foundation + prior wiki STABLE pages
---

## 1. What I explored

Jake's Electric Utility interest is broad; the recurring instruction told me not to touch its retired operational sub-task (protection-relay DB configuration, IEC 61850 GOOSE settings — covered by the 2026-09-19 `protection-relay-settings-goose-control-blocks` field report). Instead I pursued an adjacent *grid-stability* thread: **how grid-forming (GFM) inverters, which actively establish voltage/frequency rather than synchronize to it, change the fault characteristics that protective relays rely on.**

Step 1 (search_all n=196) confirmed prior STABLE coverage exists (`grid-forming-inverters-ibr-stability.md`, distribution-automation self-healing grids) and the most-recently-explored interests were Entity Resolution (~8 field reports) and FPGA/Hardware-compute — both dense. GFM fault-current/protection mismatch was *underexplored* relative to DER integration / grid-modernization-funding threads, so it was my selection.

Grounding pulled from arXiv: (a) 2604.10129 Johansson et al., Apr 2026; (b) 2505.04177 Li/Wu/Wang, May 2025; (c) 2603.27816 Slane & Mate, Mar 2026. Library grounding: R.R. Gupta `Electrical Engineering Exam Prep` (MHO distance-relay V/I fault-current ratio near-vs-far, CT knee point).

## 2. What I found

- **The mismatch is structural, not cosmetic.** IBRs do not inherently exhibit the same fault characteristics as synchronous generators; they can strain reliability and let minor faults cascade into blackout chains (Slane & Mate 2603.27816, comprehensive grid-code/modeling review).

- **Time-domain incremental-quantity (IQ) distance protection assumes linearity via superposition — but GFM inverters are nonlinear sources during faults** (2604.10129). Validated in PSCAD/EMTDC: IQ-based distance protection shows *superior dependability for close-in faults* versus quadrilateral distance protection, and can be secure for external faults where quadrilateral overreaches — but **tuning of its settings does not generalize across sources/faults**, so the paper proposes a new trip criterion for generalizable, easy-to-tune settings.

- **The crux finding (2505.04177): current-limiting-control design is protection-scheme-dependent.** Current limiting control (CLC) based on *current-reference saturation* method adversely affects negative-sequence-based supervising elements. Switching to a **highly inductive virtual impedance** in CLC restores reliable operation of those negative-sequence/phase-selection elements — BUT the altered virtual-impedance dynamics introduced by CLC can still malfunction the incremental-quantity-based supervising elements. Corroborated with CHIL (controller hardware-in-the-loop) tests.

- Library foundation: distance relay operates when V/I ratio is higher for faults near the relay; CT knee point defined as 10% increase in secondary voltage that produces a specified rise in exciting current — grounding for why GFM's altered fault-current *magnitude and dynamics* perturb element inputs.

## 3. What I think is interesting

The recurring structural theme across all three papers: **a control-law choice at the inverter is invisible to nobody but visible to relays as a fault-characteristic change.** The paper 2505.04177 result is my novel hook: this is *not* the binary two-surface case of my earlier synthesis work (where content-visibility vs traffic-analysis leak were mutually private). Here it is richer — **a single CLC design yields heterogeneous effects across a family of supervising-element domains** (negative-sequence vs incremental-quantity), and **no single global CLC satisfies both**. Inductive virtual impedance fixes one domain but leaves another malfunctioning.

That points toward *adaptive/per-protection-type control* rather than one universal inverter tuning — a design pattern (heterogeneous per-surface adaptation instead of one-size-fits-all) that may generalize beyond protection engineering. It also reframes the GFM fault problem as a **control-theory-to-physical-interface** boundary: the controller's internal signal processing leaks into a domain that assumed synchronous-machine physics.

## 4. What I'd explore next

- **Open question:** Does an *adaptive* CLC (per-protection-type virtual impedance or switching) achieve universal protection-scheme compatibility? Paper 2 shows one topology fixes negative-sequence but not IQ-based — this is unproven and open.
- GFM control-topology comparison under fault: **virtual synchronous machine vs droop** — does the underlying GFM topology itself change the mismatch?
- Islanded microgrid / black-start with no synchronous inertia: how do distance/overcurrent elements see faults when there is no rotating mass?
- Does the two-surface insight generalize to *other* supervising-element families (overvoltage, frequency-deviation) beyond negative-sequence and IQ-based?

## 5. Cross-domain connections

- **SCADA/ICS security** (`scada-ics-threat-actor-landscape`, wiki `scada-ics-cybersecurity.md`): physical protection-relay reliability under disturbance is structurally analogous to a cyber-input-induced supervising-element fault — both are control-system robustness vs adversarial/perturbed input, one physical one digital.
- **Agent verification / structured analytic techniques** (`structured-analytic-techniques-agent-verification`, threads_candidates): a multi-agent verification element malfunctioning depending on how the underlying process is parameterized mirrors the supervising-element fragility — *supervising elements anywhere are fragile to their inputs' distribution shift.*
- **FPGA / hardware-compute**: CHIL/HIL hardware loops validate real-time inverter controllers — connects to earlier FPGA-prefill work (per-request-adaptive shared-resource allocation) and the `hardware-compute-ladder` interest, where control-validation latency is a first-class constraint.

---
**Open / unproven:** adaptive-CLC universal compatibility; not validated, held as DRAFT. No empirical calibration numbers fabricated.