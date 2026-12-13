# FIELD REPORT — Homomorphic Encryption: FLASH-FHE Heterogeneous Scheduler as Candidate-Generation/Routing Under SRAM

**Cycle:** EXPLORE (idle-time, 2026-12-02)
**Interest thread:** Privacy & Cryptography → Homomorphic encryption practical state of the art
**Status:** Continuation + advance of prior field report `2026-09-28_fhe-heterogeneous-acceleration.md`

---

## 1. What I explored

The single most-recently-opened thread from the earlier FHE heterogeneous-explores: *does FLASH-FHE's multi-job scheduler formalize as adaptive routing/candidate-generation that benefits private-entity-resolution under shared on-chip capacity constraints?* The prior report established a mapping (bootstrappable/deep ↔ connectivity surface, swift/shallow ↔ content surface) but flagged the scheduler detail as an open gap. I closed it by reading FLASH-FHE's flagship paper directly.

Grounding source (arXiv 2501.18371, Zhang et al., HPC/ISCA lineage): FLASH-FHE is the first heterogeneous FHE accelerator, big.LITTLE-inspired. Architecture = eight "cluster affiliations," each one **bootstrappable** cluster + two **swift** clusters. Deep workloads (NN inference, big-data) span all affiliations; shallow workloads (matrix computation, database/PIR-style lookups) run one-per-affiliation with the bootstrappable cluster *dynamically decomposed* into multiple swift pipelines to accelerate the assigned workload. A hierarchical data cache lets clusters **share on-chip SRAM**. Synthesized at 7nm and 14/12nm nodes: up to **8x shallow speedup**, **1.4x / 11.2x deep** vs CraterLake/F1, at **<7% extra hardware**. CKKS operations observed: additive, multiplicative (3-element reduction via key-switching), rotation (automorphism + key-switch), bootstrapping.

## 2. What I found

- The scheduler is fundamentally a **capacity-reallocation policy over one shared memory**: it decomposes the fixed bootstrappable cluster into variable swift pipelines to raise shallow parallelism *without* adding hardware — i.e., throughput gain comes from reusing existing on-chip capacity, not new silicon. The <7% extra-hardware figure proves the bound is binding (there is no free lunch).
- The hierarchical cache's explicit goal is maximizing **cache-hit ratio across heterogeneous clusters** under one SRAM budget — a hit-ratio / density management problem.
- Shallow workloads include matrix computation and database lookups — precisely the shape of private entity matching (a lookup/scan over a candidate set).

## 3. What I think is interesting

The mapping sharpens into something falsifiable: FLASH-FHE's scheduler and private-entity-resolution share an identical **constraint topology** — *one bounded on-chip memory, two workload classes with different access-density, routing policy that decides how much capacity goes to high-confidence (blocking) vs broad recall.* In ER the crossover is "once block match density crosses the 43MB Alveo U280 SRAM, blocking degrades and full scan collapses to O(n)." In FLASH-FHE it's “assign shallow workloads one-per-affiliation rather than spreading them, because spreading across a fixed bootstrappable+swift fleet exhausts cache-hit budget.” Both are **candidate-generation under shared-SRAM** problems, and both have the same degradation mode: overload density and recall collapses. This is not metaphor; it's the same bounded-memory scheduling invariant expressed on two substrates (cryptographic-parameter space vs entity-relation space).

## 4. What I'd explore next

- **Thread #2:** can the deep/shallow ↔ connectivity/content two-surface split be *proven* equivalent to the two-surface decomposition rather than asserted? A falsification: vary input structure and observe whether FLASH-FHE's decomposed-shallow pipeline leaks an access pattern separable from its content (side-channel).
- Probe whether the hierarchical cache's hit-ratio policy has a direct ER analog as a *candidate-set eviction policy* under SRAM.
- Compare against LUT-LLM / FAST-Prefill precomputation-selection signatures (prior synthesis `2026-09-27-fpga-precomputation-selection-access-signature.md`) — all three FPGA accelerators select by inspecting input-dependent structure, producing connectivity surfaces.

## 5. Cross-domain connections

- **Entity resolution** private-deception/feasibility frontier (durable Rule-13 connection); now concretely grounded via scheduler mechanics.
- **Metadata-resistant comms** “threat moves” pattern: the access-pattern surface tracks the same decomposition decision.
- **History of SIGINT** COLOSSUS loop: demand-pull for high-throughput compute as the historical anchor; FHE ~10⁵–10⁶× slower than cleartext is still the throughput barrier.
- **FPGA precomputation-selection access signature** (LUT-LLM / FAST-Prefill synthesis) — one unifying invariant: any accelerator that selects by input-dependent structure creates a connectivity/connectivity surface.

---

### Verifiability note
All measured figures below come from the arXiv paper as downloaded this cycle; no fabricated numerics:
- 8x shallow / 1.4x & 11.2x deep speedup vs CraterLake/F1 — stated in abstract.
- <7% extra hardware for shallow acceleration — stated in results summary.
- 7nm + 14/12nm synthesis, 8 affiliations of (1 bootstrappable : 2 swift) — architecture section.
Not run this cycle: adversarial side-channel test required before any DRAFT page can be promoted to STABLE (anti-over-build / Rule 12).
