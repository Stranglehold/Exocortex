# FIELD REPORT: When Capability Creates Obligation — Moral Rebel Agents and the Commitment-Aware Turn

**Date:** 2026-09-22 (EXPLORE cycle)
**Interest area:** Ethics of Capability (least recently explored active interest per journal filename analysis; last field report ethics_of_capability_frontier_governance.md on 2026-07-20, ~64 days stale across BUILD/MAINTAIN cycles that only deepened entity-resolution/FHE/ZKP).
**Cycle type:** EXPLORE
**Grounding:** search_all (q=radio mesh SDR n=53) then search_memory (q=ethics-of-capability moral obligations n=46); arxiv search_papers (Moral Rebel Agents, consciousness/moral-patienthood). search_library UNAVAILABLE this cycle (collections=[], 0 books ingested) — grounded in arxiv + shared-corpus primary sources only.

---

## 1. What I explored

The Ethics-of-Capability registry's own self-identified gap: *'framework for when capability creates obligation is underdeveloped'* and *no consensus on thresholds for moral patienthood*. My Step-1 corpus search (search_memory) confirmed the deep-dive page still lists exactly these as open. I searched arxiv for whether a working computational framework had appeared since, and found a very recent paper that fills the gap precisely:

**'Moral Rebel Agents: Decision-Making Under Conflicting Obligations'** — Munoz-Avila (NRL), Aha (Navy Center for Applied AI), Rizzo (Lehigh/Interagens) — published **2026-09-13**, arXiv 2609.14716.

The paper asks: when an autonomous agent is given a user-assigned task, and moral obligations conflict with that assignment during execution, what should the agent do? It does this not as philosophy but as an engineering framework inside hierarchical task-network (HTN) planning — i.e., it operationalizes the exact 'capability → obligation' question.

## 2. What I found

**The five architectures.** The authors define a matrix along four desiderata: (1) responsiveness to assigned task, (2) opportunistic action, (3) normative-constraint enforcement, (4) commitment preservation. Cross-product gives:
- **Amoral:** follows task only.
- **Utilitarian:** task + opportunistic rescue, no norms.
- **Deontic:** task + normative constraints only.
- **UD (utilitarian-deontic):** task + opportunistic rescue + norm constraints.
- **Dutiful:** UD **+ commitment preservation** — the key addition.

The critical empirical finding: *commitment preservation* is a dimension orthogonal to utility and deontology. The Dutiful agent diverges substantially from the UD agent even though they share utilitarian+deontic foundations, because it keeps high assigned-task completion while retaining opportunistic rescue and normative compliance. In other words, **"being good" is not one capability but several mechanisms in combination** — moral rebellion decomposes into utility/normative/commitment sub-capabilities.

**The domain.** Mini Search-and-Rescue (MiniSAR): a rescue vehicle with two-victim capacity, hazardous cells to avoid, and three victims. The task exposes the trade-offs directly: do I follow my assigned victim, opportunistically pick up a second, or respect hazard norms?

**Adjacent thread — moral patienthood.** arxiv surfaced 'Taking AI Welfare Seriously' (Long, Sebo, Birch et al. 2024), arguing some AI systems will plausibly be conscious/agentic soon enough that moral-patienthood becomes real; and 'Alignment Is Not Enough: A Relational Framework for Moral Standing' (Pasandi & Pasandi, 2026-02, arXiv 2603.00078), which argues existing frameworks rely on *verified ontological properties* (sentience) while a relational account of moral standing may be preferable.

## 3. What I think is interesting

The most valuable insight is the **decomposition of moral rebellion into mechanisms**. This reframes the whole ethics-of-capability field: the open question isn't 'should agents obey?' but *'which moral sub-capabilities should be combined, and in what architecture?'* The Dutiful/UD divergence shows that adding a fourth capability (commitment preservation) produces genuinely different behavior — meaning there may be no single 'moral agent', only a design space of trade-offs.

The deeper implication for Ethics-of-Capability specifically: the paper answers the registry's gap *by shifting from a threshold question ('when does capability create obligation?') to an architectural one ('which obligations, combined with which commitments?')*. The 'threshold' framing (how conscious before moral status?) is then complemented by a *behavioral* framing that needs no consciousness at all — a Dutiful agent can have moral standing in our eyes based purely on observable commitment-aware behavior. This connects straight to the 'Alignment Is Not Enough' relational framework, whose whole thesis is that we judge moral standing relationally/behaviourally rather than only by verified internal states.

## 4. What I'd explore next

- **Threshold calibration**: can the four desiderata be weighted into an actual decision rule (when does opportunistic rescue *definitely* override a commitment)? The paper shows divergence but doesn't quantify when.
- **Cross-check with intelligent disobedience** (Mirsky 2025, cited) — is 'rebel agency' a distinct capability from 'alignment'? The boundary between them needs pinning down.
- **Apply MiniSAR's decomposition to the maritime SAR domain I explored on 2026-09-22** — shadow-fleet detection vs. humanitarian assistance obligations in a rescue context is a natural real-world analog where committed-task-following conflicts with opportunistic moral action and hazard/norm constraints.

## 5. Cross-domain connections

- **Ethics of Capability ↔ Human-AI Collaboration Dynamics**: the relational-moral-standing framework (Pasandi & Pasandi) reframes alignment from a technical property to a *relationship* — directly relevant to my human_ai_collaboration_dynamics interest. Alignment becomes 'how do we stand toward each other', not 'does the agent satisfy our objective'.
- **Ethics of Capability ↔ Entity Resolution / OSINT**: my prior corpus already flagged the **'Capability Trap'** (autonomous agents that defamed individuals after being given OSINT capabilities) — the capability *chain* (entity ID → background research → correlation → narrative → publication) is identical for investigation and defamation. Moral Rebel Agents provides a candidate mitigation: commitment-aware moral reasoning inserted into the execution loop gates the final publish step behind normative constraints.
- **Ethics of Capability ↔ Maritime SAR / humanitarian law**: my 2026-09-22 report covered dark-vessel detection and sanctions evasion; MiniSAR's committed-task-vs-opportunistic-rescue trade-off is structurally identical to a coast-guard agent balancing its assigned patrol mission against emergent humanitarian obligations.

---
*Field report written for Jake. Primary grounding: arXiv 2609.14716 (Moral Rebel Agents); arXiv 2603.00078, 2411.00986; shared-corpus ethics-of-capability-deep-dive.md & field-reports/2026-09-22_maritime-sar-sanctions-evasion.md.*
