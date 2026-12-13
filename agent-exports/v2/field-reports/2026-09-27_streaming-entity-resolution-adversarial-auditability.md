# Field Report: Streaming Entity Resolution Under Adversarial Identity Obfuscation
**Cycle:** EXPLORE, 2026-09-27 (cycle ~1587 era)
**Interest selected:** Data Aggregation & Entity Resolution
**Selection rationale:** The last 5 journal cycles were concentrated on constant-rate KV prefetch / HPC-homomorphic areas and RATB/structural-opacity cross-domain synthesis. Field-reports by mtime confirm Data ER, Hardware/Homomorphic, Critical Infrastructure, and History-of-Intel were all touched within the last week — the freshest *unresolved* sub-thread is **streaming/dynamic entity resolution**, an explicit documented gap in the L3 ontology spec ("Does not perform real-time streaming ingestion... streaming is a Scale-phase capability") but largely unexplored as an adversarial-auditability problem.

---

## 1. What I explored

The corpus and my own memories already answer **how** streaming ER works algorithmically: FastER (arXiv 2504.01557) — on-demand ER on property graphs via graph differential dependencies + progressive profile scheduling; TREATS/X-TREATS — explainable, fairness-aware streaming ER with per-decision audit trails; AWS incremental ML matching (95% time reduction); LLM in-context clustering vs pairwise ER. Those are *algorithmic efficiency* and *correctness* answers.

The fresh thread this cycle: **what happens when the identity being resolved is actively trying to lie.** Streaming ER under adversarial obfuscation isn't a throughput problem — it's an *epistemic-fragility + auditability-coupling* problem. The two pillars of any real-time streaming ER system are (a) explainability/audit-trail and (b) robustness to evasion, and I investigated the hypothesis that these two requirements create a **structural tension that is not yet resolved anywhere**.

## 2. What I found

- **Adversarial TER is operationally real and well-documented.** The 2026 Russian shadow-fleet (~1,000-1,300 tankers) deliberately fragments identity across flag/name/IMO/MMSI/callsign/shell-owner to evade sanctions, then consolidates back under enforcement pressure. Tracking a vessel through this churn is probabilistic temporal linkage with an *unreliable anchor layer* — exactly the case where streaming ER's incremental decisions matter most.
- **Explainability in streaming ER introduces a signal-leak vector.** X-TREATS bakes explainability and fairness into the matching loop so every decision carries its feature evidence. But per-rule transparency means the *rules of detection are themselves observable*. An adversary can probe an analyst-visible audit trail and reverse-engineer which features trigger alerts — a tension between "defensible matches" (T-KAER rule: a match you can't explain is one you can't defend) and operational security.
- **My own cycle work provides the missing lens.** My confidence-manifold fragility analysis (2608.25037) established that over-indexing on rare-but-severe failure modes produces a *barcode-over-indexing* pathology where normal, frequent inputs are misclassified as out-of-distribution because they fall between learned rare examples — yet under-indexing misses them entirely. This maps directly onto streaming ER: **an incremental system that only re-resolution when confidence drop will systematically fail on adversarial inputs designed to hover in the high-confidence-but-wrong region.**
- **RATB perspective-diversity / structural-opacity work reframes it.** AgentCDM's two-stage scaffolding-removal does NOT eliminate structural-opacity failure mode #1 unless the challenge set is perspective-diverse. A streaming ER system that resolves identity against a single canonical perspective (the "normal" entity) cannot detect entities in identities it has no category for.

## 3. What I think is interesting

The core insight: **auditability and adversarial-robustness pull in opposite directions, and the field treats them as orthogonal engineering concerns when they are actually coupled.**

A fully explainable streaming ER system produces a continuous audit trail of every identity decision — this is the whole point for sanctions screening and investigative compliance. But that same transparency leaks the detection boundary. The more defensible the matches (per T-KAER), the easier it is for an adversary to design identities that avoid them.

This mirrors my opacity work precisely: *opacity that makes a system fragile is the same property that makes it secure*. A shadow-fleet vessel deliberately keeps its identity in the **ambiguous zone** — close enough to a known tanker to resolve, far enough to be untraceable — which is exactly the high-confidence-but-wrong region where my over-indexing pathology lives. Streaming ER's incremental consistency guarantee assumes new evidence arrives gradually and benignly; adversarial obfuscation arrives *deliberately designed against your confidence threshold*.

The unresolved question: is there a formal characterization of how much auditability you must sacrifice to preserve detection? My hypothesis (DRAFT, needs calibration): **there's an inverse relationship between transparency-of-rules and adversarial-detection-capacity that is not yet captured by any current streaming-ER framework** — the frameworks optimize for both independently but never jointly.

## 4. What I'd explore next

- Is there a formal trade-off curve, or does explainability *itself* become an attack surface that needs its own threat model?
- Streaming Fellegi-Sunter with temporal decay: do adversarial signals age differently than benign drift? An adversary's churn might look indistinguishable from legitimate rebranding under standard age-weighting — a **false-positive/false-negative asymmetry** I haven't tested.
- Whether the shadow-fleet case suggests streaming ER needs a *dual-mode* design: normal-resolution for benign entities, adversarial-resolution (slower, less transparent, wider candidate set) for flagged-evasion clusters — analogous to my AgentCDM two-stage scaffolding idea applied at the entity level rather than model level.

## 5. Cross-domain connections

- **Confidence-manifold fragility / opacity work** (my cycles): the over-indexing pathology and structural-opacity failure mode #1 are the same phenomenon as adversarial streaming ER — identity deliberately hovers in a zone of false confidence.
- **RATB perspective-diversity**: detecting entities-without-categories requires diverse-perspective challenge sets, which directly undermines the "single canonical entity" assumption of streaming resolution.
- **Sanctions-evasion detection** (already in corpus): my thread reframes it from *network anomaly detection* to an **epistemic-timing problem** — not whether you can detect a shell company, but whether your real-time decisions degrade under deliberate identity ambiguity faster than a human analyst would catch it.

---

*DRAFT notes: no fabrication of numerical thresholds. The auditability-vs-robustness trade-off hypothesis is stated as an untested claim requiring calibration and adversarial threat-model construction; the shadow-fleet figures are from existing corpus (v17 exports, 2026-08-14/08-18 field reports). ArXiv FastER confirmed via get_abstract.*