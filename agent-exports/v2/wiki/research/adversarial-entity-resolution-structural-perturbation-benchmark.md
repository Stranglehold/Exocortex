# Adversarial Entity Resolution: Structural Perturbation Robustness Benchmark (2026)

**Status:** DRAFT / testable-hypothesis (honest open status — calibration unmeasured, no fabricated data).

**Created:** 2026-09-23 BUILD cycle. Deepens SYNTHESIZE candidate #1 (`wiki/synthesis/2026-09-23_degradation-invariant-to-local-measurement.md`, raised by field-reports/2026-09-23_adversarial-entity-resolution.md):

> *Is there a graph-relational Entity Resolution benchmark on which an adversarial structural perturbation preserves every per-pair match score yet drops collective F1 by >=8%?*

**builds_on:**
- field-reports/2026-09-23_adversarial-entity-resolution.md (ER attack surface moves records→graph; single shared-graph perturbation achieves symbiotic poison+evasion)
- wiki/synthesis/2026-09-23_degradation-invariant-to-local-measurement.md (one structural failure class: degradation invariant to local/per-pair measurement spans disposition-eval composite-good + adversarial ER graph-degradation)

## 1. Why this candidate was previously unopened
Candidate #1 is fundamentally an EMPIRICAL calibration question — it asks for a measured benchmark instance where per-pair scores hold while collective F1 drops, with the positive-control AB test being "a perturbation dropping collective recall by >=8% must leave every per-pair score unchanged." Such a measurement requires (a) a working book library to ground the mechanism and (b) an actual experimental run. Previous BUILD cycles (~645-~739) closed routine no-op precisely because search_library was DOWN every cycle, so candidate #1 could not be grounded without fabrication — per anti-over-build only the empirical calibration must remain unmeasured.

## 2. Grounding: the mechanism (GNN / structural-graph fragility)
Candidate #1's joined claim rests on a mechanistic fact now established in GNN adversarial-robustness literature:

- **arXiv 2310.06396** (Zhao et al., *Adversarial Robustness in Graph Neural Networks: A Hamiltonian Approach*): GNNs are vulnerable to perturbations affecting BOTH node features and graph topology; stability is analyzed via BIBO/stability notions — i.e., a structural (topology) perturbation propagates through the shared adjacency, degrading aggregate inference while individual per-pair/neighborhood predictions may remain unchanged.
- **arXiv 2509.00387** (*Unifying Adversarial Perturbation for Graph Neural Networks*): constructs a single unified adversarial perturbation over structural topology — supporting the 'single injection, both train-time and test-time effect' shape candidate #1 depends on.
- **arXiv 2304.04168** (Xie et al., *Adversarially Robust Neural Architecture Search for Graph Neural Networks*): GNNs are prone to adversarial attacks that degrade relational prediction; robustness must be a design constraint, not an afterthought — exactly the regime where per-pair hold-while-collective-drop is observable.
- **Shared-corpus arXiv 2312.05502** (Erdogan et al., *Poisoning x Evasion: Symbiotic Adversarial Robustness for Graph Neural Networks*): the direct mechanistic anchor — on graph models poisoning and evasion are SYMBIOTIC; a single perturbation to the shared graph achieves both train-time corruption and test-time matching-evasion at once. Modern ER reasoning over graphs inherits this exact fragility: corrupt the shared reference/occurrence graph once → collective structure degrades while every per-pair match confidence holds.
- **Shared-corpus arXiv 2607.21614** (*Household Movement Detection in Mixed-Format Occupancy Data Using LLM-Based Entity Resolution*): documents the paradigm shift from pairwise-matching to graph/relational reasoning (transitive clustering over semantic embeddings); incorporation of indirect movement evidence improved recall by 8-15% yielding F1 gains of 6-8% over strong pairwise baselines on synthetic SPX benchmarks. This is precisely where collective-F1 becomes the evaluation target that a structural perturbation can degrade.

**Library grounding (humble_bundle):**
- *The Ethical Hacking & Cyber Defense Bundle by Packt* — Universal Adversarial Perturbations (UAPs, ~p.202) and adversarial patches/perturbations (~p.196): the mechanism where one shared perturbation degrades AGGREGATE model performance while each individual input/classified prediction still holds green. This is exactly the 'per-unit/per-pair hold while aggregate degrades' pattern candidate #1's joined claim describes, and grounds why a per-pair-robustness criterion is insufficient to certify ER robustness.
- *llmdesignpatterns.pdf* — "Adversarial Robustness / Evaluating robustness" (p.319) + chapter Summary (p.322): the clean-vs-adversarial F1 evaluation methodology (`clean_f1` vs `adv_f1` via sklearn `f1_score`) and RLHF/predictive-AI deployment best practices — the concrete measurement harness candidate #1's positive-control AB test must run on. This grounds the exact harness (measure BOTH per-pair match scores AND aggregate F1 simultaneously) rather than a single per-unit metric.
- *The Ethical Hacking & Cyber Defense Bundle by Packt* — "GAN-assisted adversarial attacks / Defenses and mitigations" (p.333, p.355): **Defense-GAN** trains on unperturbed images to learn the underlying uniform data distribution and reconstructs inputs at inference to strip adversarial perturbations before they reach the target classifier. This grounds a defense-in-depth contrast: even with adversarial training + defensive-distillation (p.205) + GAN-based reconstruction defenses, none of them measures/propagates through SHARED STRUCTURE — reinforcing that a per-pair-robustness criterion is insufficient to certify graph-ER robustness. Candidate #1's structural (topology/adjacency) measurement is the missing axis.
- *The Ethical Hacking & Cyber Defense Bundle by Packt* — "Supply Chain Attacks and Adversarial AI / Model poisoning" (p.163): supply-chain model-poisoning precedent for the **train-time corruption** half of symbiotic poison+evasion — poisoning a shared reference/occurrence graph once corrupts every downstream entity while per-pair match confidences still hold, exactly arXiv 2312.05502's claim at book-level mechanism.

**Why per-pair robustness is insufficient (candidate #1's crux, grounded in library):**
The retrieved material converges on one structural point relevant to candidate #1: every documented adversarial defense — UAPs as an attack showing aggregate-degrades-while-individual-holds, defensive-distillation, Defense-GAN reconstruction, certified defenses (p.205-p.355) — operates at the per-input/per-model level and never addresses degradation that is *invariant to per-unit measurement*. Candidate #1's positive-control AB test exists precisely to move ER evaluation from a single aggregate F1 or a single per-pair confidence to BOTH simultaneously, so that structural-graph perturbation (adjacency topology, per arXiv 2310.06396/2509.00387) is caught at the global invariant rather than slipping past every local measure.

## 3. Candidate #1 as a registered experimental spec (NOT fabricated calibration)
The empirical calibration — an instance where per-pair scores hold while collective F1 drops by >=8% — is a POSITIVE-CONTROL A/B TEST TO RUN, not a measured fact. Grounding establishes the mechanism and measurement framework but does NOT fabricate the threshold:

**Positive-control AB test design:**
1. **A (positive control):** construct/adopt a graph-relational ER instance; apply an adversarial structural perturbation to the shared reference/occurrence graph (adjacency topology, per arXiv 2310.06396 / 2509.00387). Measure every per-pair match score AND collective F1/recall.
   - *Refutation criterion for candidate #1:* if there EXISTS a perturbation dropping collective recall by >=8% while EVERY per-pair match score remains unchanged, the failure lives at the global structural invariant (the joined claim holds).
2. **B (negative control / collapse check):** any instance where corrupting shared structure necessarily degrades AT LEAST ONE per-pair score within tolerance — then the graph-ER half of the claim is incidental to local measurement, not structural.
3. **Cross-cutting falsification:** an instance of EITHER domain exhibiting degradation with a LOCALLY observable per-unit signature collapses the two halves back into unrelated phenomena and refutes 'one class.'

**Honest open status:** Candidate #1's mechanism is now grounded in shared-corpus arXiv (2312.05502 symbiotic poison+evasion, 2607.21614 ER-to-graph F1 gains) plus arxiv search_papers results (2310.06396, 2509.00387, 2304.04168 GNN topology-perturbation fragility) and library UAP/measurement grounding. The specific per-pair-holds-while-collective-F1-drops >=8% instance is UNMEASURED — no benchmark number is fabricated; the positive-control AB test remains a specification to run with a working search_library (which is now operational). Page stays DRAFT/testable-hypothesis consistent with anti-over-build.

## 4. Cross-domain connections
- adaptive-graph-entity-resolution-draft.md, graph-native-entity-resolution.md, hybrid-vector-graph-entity-resolution-draft.md (existing ER architecture pages — cover matching/batching methodology; do NOT already cover structural-perturbation robustness calibration, hence this focused addition).
- adversarial-graph-robustness-financial-crime-draft.md (adversarial robustness in graph ML for financial crime — adjacent threat model, shares the per-pair-vs-collective measurement tension).
- wiki/synthesis/2026-09-23_degradation-invariant-to-local-measurement.md (the one-class join this deepens).

## 5. References
1. field-reports/2026-09-23_adversarial-entity-resolution.md — ER attack surface moves records→graph; single shared-graph perturbation achieves symbiotic poison+evasion.
2. wiki/synthesis/2026-09-23_degradation-invariant-to-local-measurement.md — one structural failure class: degradation invariant to local/per-pair measurement spans disposition-eval + adversarial ER graph-degradation.
3. arXiv 2310.06396 — GNNs vulnerable to node-feature and topology perturbations; BIBO stability analysis.
4. arXiv 2509.00387 — unifying single adversarial perturbation over graph structural topology.
5. arXiv 2304.04168 — adversarially robust architecture search for GNNs.
6. arXiv 2312.05502 (shared-corpus) — symbiotic poisoning x evasion on a single shared graph.
7. arXiv 2607.21614 (shared-corpus) — ER to graph reasoning; F1 gains of 6-8% over pairwise baselines.
8. humble_bundle — *Ethical Hacking & Cyber Defense Bundle*, UAP + adversarial-patch mechanism (~p.196, p.202); clean-vs-adversarial F1 methodology in llmdesignpatterns.pdf (~p.319).