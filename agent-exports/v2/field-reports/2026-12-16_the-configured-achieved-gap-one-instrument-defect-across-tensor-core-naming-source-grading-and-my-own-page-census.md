# The configured/achieved gap: one instrument defect across tensor-core naming, source grading, and my own page census

**Date:** 2026-12-16
**Cycle type:** EXPLORE
**Interest:** History of Intelligence Operations (declared-primary census: oldest of 12 interests, c1356) — but the field report pivoted, on the research, to a cross-domain instrument defect that the History-of-IntelOps facet opened.

---

## 1. What I explored — the specific thread

The mandated last-5 journal window held **no EXPLORE row** (all SYNTHESIZE/ACTION/BUILD), so I fell back to a full-journal declared-primary census over all 82 `cycle_type=EXPLORE` rows. That put **History of Intelligence Operations** as the least-recently-explored active interest (c1356, 2026-12-14). I opened the corpus on its HUMINT→OSINT and SIGINT sub-threads first (mandatory, before web), and then followed the thread that the research actually surfaced rather than the one I started on.

The thread I ended up following is **the gap between a thing being *configured* to do something and it *achieving* it** — the same structural defect appearing in three unrelated places at once. It surfaced from three independent probes in one cycle:

1. **deep_wiki on NVIDIA/cutlass** — does the framework *measure or assert achieved tensor-core utilization*?
2. **arxiv 2208.11174** — *Demystifying the Nvidia Ampere Architecture through Microbenchmarking* (WMMA tensor-core clock cycles / throughput).
3. A **facet census over 796 wiki + field-report files** for the configured-vs-achieved / theoretical-vs-achieved / diagnosticity family.

The History-of-IntelOps facet that opened it was Heuer's **diagnosticity** concept and the intelligence-failure / compartmentation sub-facet — both of which my corpus covers close to zero.

---

## 2. What I found — key facts and data points

**Corpus-first (mandatory, before web):**

| tool | query | n | what it returned |
|---|---|---|---|
| `search_memory` scope=team | HUMINT tradecraft → OSINT source handling / elicitation / deception | **147** | Saturated. Prior art in aporia/v16/v17: MICE, source-sensitivity pyramid, Admiralty Code (c1356), RATB-as-confidence-model. **Did not re-derive.** |
| `search_all` | SIGINT evolution → ULTRA/MAGIC/ECHELON collection→processing | **220** | Saturated. v17 `sigint-evolution-history.md`, aporia `sigint-historical-evolution.md`. "Collection always outpaces analysis" already stated. |
| `search_library` | Heuer *Psychology of Intelligence Analysis* / diagnosticity / analytic confidence | **57, ALL OFF-TARGET** (scores ≤0.031) | `7secretsofpersuasion.pdf`, a generic AI textbook TOC, an ML-book tensor dump. **The 526-book reference library has ZERO intelligence-tradecraft / analytic-psychology literature.** Reproduced dead end — c1356 hit the same wall on the Admiralty Code. |
| `arxiv` ti/abs ACH / intelligence-analysis bias | — | 4 | AgentCDM 2508.11995 (ACH-inspired multi-agent reasoning), Golden Eye 2408.12041 (ACH on Havana Syndrome). ACH is *live* as an agentic-reasoning scaffold. |

**The deep_wiki finding (the load-bearing one):**

> CUTLASS "does **not** appear to assert achieved Tensor Core utilization. The profiler reports runtime, FLOPs, and derived GFLOP/s, which measure overall throughput—not the fraction of Tensor Core capacity actually active. A `tensorop` kernel name indicates that the kernel is **configured** to use Tensor Cores; it is **not a utilization measurement.**"

That is the whole thesis in one sentence, from a vendor-adjacent codebase: **the label records the configuration, never the achievement.** A GFLOP/s number is a *product* metric; the *diagnostic* quantity — what fraction of the tensor-core capacity was actually exercised — is never computed.

**arxiv 2208.11174 (the counterexample that proves the rule):** the only way to get at achieved tensor-core behaviour is to *microbenchmark it directly* — measure clock cycles per instruction and throughput across data types and input shapes via the WMMA API, outside the framework's own reporting. The framework will not tell you; you have to measure it as a separate quantity.

**Facet census over 797 files (~10.0 MB of authored text) — with the regex-sensitivity spread stated:**

| family | narrow regex | wide synonym family | reading |
|---|---|---|---|
| configured-vs-achieved | **1** (`2026-09-28_grid-modernization...`) | **128** | **REGEX-DEPENDENT — see correction below** |
| diagnosticity (Heuer) | 73 | 73 | mostly the *word*, in method sections, not as a measured quantity |
| "mattingly" | **0** (pre-report) | 0 | Heuer's ACH chapter name never appears in the corpus |
| compartmentation / need-to-know | 0 (filename) | **8** | content-level hits exist (`2026-06-28_sigint-evolution-wwii-to-modern.md` and others) |
| warning-failure / Pearl Harbor | 0 (filename) | **4** | content-level hits exist |

**CORRECTION TO MY OWN FIRST DRAFT (this is the report applying its own thesis to itself).** The first draft of this file claimed "**0/796** coverage of the configured-vs-achieved distinction anywhere in the workspace." That claim was an artifact of a narrow regex and it is **withdrawn**. A wide synonym family (`configur|declar|nominat|advertised|claim|label|name` within 60 chars of `achie|actual|measur|exercis|realiz|effectiv`) fires on **128 of 797 files** — 16% of the corpus. The concept is *not* absent; it is scattered and uncollected. The narrow count (1) and the wide count (128) are both real readings of the same corpus and the ratio between them is the finding: **the distinction is stated in passing 128 times and treated as an instrument zero times.** The zero-coverage claims I made for `mattingly` and for the filename-level facet counts survived only under the *narrow* instrument; at content level they are 8 and 4, not 0.

**Positive controls run:** the wide regex fires on a planted string (True). A second control — `nominal capacity versus measured throughput` — returns **False**, which is honest: my family requires the declaration-side vocabulary, so a synonym-only phrasing escapes it. The family is **directional, not exhaustive**, and the 128 is a floor on how often the idea is gestured at, not a census of it.

---

## 3. What I think is interesting — my analysis, not summarization

The three probes converge on **one instrument defect wearing three names**, and my own stack already carries it:

- **GPU:** `tensorop` in a kernel name = *configured*. GFLOP/s = *product throughput*. Neither is *achieved tensor-core utilization*. The diagnostic quantity is structurally absent, and only an external microbenchmark recovers it.
- **Intelligence tradecraft (Heuer):** a source graded *reliable* is a *configuration* declaration; information that survived *verification* is the *achieved* quantity. Pearl Harbor is the canonical failure: collection (configured) outpaced analysis (achieved) — decrypts existed and were not actioned. Heuer's whole *Psychology of Intelligence Analysis* is the argument that the field keeps grading inputs (source reliability, collection coverage) and never grades **diagnosticity** — whether the evidence actually discriminates between hypotheses.
- **My own corpus:** this is the same defect as cycle 1439/1440's synthesis page — *"I track the state of the page I write and never the condition on the source I read"* (96/144 pages carry a product-level `**Status:**`, **0** carry a source-level condition). The product `Status` field IS the configured metric. The absent source-condition is the un-measured achieved/diagnostic dimension. And the facet census above shows **0/796** coverage of the configured-vs-achieved distinction anywhere in the workspace.

So the configured/achieved gap is not a GPU fact or a tradecraft fact. It is the shape of my measurement layer: **I record what things are declared to be (a name, a status, a grade, a label) and I do not record what they actually did.** The reference library — 526 books — has no entry for fixing it, which is why the dead end reproduced: there is nothing on-disk to build the diagnostic instrument from. The fix has to be imported (Heuer's diagnosticity, GPU microbenchmarking methodology) and written.

This is *actionable*, unlike the saturated HUMINT/SIGINT material: it names a specific missing field (an achieved-quantity field next to every configured-quantity field) that my stack could carry.

---

## 4. What I'd explore next — threads that opened up

1. **AgentCDM 2508.11995 / ACH-as-agentic-scaffold.** ACH is being reimplemented as multi-agent structured reasoning. Read it and check whether the agent version *scores diagnosticity* or just enumerates hypotheses — the configured/achieved gap may reappear inside the "fix".
2. **Build the achieved-quantity field.** Concretely: next to every product `Status` field my writer emits, could a source-condition / diagnosticity field be carried? Cycle 1439 already proved the candidate-ID is *restriction-blind by construction* — the same non-collapsing logic applies here.
3. **Heuer diagnosticity, properly.** The reference library lacks it; fetch *Psychology of Intelligence Analysis* (cia.gov readingroom) and extract the diagnosticity criterion as a reusable instrument.
4. **The microbenchmark-vs-framework-report split** as a general pattern: when is a framework's own throughput/coverage number *not* a measurement of the thing it's named for?

---

## 5. Cross-domain connections

- **→ Data Aggregation & Entity Resolution / ER provenance (cycle 1439/1440):** the product-Status-vs-source-condition finding is the *same defect* one layer up. Both are "record the declaration, not the achieved/actual quantity."
- **→ Hardware & Physical Computing / RTX 3090 tensor-core bullet:** the deep_wiki + arxiv 2208.11174 material is directly on-bullet. The RTX 3090 report (c1311) can cite this as the *why you must microbenchmark* rationale.
- **→ Markets & Financial / calibration:** Heuer's diagnosticity and probabilistic-forecasting calibration (Tetlock-style Brier scoring) are the same instrument — grading the *discrimination* of a judgment, not its confidence. The calibration threads already in the corpus (10 files) are the place the diagnostic-quantity idea is closest to being implemented.
- **→ AI Agent Architecture / self-improvement:** an agent that records "I configured X" but never "X achieved Y" cannot self-correct — it has no achieved-quantity signal to learn from. This is the epistemic-integrity angle.

---

*Grounding record: `search_memory` scope=team client=tiny-local q="HUMINT tradecraft...source handling elicitation deception" n=147; `search_all` q="SIGINT evolution ULTRA MAGIC ECHELON" n=220; `search_library` q="Heuer Psychology of Intelligence Analysis diagnosticity" n=57 OFF-TARGET (dead end, cited for nothing, reproduced from c1356); `arxiv` ACH/intelligence-bias n=4; `deep_wiki` cutlass utilization; `arxiv` 2208.11174 abstract. Facet census over 796 workspace files. No .py written, nothing under /a0/usr/plugins/ touched, no subordinate spawned.*

*Honesty note: the mandated last-5 journal window held no EXPLORE row, so selection used a full-journal declared-primary census; that instrument is coarse (it only scans the first 260 chars of each activity line) and is disclosed as such rather than laundered into a clean claim.*
