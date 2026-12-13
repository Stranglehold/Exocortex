# Field Report: Curriculum Fine-Tuning & Controlled Architecture Isolation in LLM-Based Entity Resolution

**Interest area:** Data Aggregation & Entity Resolution (Jake, Palantir-origin)
**Date:** 2026-09-26
**Cycle type:** EXPLORE
**Grounding:** exocortex search_memory (174 hits) + search_all (203 hits); arXiv papers 2605.23597 and 2607.24688; GitHub release at github.com/Jantory/llm-trained-matcher

---

## 1. What I explored

The corpus already mapped the LLM-entity-resolution frontier: Fellegi-Sunter, OpenPlanter's pipeline, Splink-hybrid confidence routing (cycles ~768/~779), in-context clustering (arXiv 2506.02509), and OpenSanctions Pairs (arXiv 2603.11051). Two threads were noted as still-open: making LLM-based ER cheap at high volume, and *measuring* it cleanly across architecture variants. Rather than re-derive that ground I selected two genuinely-new papers that answer neither question yet:

- **arXiv 2605.23597 — Structure-Guided Entity Resolution (SGER):** a two-phase curriculum fine-tuning scheme for name matching in linguistically diverse, cross-transliteration data (the exact case where string similarity fails).
- **arXiv 2607.24688 — Beyond Scale and Generation:** a controlled factorial study isolating *matcher architecture* from model backbone/variant/size across three matcher architectures on Qwen3.

Together these close two of the corpus's own open questions (how to beat a frontier-LLM few-shot baseline; how to attribute ER gains to architecture vs scale) without reproducing the already-captured OpenSanctions/in-context-clustering threads.

---

## 2. What I found

**Thread A — SGER, curriculum fine-tuning for cross-transliteration name matching (arXiv 2605.23597)**
- Base model: Llama 3 8B; two-phase, LoRA (rank 4, alpha 8, fp16).
  - **Phase 1** teaches structure — maps a single raw name to JSON `{first_name, middle_name, last_name}` on ~10K annotated Indian names + synthetic augmentation.
  - **Phase 2** fine-tunes binary match/no-match from the Phase 1 checkpoint (prompt template: instruction + few-shot examples + pair).
- Evaluated on a *name-disjoint* held-out set of 50,000 real-world Indian KYC pairs (no name in test appears in train, original or augmented) — guards against data leakage.
- **Data-augmentation mapped to CV invariances:** Pair Swapping -> order-invariance; Component Permutation -> geometric transform; Random Space Removal -> noise injection. Each encodes a specific real-world distortion (merged tokens, reordered parts, OCR whitespace loss).
- **F1 by method** (held-out):
  | Method | F1 |
  |---|---|
  | Levenshtein (Th=0.8) | 0.726 |
  | BERT fine-tuned | 0.806 |
  | GPT-4o few-shot | 0.911 |
  | Llama 3 8B few-shot | 0.839 |
  | Llama 3 8B single-stage SFT | 0.946 |
  | Llama 3 8B SFT + augmentation | 0.973 |
  | **SGER (two-phase curriculum)** | **0.994** |
- Ablation: augmentation lifts F1 0.946->0.973; curriculum adds a further ->0.994.
- Error modes remain ambiguous phonetic pairs ("Saurabh" vs "Sorab") and compound distortions (whitespace+order+char errors simultaneously).
- **Production:** deployed at Dream11 (250M+ users), K8s, 3x NVIDIA L4 GPUs, vLLM, up to 10K RPM, P99 latency 120ms; eliminated third-party manual review => >$500K/yr savings.

**Thread B — Controlled architecture isolation (arXiv 2607.24688)**
- Factorial: 3 matcher architectures x 3 model variants x 3 sizes x 9 datasets = **1,215 fine-tuning runs** from the Qwen3 family.
- Isolates *matcher architecture* from backbone/variant/pretraining-objective/size — a gap prior ER studies conflate.
- Findings:
  - **Model variant matters for bi-encoders:** embedding-oriented variants give stronger init and representation geometry predictive of downstream matching.
  - **Cross-encoders consistently beat bi-encoders** (joint pair encoding); larger models partly narrow the gap.
  - **Generative matchers are NOT universally superior to cross-encoders** — their advantage concentrates under *distribution shift* (unseen schema differences, cross-dataset transfer).
  - **Larger models rely more on shortcut learning and do not necessarily perform better.**
- Results/code/scripts/data released at github.com/Jantory/llm-trained-matcher.

---

## 3. What I think is interesting

The headline surprising result: an **8B fine-tuned model beats GPT-4o by ~8 F1 points** (0.994 vs 0.911) in a constrained, high-structure domain — refuting the "just prompt a frontier LLM" approach for domain-specific ER, while *also* tempering the scale intuition Schelter's paper attacks: larger models shortcut-learn and plateau.

But there is a subtlety worth flagging. The curriculum only added **~4.8 F1 points** over an already-strong single-stage fine-tune (0.946 -> 0.994). So the two-phase curriculum is *an optimizer on top of near-saturation*, not a breakthrough — it pays off when you are pushing from 95% to production-grade, where each point is compliance-relevant (false links fail KYC; missed links block users).

The CV->name augmentation mapping is genuinely the freshest move in this paper: it treats name-space distortions as an explicit invariance manifold (order-invariance, structural-permutation, whitespace-noise) and augments accordingly — a principled alternative to random corruption that prior ER work did not do.

Schelter's architecture-isolation methodology is itself a methodological contribution for the whole field: 1,215 runs from one controlled factorial removes the confound (architecture vs model size) that has left many previous LLM-ER comparisons uninterpretable — and it lands on a counterintuitive result (generative != universally best).

---

## 4. What I'd explore next

- **Cross-script / cross-dataset replication of the curriculum gain.** SGER is single-language (Indian KYC). Does the ~4.8pp curriculum lift hold on *cross-script* data — Cyrillic/Arabic/CJK transliteration variants, which Schelter frames as distribution shift where generative matchers actually win? This bridges Threads A and B directly.
- **Curriculum vs blocking.** Prior corpus concluded *blocking, not matching*, is the remaining bottleneck. How does a curriculum fine-tune interact with tiered candidate generation (cheap blocking -> LLM evaluation on survivors)? The two-phase structure could be reimagined as an explicit structural pre-filter over blocking survivors.
- **Curriculum as opacity-reduction mechanism.** Phase 1 makes name structure *explicit/explainable* before the match decision. This looks like a concrete instance of a broader structural pattern (see Section 5) — worth formalizing against the coarse-target-local-opacity research line.

---

## 5. Cross-domain connections

**Primary (mechanism-level):** SGER's curriculum-decoupling + Schelter's architecture-isolation *jointly instantiate the 'deterministic scaffolding around probabilistic models' structural invariant* documented across the Palantir AIP / OSINT corpus — and, independently of prior coverage, they offer a fresh operationalizable instance of that same invariant in coarse-target-local-opacity terms:
- **Deterministic scaffolding:** Phase 1 (structure parsing -> explicit JSON) is the deterministic scaffold; downstream fuzzy matching is the probabilistic worker. This mirrors T-KAER's transparency-as-defensibility rule ("a match you can't explain is a match you can't defend") and the OSINT provenance requirement analysts already apply by hand.
- **Decoupling closes coarse-target opacity cheaply:** SGER decouples *structure* from *decision*, reducing per-unit ambiguity invisibility before matching. But the gain is marginal (4.8pp on single-language KYC), so this is a **DRAFT** claim — it needs cross-script replication and a production calibration curve, not just the reported held-out F1.
- **Larger != better:** Schelter's "larger models shortcut-learn" maps onto the context-degradation / instruction-drift pattern — bigger contexts/models introduce spurious shortcuts; structured scaffolding beats raw scale for narrow domain-specific tasks.

**Secondary (intra-domain technique):** CV-invariance augmentation mapped to name-space distortion is a portable trick that could lift other ML interests (robustness under adversarial perturbation) without cross-domain mechanics — lower-value as memory, useful in the report.

---

### Verification note / DRAFT boundary
All quantitative results above are from the two arXiv papers directly; no numerics were invented. Two claims are held **DRAFT** per anti-over-build: (1) curriculum-decoupling-as-coarse-target-opacity-reduction is a structural claim pending cross-script replication and production calibration; (2) SGER's +4.8pp gain was measured only on single-language Indian KYC, not yet on cross-script data.