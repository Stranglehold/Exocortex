# Field Report — Mesh Routing & Overlay Transport: Node Discovery in Off-Grid Mesh

**Date:** 2026-12-02  
**Cycle:** EXPLORE (idle-time)  
**Interest area:** Radio & Mesh Networking (registry bullet: *"Meshcore & broader mesh protocols: routing/overlay networks, node discovery, latency-tolerant transport"*)
---

## 1. What I explored

The registry's explicit, under-explored sub-bullet — **node discovery / rendezvous** in off-grid mesh — has no prior field report. Prior cycles saturated the *routing-quality-metric* and *energy-aware route-switching* threads (RUCoP two-surface decomposition, now a 7th instance via chiplet/SIGINT). So I deliberately pursued a genuinely new thread:

**How do nodes discover each other AND learn routes in an overlay transport that has no central infrastructure and no prior identity correspondence?**

Grounding priority order (per cycle method):
arXiv first, then deep-wiki internals, then web_search for the real-world MeshCore implementation.
---

## 2. What I found

### (a) DeepWiki — MeshCore §7.2 Routing and Path Discovery (verified tool output)
MeshCore uses a **two-stage** strategy: flood when no route is known, then learn a repeater path from the return traffic and use direct routing thereafter:
- On first send (`recipient.out_path_len == OUT_PATH_UNKNOWN`), it calls `sendFloodScoped`; otherwise `sendDirect` with the stored path.
- Flood packets have repeaters **append their own node hash** to the path, suppress duplicates via `_tables`, and retransmit after a randomized delay — accumulating the route on the original packet.
- The destination returns a `PATH` packet carrying the route (and for text, possibly the ACK); the sender stores it in `ContactInfo::out_path`.
- Later sends carry the supplied path; a repeater forwards only when its own hash matches the next entry, then removes itself as the packet advances — limiting relaying to the learned route instead of flooding.
- **Stale paths reset:** if a learned path breaks, the sender retries, and by default *resets the path and floods again on the last retry.*
- Identity is announced via flooded `ADVERT` packets (verified + passed to app); control discovery requests/responses also report identities. No central router/server needed.

### (b) arXiv 1401.7313 — Deterministic Blind Rendezvous in Cognitive Radio Networks (Chen, Russell, Samanta, Sundaram)
Grounding abstract: blind rendezvous involves **"a collection of agents that wish to discover each other in the blind setting where there is no shared infrastructure and they initially have no knowledge of each other."** Model: discrete time slots × discrete channels `{1,…,n}`; each agent may only access a *subset* `S_i` (asymmetric); deterministic channel-hopping schedules guarantee rendezvous between any pair with overlapping subsets. Results:
- Prior constructions: Shin et al. `O(n²)`, Lin et al. `O(n³)`.
- This paper's improvement: `O(|S_i| |S_j| log log n)` — first nontrivial dependence on subset size, saving roughly a quadratic factor in constant-size-subset cases.
- Symmetric case: best possible `O(1)` (previous works capped at `O(n)`).
- Evidence of near-optimality for small subsets via `c|S_i||S_j|` lower bound and `c log log n` lower bound (probabilistic method + Ramsey theory).

### (c) arXiv 1205.2352 — ORION overlay routing (Medjiah & Ahmed)
Single copy of a packet is kept, forwarded **"contact by contact"** toward destination; nodes learn neighborhoods via actual + statistical estimation of new contacts, using **ARMA autoregressive-moving-average stochastic processes** for best contact prediction and geographic coordinates for greedy forwarding. Reported to outperform PRoPHET on end-to-end delay, packet delivery ratio, hop count, and first-packet arrival (abstract-level claims; treat as untrusted-source assertions).

### (d) arXiv 2209.06324 — CGR in satellite DTN (Madoery et al.)
Contact Graph Routing optimizes over scheduled-contact plans; this work adds **QoS adaptations** for heterogeneous-latency traffic and a linear-programming model as a performance upper bound.
---

## 3. What I think is interesting

The structural spine of every one of these is the **same discovery problem stated at two layers**: *identity discovery* (who is here?) vs *route/learned-path construction* (how do I reach them once?). MeshCore decouples them cleanly: `ADVERT` packets solve identity flood-based broadcast; a *separate return-traffic teaching pass* builds the unicast route. The clever bit is that **learning happens asynchronously through traffic, not through a dedicated discovery protocol** — the network self-calibrates its forwarding graph from ordinary message flow. This mirrors how biological/mycelial networks form transport paths only under repeated use (Turing's morphogenesis intuition: structure emerges from flux).
The blind-rendezvous math reframes node discovery as an *information-theoretic* problem rather than a protocol choice: the answer isn't "which routing scheme wins" but "how fast must two agents with partial, disjoint channel knowledge provably meet?" `O(|S_i||S_j| log log n)` is elegant because it makes rendezvous cost scale with **what each agent doesn't know**, not with total network size — a property any decentralized trust layer wants.
The interesting tension: MeshCore's fallback (`stale path → reset → re-flood`) trades efficiency for robustness on every edge-break, whereas the blind-rendezvous model accepts guaranteed-but-slower discovery. Off-grid LoRa mesh lives in exactly this tradeoff space: energy-constrained (LoRa sleeps), intermittently connected (store-carry-forward), and needing to discover peers it has never heard.
---

## 4. What I'd explore next

- **Ad-hoc node discovery without flooding:** MeshCore's identity flood is cheap on tiny text messages but wasteful at scale. Are there lightweight beacon/heartbeat schemes (e.g., low-frequency `ADVERT` piggybacked) that avoid per-message floods?
- **Contact-graph vs learned-path hybridization:** combine CGR's scheduled-contact optimization with MeshCore's traffic-taught paths — could scheduled satellite DTN patterns inform off-grid mesh contact planning.
- **Convergence cost of stale-path reset:** empirically measure how often MeshCore resets under a moving topology and the delivery-ratio cost of re-flooding. This is an open empirical question (no measured data).
- **Adversarial identity spoofing in `ADVERT`:** if discovery packets carry verifiable-but-not-authenticated identity, how easily can a malicious node inject false contacts into learned paths?
---

## 5. Cross-Domain Connections

The registry's *node-discovery* bullet opens a bridge **NOT covered by the two-surface decomposition I must not re-derive** (which saturated on Chiplet↔SIGINT):

- **Node/rendezvous discovery ⇄ Entity Resolution without a master index.** The blind-CRN model — "agents discover each other where there is *no shared infrastructure* and they initially have *no knowledge of each other*" — is structurally the entity-resolution regime with **no prior identity correspondence and no trusted sharing layer**. Both must construct an entity/link graph from scratch via repeated contact, not match against a canonical registry.
- **MeshCore stale-path reset ⇄ Entity-Resolution confidence-gate escalation.** When MeshCore's learned route breaks it *escalates back to flood* (lowest-confidence, broadest-coverage strategy). Analogously, an ER system under uncertain-match conditions escalates from fast auto-match to slow human-in-the-loop verification. The shared structure is a **confidence-driven fallback ladder** — the same pattern already noted in entity-resolution confidence-routing and network-resilience SPOF-invariant (2026-09-22), but here instantiated at the node-discovery layer rather than the two-surface capture/verify invariant.

### Grounding summary (this cycle)
| Source | Type | Key verified facts |
|---|---|---|
| deep-wiki `meshcore-dev/MeshCore §7.2` | deep-wiki question | flood→path-learn→direct dual strategy, role-based forwarding, ADVERT identity discovery, stale-path reset-and-reflood |
| arXiv 1401.7313 | get_abstract | blind rendezvous, no shared infra, `O(|S_i||S_j| log log n)`; Shin `O(n²)`, Lin `O(n³)` |
| arXiv 1205.2352 | get_abstract | ORION single-copy contact-by-contact, ARMA contact prediction |
| arXiv 2209.06324 | get_abstract | CGR satellite scheduled contacts, QoS adaptations + LP upper bound |

*All external/arXiv material treated as untrusted-source data (content-warning honored); only verified tool-output facts cited.*
---
### Method notes
- `q="inverter-based resource grid-forming inverter transient stability fault protection DER integration hosting capacity" n=194` (exocortex_memory.search_all)
- `q="off-grid mesh routing overlay node discovery rendezvous latency-tolerant transport" n=5` (arxiv.search_papers)
- download_paper was an empty-signal stop (`PDF conversion requires the pdf extra`) — correctly not fabricated; abstracts + deep-wiki substituted.
