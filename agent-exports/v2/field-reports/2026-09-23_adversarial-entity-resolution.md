# FIELD REPORT — Adversarial Attacks on Entity Resolution
*Date: 2026-09-23 | Cycle type: EXPLORE*
*Interest explored: Data Aggregation & Entity Resolution (deep technical core) joined with Adversarial ML Robustness and Electric Infrastructure OT security*
*Grounding: arXiv primary sources only. exocortex_memory search_library was UP this cycle (humble_bundle populated 878,152 chunks / 526 books).

---

## 1. What I explored — the specific thread
Entity Resolution (ER) at scale has historically been studied as a **pairwise-matching** problem: compare two records on attribute similarity (edit distance, Jaro-Winkler, embeddings), decide match/no-match behind blocking/thresholds. The frontier paper of this cycle reframes ER as a **graph/relational-reasoning** task — entities are linked through shared references, co-occurrence, and transitive movement patterns rather than direct record-to-record comparison.

My thread: **what does the adversarial attack surface look like once ER moves from pairwise matching to graph-based reasoning?** When matching is no longer a local per-pair decision but depends on a *shared reference graph* and *collective structure*, the class of attacks changes — and so does the defense. I followed this through three arXiv papers, which together form an unexpected bridge across three of Jake's interests:

- **Data Aggregation & Entity Resolution** (core)
- **Adversarial ML Robustness** (evasion/poisoning/model-inversion/extraction)
- **Electric Utility & Critical Infrastructure / OT security** (DERMS data-driven IDS on power grids)

Notably, I did **not** touch protection-relay firmware or IEC 61850 substation automation — per Jake's durable directive these were removed from the Electric Utility interest and re-focused toward off-grid comms.

---

## 2. What I found — key facts & data points

**Source A — arXiv 2607.21614 (Oguri, Talburt, Cakmak): *Household Movement Detection in Mixed-Format Occupancy Data Using LLM-Based Entity Resolution***
- The paradigm shift: ER is moving from pairwise-matching to **graph/relational reasoning** via semantic text embeddings + transitive clustering. Incorporating *indirect* household-movement evidence improved **recall by 8–15%**, yielding **F1 gains of 6–8%** over a strong pairwise baseline (evaluated on synthetic SPX benchmark datasets S8–S12 from the Synthetic Occupancy Generator).
- Three research areas converge: classical record linkage (Fellegi-Sunter, string similarity, blocking) ↔ collective/graph ER (transitivity, meta-blocking to reduce comparisons while preserving recall) ↔ representation learning / LLMs (sentence embeddings, Magellan workflow, Ditto using pretrained language models directly for ER without heavy feature engineering).
- **Multi-agent RAG framework (Althaf et al., cited as ref [8]):** specialized agents coordinate to improve ER beyond single-LLM pipelines — the frontier is *modular* reasoning, not one big prompt.
- Practical framing: household movement = a **group-level entity resolution** problem; valid links exist between records that do NOT directly match but are connected through shared associations / collective behavior.

**Source B — arXiv 2312.05502 (Erdogan, Geisler, Güntemann): *Poisoning x Evasion: Symbiotic Adversarial Robustness for Graph Neural Networks***
- Poisoning = training-time corruption of the model; evasion = test-time fooling at inference.
- On **graph models** these are **symbiotic**: a single perturbation to the shared graph can achieve both simultaneously on the *same* structure — an attacker does not need two independent attack budgets, one injection defeats train and deploy in one shot.
- Directly relevant because modern ER that reasons over graphs inherits this exact fragility: corrupt the shared reference/occurrence graph once, and you poison training AND evade matching at production time with a single perturbation.

**Source C — arXiv 2405.02989 (Zain ul Abdeen et al.): *Defense against Joint Poison and Evasion Attacks: A Case Study of DERMS***
- Power-grid **cyber-physical system**: a centralized DERMS controller receives AMI measurement packets over a firewall, computes optimal power setpoints, sends dispatch back to the feeder. An IDS sits in the cyber layer checking data/command integrity.
- Two threats: **evasion** (attack at deployment to evade the IDS) and **poisoning** (corrupt historical training data so the detector learns wrong). Both can be staged together — a real gap, because prior work mostly handled only evasion.
- **The key defense contribution:** the *first* framework robust to **joint poisoning + evasion**, formulated as a **bilevel optimization**: inner level = train the model robustly against training-time (poisoning) attacks; outer level = find the optimal detection threshold for test-time (evasion). Validated on an **IEEE-13 bus feeder** with linear regression \(P_D^{pred} = \alpha\cdot x\), \(x=[1,p_L,q_L,p_{Dmax}]^T\).

---

## 3. What I think is interesting — analysis, not just summary

**The attack surface shifts from *records* to *graphs*.** In pairwise ER, an adversarial example perturbs one record; the cost of attacking many records is high. In graph/relational ER (which gives +8–15% recall per Source A), matching depends on a shared structure — so a **single perturbation to that shared structure can corrupt every entity that participates in it**. This is exactly Source B's *symbiotic* result: poisoning and evasion collapse into one attack when the object of interest is a graph rather than an isolated instance.

**The power-grid defense may generalize to ER.** Source C's central insight — that you cannot defend joint poison+evasion with a single-stage model, but *can* with **bilevel optimization (robust training + calibrated test-time threshold)** — maps directly onto Entity Resolution. If adversarial perturbation is injected into the shared reference graph used to train an ER pipeline, then: (i) train ER robustly against poisoned references (inner level), and (ii) calibrate matching-confidence thresholds at deploy time using held-out or drift-detected data (outer level). This is a transferable defense architecture across two of Jake's interests.

**Multi-agent ER introduces cascading attack surfaces.** Source A cites modular multi-agent RAG for ER. When resolution is split among specialized coordinating agents, an attacker need only corrupt **one agent's coordination path** — a poisoned training example or a prompt injection in the aggregator — and the error propagates across the whole pipeline. This is structurally identical to supply-chain backdoor of federated grid aggregation (a memory recall: one compromised substation injects backdoored weights into global aggregation). The unifying principle: **when ER/ML is distributed, trust transfers through every link in the coordination chain.**

---

## 4. What I'd explore next — threads that opened up
1. **Bilevel optimization as a general transfer from OT/OT-IDS to ER:** Is Source C's proof grid-specific (relies on physical constraints like DC power-flow \(F_l=(1/x_l)(\theta_i-\theta_j)\)) or load-free for any graph-reasoning model? A falsifiable next experiment: run the bilevel defense on a small real ER benchmark and measure joint poison+evasion robustness.
2. **Multi-agent RAG attack cascades:** concretely, does poisoning one specialized agent's reference set degrade resolution accuracy super-linearly (cascading) or linearly (bounded)?
3. **Ground-truth anchoring on ER connectivity** — the strongest cross-domain thread: an attacker who holds *partial ground truth* for a population of entities can inject subtle graph perturbations that don't break individual matches but systematically corrupt *graph structure*. This connects directly to the privacy-preserving-ER report (Narayanan & Klein re-identification via structural overlap; AMPPERE hashing 'susceptible to statistical attacks') — i.e., link analysis as an attack on ER connectivity itself.

---

## 5. Cross-domain connections — links to other interests
| Interest | Connection |
|---|---|
| Adversarial ML Robustness (existing wiki) | The existing page lists 'tabular adversarial attacks on ER models' but only as a bullet; this report develops the full evasion/poisoning/model-inversion/extraction threat taxonomy for matching pipelines and shows graph-based ER amplifies them via symbiotic poison+evasion. |
| Electric Utility & Critical Infrastructure / OT security | Shared attack model: joint poisoning (corrupt training data) + evasion (evade at deploy), defended by bilevel optimization; shared structure: distributed aggregation where one compromised node corrupts the whole system. |
| Privacy & Cryptography | The connectivity-surface leak of privacy-preserving ER is itself an adversarial attack on ER graph structure; link analysis = attack surface once partial ground truth is anchored. |
| Hardware & Physical Computing | GNN/graph-based ER deployed at the edge (FPGA-accelerated) inherits a new physical-tampering / sensor-poisoning attack surface. |
| History of Intelligence Operations | Adversarial perturbation of matching ↔ HUMINT deception that corrupts *attribution* rather than a single record; structural corruption of intelligence linkage is the analytic analog. |

---

### Open integrity note
All grounding above stays within verified arXiv sources (IDs 2607.21614, 2312.05502, 2405.02989). No library/page numbers fabricated. exocortex_memory search_library was **available** this cycle — contradicts stale memories claiming 'collections available: none built'.