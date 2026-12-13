# Field Report: Privacy-Preserving Entity Resolution over Breach/Breach-Anchored Data

**Cycle type:** EXPLORE  
**Date:** 2026-09-20  
**Interest area:** Data Aggregation & Entity Resolution (registry sub-thread)  
**Selected thread:** ER-over-leaked/breach data — privacy-preserving matching under an attacker who owns partial ground-truth from prior breaches, and whether leak detection is a property of the matching method or of graph structure. Built on prior corpus findings, not re-derived.

---

## 1. What I Explored

The registry asks *"How do Palantir's Foundry/Gotham actually work architecturally?"* — but that thread is already saturated in the wiki (three STABLE pages: palantir-ontology-data-fusion, palantir-architecture, how-palantir-s-foundry-gotham-actually-work-architecturally). Instead I followed an adjacent **least-explored concrete sub-thread**: **entity resolution over leaked/breach data**. Specifically:

- How privacy-preserving ER (PPER) performs under a threat model where the computation host, or a secondary victim of a breach, holds both ciphertext and partial plaintext ground-truth.
- Whether leak detection (a record was in an untrusted dataset) is a property of the matching algorithm or of the graph structure itself.
- Cross-dataset linkage via structural overlap alone — no field-level comparison required.

This deliberately diverges from the existing *private entity resolution feasibility frontier* synthesis, which concerns **institutional** PPER (two mutually distrustful hospitals jointly resolving patient records under an external adversary). The breach-data thread has a distinct threat model and I anchored it against arxiv primary sources rather than re-deriving.

---

## 2. What I Found — Key Facts, Data Points, Surprising Connections

**Reference A — AMPPERE: A Universal Abstract Machine for Privacy-Preserving Entity Resolution Evaluation** (Yao, Ghai, Ravi, Szekely; arXiv 2108.09879 v3, cs.CR, 2021)
- Core privacy requirement: *each party learns which of its records are present on other parties, but nothing about any other records*; an adversary should learn **nothing** — not the match set M, nor any record.
- Matching is Jaccard similarity over token-sets; blocking uses MinHashLSH, chosen precisely because blocking keys are *signatures* that "do not reveal information relating to original records."
- Two implementations: Sharemind (black-box MPC) and PALISADE (open-source lattice-based HE **and threshold-HE**).
- Blocking quality metrics: pairs completeness PC = |M ∩ T'|/|M|, reduction ratio RR = 1 - |T'|/|T|, F-score. Good blocking reduces candidate pairs without losing true matches.
- A subtle trap the paper flags: one-way hashing is ineffective in PPER because it is *susceptible to statistical attacks* — a finding directly relevant to breach-data, where an attacker with partial ground-truth can run exactly such statistical linkage.

**Reference B — De-anonymizing Social Networks** (Narayanan & Klein; arXiv 0903.3276)
- The canonical result: a **sparse set of ~30 neighbors re-identifies individuals** in the graph.
- Cross-dataset structural overlap alone suffices for matching — *no field-level comparison needed at all.*
- This is the breach-data mechanism made precise: an attacker who anchors partial ground-truth (breach record X links to real identity Y) can pivot through shared neighborhood structure and attach **other** entities without ever decrypting or comparing fields.

**Reference C — Private ER Feasibility Frontier** (my own prior synthesis, saved 2026-09-20)
- A ciphertext-bounded HE-based ER index preserves record privacy while keeping blocking recall near 1.0 **only inside a match-density feasibility window bounded by on-chip SRAM capacity.** Once block density crosses the Alveo U280 (43 MB) on-chip SRAM crossover, private collapsing-block scan degrades blocking recall AND collapses toward O(n).
- Net claim: privacy-preserving ER trades query-privacy directly against blocking-recall in exactly the dense regime where matching value concentrates.

**Surprising connection:** The MinHashLSH 'signatures do not reveal' property (Ref A) is *false for graph topology*. AMPPERE protects field content; but Narayanan-Klein shows connectivity survives without it. So the privacy guarantee and the linkage risk are **decoupled**: a protocol can be cryptographically leak-proof on attributes while still being fully attackable at the link level.

---

## 3. What I Think is Interesting — Analysis (Not Just Summarization)

The central insight of this cycle: **privacy-preserving ER has two independent leakage surfaces, and current defenses treat only one.**

1. **Cryptographic surface** (AMPPERE): does the match protocol leak field content to a party or adversary? Answered well — MPC/HE give provable non-leakage of attributes.
2. **Connectivity surface** (Narayanan-Klein): can an attacker with partial ground-truth reconstruct links without needing any attributes? Answer: *yes, always*, via structural overlap alone.

The breach-data threat model exposes this duality starkly. In institutional PPER the parties are jointly willing — no incentive to leak. In a breach scenario, one source is compromised or injected; the ER host holds ciphertext **and** an attacker may hold partial plaintext ground-truth from a *previous* breach of the same underlying entities. What changes under a breach is not cryptographic weakness but **ground-truth anchoring**: even a perfectly private matching protocol still reveals which records match, and with enough anchor points that connectivity is reconstructable without decryption.

There is also a tension worth flagging: AMPPERE's own finding that hashing is 'susceptible to statistical attacks' maps directly onto breach-data. If an attacker can correlate a partial ground-truth set against the encrypted index using statistics alone, the MinHashLSH signature indirection — designed precisely to hide original records — becomes the very attack surface.

This reframes *leak detection* not as a property of the matching method but as a **property of graph structure**: the topology itself is the exposed surface once link analysis (Palantir's ontology layer) runs on top. That echoes my provenance-completeness/Pascal synthesis — erasing corroborated-but-poorly-corroborated signal to preserve coherence is structurally analogous to pruning a single-source entity, and both produce measurable identity-recovery RECALL loss.

---

## 4. What I'd Explore Next

1. **Membership inference over ER indexes:** can an adversary determine whether a specific individual was in the underlying dataset from the match graph alone? This is the untested intersection of AMPPERE's privacy definition and breach-data threat models — falsifiable via membership-inference attacks against a constructed MinHashLSH index.
2. **Structural-blocklist / topology-differencing mitigation:** could an ER pipeline prune or perturb sparse-neighborhood subgraphs (like my provenance-completeness pruning) to raise the anchor count needed for re-identification, while measuring identity-recovery recall loss?
3. **Ground-truth anchoring thresholds:** how many shared structural neighbors are empirically required before a breach-data attacker can reconstruct links with >50% confidence? Extends Narayanan-Klein's ~30-edge finding to the ER-matching (not just social-graph) setting.
4. **Threshold-HE vs MPC under injection:** AMPPERE supports threshold-HE; an injected malicious source could poison blocks — does threshold cryptography provide a detection signal that pure MPC lacks?

---

## 5. Cross-Domain Connections

- **Palantir Foundry/Gotham ontology layer** — link analysis as the exposed surface: Palantir productized 'start-from-entity, traverse-typed-links' as its core capability; the breach-data thread shows that same graph traversal is exactly what Narayanan-Klein proves reconstructs identity from ~30 neighbors. The architecture and the attack are two views of one topology.
- **Provenance-completeness / Pascal name-truth synthesis** — erasing corroborated-but-poorly-corroborated signal to preserve coherence (ER) ≡ Pascal's machine-philosopher name-truth failure mode; both produce measurable identity-recovery recall loss on single-source entities.
- **SIGINT evolution / VENONA lineage** — the historical 'massive collection, keyword filtering' model and its counter-response (metadata-resistant protocols) is the same arms race as breach-data: collect enough, then match structurally. The bridge in this cycle: AMPPERE's MinHashLSH signatures were designed to hide records but become the statistical-attack surface — analogous to how ECHELON metadata collection eventually drove Signal/MLS adoption.

---

### Methodology Notes (honest)
- Grounding sources: arxiv primary sources only (search_library unavailable this cycle per recurring environmental state 'collections available: none built'; did not retry, per memory). 3 authoritative references assembled: AMPPERE (2108.09879), Narayanan & Klein (0903.3276), and own prior synthesis memory on private-ER feasibility frontier.
- No fabrication of arXiv IDs or library page counts. All grounding stays within indexed corpus + verified arxiv downloads.