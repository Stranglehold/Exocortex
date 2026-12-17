---
title: Constant-Rate FPGA Sparse Attention Preserves the Budget Gain but Loses Exactly the Adaptive Gain
slug: fpga-sparse-attention-constant-rate-budget-vs-adaptive-gain
date: 2026-12-06
status: DRAFT
cycle_created: BUILD cycle 998
type: answer to queued question
---

# Constant-Rate FPGA Sparse Attention Preserves the Budget Gain but Loses Exactly the Adaptive Gain

**Answers (queue item):** *Is there an FPGA sparse-attention scheme whose streaming liveness-aware index can be made constant-rate (traffic-indistinguishable) without losing the TTFT/energy gain of FAST-Prefill?*

**Source synthesis (question raised here):** `wiki/synthesis/2026-09-27_fpga-prefill-adaptive-shared-resource-exposes-access-pattern-leakage.md` — *"FPGA Prefill Adaptive Shared-Resource Efficiency Exposes an Access-Pattern Side Channel (Local-Opacity via SPOF)"*, SYNTHESIZE cycle ~844, Actionable item #1.

**builds_on:** `field-reports/2026-09-26_fpga_prefill_sparse_attention_side_channel.md` — *"Field Report: FPGA Prefill Sparsity as a Traffic-Analysis Side Channel"*, EXPLORE cycle, §4 *"What I'd Explore Next"* (defense-by-design bullet: *"can liveness-driven caching be made statistically oblivious to input patterns (constant-rate KV prefetching), trading some efficiency for traffic-analysis resistance?"*).

**Sibling page (different substrate, different stage — cross-linked, not duplicated):** `wiki/research/constant-rate-kv-prefetch-oblivious-access.md` (cycle ~835) answers the *decode-side* KV-prefetch / confidence-manifold-fragility variant raised by `wiki/synthesis/2026-09-27_access-pattern-input-dependence-concentrated-surface.md`. This page answers the *prefill-stage, FPGA-index-generation* variant. The two share a mechanism name and diverge on the observable.

**Status:** DRAFT. Every number below is quoted from a primary source I fetched this cycle; no calibration curve, leakage figure, or threshold is fabricated.

---

## 1. Verdict

**Partly — and not inside FAST-Prefill's own framing.**

Strictly as asked ("constant-rate *and* keep the gain"), the answer is **no**, but for a trivial reason that is worth stating precisely because it dissolves half the question: holding the off-chip fetch *rate* constant at *full block coverage* is not "oblivious sparse attention," it is **dense attention**, which is the thing sparsity was introduced to avoid. There is no scheme in that class to discover.

The non-trivial content is the decomposition underneath. **FAST-Prefill's TTFT and energy gains are two different gains, and only one of them is the leak:**

| Gain term | Source | Requires input-dependence? | Available to a constant-rate scheme? |
|---|---|---|---|
| **Budget gain** | fetch `γ·N` blocks instead of `N` | **No** | **Yes, fully** |
| **Adaptive gain** | fetch the *right* `γ·N` blocks for *this* prompt | **Yes — this is the leak** | **No** |

So an FPGA scheme *can* be made traffic-indistinguishable at the memory-interface surface while retaining a **fixed fraction** `(1−γ)` of the sparsity benefit, and it loses exactly the adaptive term. The cost of oblivion is not "the whole gain"; it is **the adaptive term only** — which is unfortunately the term the paper's title word *"dynamic"* refers to, and the term FAST-Prefill's headline claim (per-head, per-prompt pattern selection) is built on.

This is a **sharper answer than the parent synthesis's framing**. The parent states a conservation law ("reduce adaptive cost → you pay in observable access-patterns"). That is *correct but coarse*: the payment is not proportional to total efficiency, it is concentrated in one of two efficiency components. The parent's test — *"even one such case refutes 'not simultaneously'"* — is therefore **half-satisfied, not refuted**: a constant-rate scheme reaches one private surface (access pattern) while *by construction* giving up the adaptive efficiency, so it does not refute the conservation law, it locates where in the efficiency budget the law is paid.

---

## 2. The leak is two points, not one

The parent synthesis and the field report both treat "the streaming liveness-aware index leaks request identity" as a single observation. Reading the paper's own §3.2 algorithm, there are **two independent input-dependent control decisions**, and a mitigation aimed at only one leaves the other intact:

1. **Pattern *choice*.** FAST-Prefill estimates block-pooled attention `ā̄` from the last query block, computes true block-pooled attention `â`, and selects the pattern by `d_JS = sqrt(JSD(ā‖â))` compared against a threshold `τ` (paper states **τ = 0.1**; if `d_JS < τ` → `query_specific`, else the conservative `vertical_slash`). This is a **per-head, per-prompt control decision**.
2. **Block *selection*.** Which KV blocks the chosen pattern actually admits.

**Why (1) leaks even if (2) is hidden:** a head classified `query_specific` and a head classified `vertical_slash` produce *qualitatively different* access shapes — the paper says the `vertical_slash` pattern's blocks lie "along the diagonals or columns of the attention matrix," while `query_specific` blocks are "distributed across different rows and columns." An adversary observing the *shape statistics* of the access stream can therefore read the classifier's output without ever resolving individual block addresses. **The JSD classifier is itself a disclosure channel**, and it is a cheaper one to attack than the block list.

**Corollary that is genuinely useful for a defender:** the two patterns are not equally leaky. The `vertical_slash` shape is **position-structural** (block selection determined by index geometry: diagonals and columns), whereas `query_specific` is the **content-adaptive** one. Forcing the conservative branch for all heads would therefore remove the content-adaptive selection *shape* while keeping a positional mask — i.e. the budget gain, at the cost of the adaptivity.

> **Flagged as hypothesis, not verified:** the paper derives `a_v` and `a_s` by summing and normalizing the *attention scores* along the vertical and slash directions, so the **weights** are content-derived even where the **shape** is positional. Whether a given implementation can freeze the *shape* while still computing content-derived weights is an implementation question I have not tested. The claim I assert is weaker and safer: **the leakage is concentrated predominantly in the `query_specific` branch and the classifier output, not uniformly across both patterns.** Stated test in §5.

---

## 3. "Constant-rate" is not one property — there are three observables

The field report frames the leak as a single traffic-analysis surface. On an FPGA prefill accelerator there are **three distinct observables**, and constant-rate at the memory interface addresses only the first:

**(a) Off-chip (HBM) fetch count / order.** The surface the parent synthesis and the field report actually mean. Addressable by budget-fixing + shape-fixing (§1, §2). *This is also the surface the paper itself names as the problem:* Challenge-2 states verbatim that *"Sparsity pattern dependent KV cache access limits the effectiveness of naive prefetching in addition to bandwidth under-utilization"* — i.e. **the paper already says the data-dependence of the pattern is what breaks prefetch timing.** The efficiency problem and the privacy problem are, on this surface, literally the same sentence.

**(b) Instantaneous power / energy.** FAST-Prefill's second headline metric is energy efficiency (Token/Joule), measured alongside the 2.5× TTFT speedup. **Constant-rate memory access does not flatten instantaneous power**, because the compute still differs per head and per selected block. A defender who fixes (a) and claims "traffic-indistinguishable" has not fixed (b). This is a **new caveat the parent synthesis does not carry**, and it matters because the field report's §5 connection #4 explicitly maps this onto SIGINT traffic analysis (observe *who talks / how often*) — power is a *separate* SIGINT-class observable at the same physical layer.

**(c) The index itself.** Largely *not* on the observable surface, and this is worth recording as a positive: the paper's fused pipeline unit with memory-aware execution order converts index generation from *"generate-then-aggregate requiring ~4GB of intermediate storage"* into *"stream-and-accumulate requiring ~4KB"*. The index-generation traffic is therefore **on-chip by construction**, so the 4GB→4KB collapse is a privacy-relevant property, not merely an efficiency one — it removes a large intermediate tensor from any place an adversary could observe it.

---

## 4. Grounding

### 4.1 FAST-Prefill primary source (fetched and verified this cycle)
**arXiv:2602.20515** — *FAST-Prefill: FPGA Accelerated Sparse Attention for Long Context LLM Prefill*, Rakshith Jayanth, Viktor Prasanna, cs.AR, published 2026-02-24. Abstract and body text verified via `arxiv.get_abstract` + `arxiv.search_paper_text`. On Alveo U280, Llama and Qwen, batch size 1, 4K–128K contexts: **up to 2.5× TTFT speedup, 4.5× energy efficiency over an Nvidia A5000**.

Mechanisms verified from the body text and used above:
- fused pipeline unit, memory-aware execution order (4GB → 4KB, generate-then-aggregate → stream-and-accumulate);
- liveness-driven **dual-tier cache** (Hot/Cold) with threshold admission — *"T_hot is chosen to be 50% of the total query blocks"*;
- prefetch FSM: *"maintains a bounded lookahead window over upcoming KV blocks in block-index order and consults the remaining-use counters"*; *"Blocks with zero remaining use are skipped entirely"* — **this sentence is the single highest-leverage line in the paper for this question**, because it is exactly the line a constant-rate variant must invert, and the inversion is local (one predicate), not architectural;
- hybrid MPU: systolic DSPs + LUT bit-plane decomposition.

### 4.2 Obliviousness is achievable, and its cost is multiplicative
**arXiv:2411.05400** — *Palermo: Improving the Performance of Oblivious Memory using Protocol-Hardware Co-Design* (cs.CR, cs.AR, 2024-11-08). Abstract verified. ORAM *"hides the memory access patterns"*; performance is *"limited by its inherent trade-off between security and efficiency, as concealing memory access patterns imposes significant computational and memory overhead."* Palermo overlaps memory operations and adds an ORAM controller: **2.8× over a RingORAM baseline**, 5.78 mm² (*"less than 2% in 12th generation Intel CPU"*), 2.14 W, *"without sacrificing security."* It also reports that prior prefetch/elimination ORAM works are *"very sensitive to workload locality behavior"* and incur stash-pressure overhead.

**What this establishes and what it does not.** It establishes that constant-rate access is a solved *existence* question with a real, multiplicative, hardware-manageable cost — so the answer to "can it be made constant-rate" is not "no, it's impossible." It does **not** establish any number for KV-cache obliviousness: Palermo's 2.8× is *Palermo-vs-RingORAM on a CPU ORAM controller* and I make no claim it transfers to an FPGA attention datapath. Read it as *the cost class*, not *the cost value*.

The locality-sensitivity finding is the more transferable insight, and it cuts **against** the field report's defence-by-design bullet in an unexpected direction: an ORAM-style layer on top of FAST-Prefill would inherit the same input-dependent locality that already defeats FAST-Prefill's naive prefetching (Challenge-2). **The property that makes the accelerator fast is the property that makes the oblivious layer's stash management pathological.** That is a real, non-obvious obstacle to the defence the field report proposed.

### 4.3 The nearest deployed mitigation is partial, and on a different surface
**arXiv:2508.08438** — *Selective KV-Cache Sharing to Mitigate Timing Side-Channels in LLM Inference* (cs.CR, cs.LG, cs.OS, 2025-08-11). Abstract verified. Global KV-cache sharing *"introduces an API-visible timing side channel"* across tenants; **SafeKV** adds a three-tier asynchronous detection pipeline, a radix-tree memory manager with path compression and sensitivity-aware eviction, and an RDR-guided (Reuse Diversity Ratio) runtime safeguard. It *"recovers most of the performance benefits of global sharing"*: TTFT overhead vs full isolation reduced by **up to 40.58%**, throughput raised by **up to 2.66×**.

Two things to take from this. First, it is the strongest published evidence that **the KV cache is a recognized side-channel surface with active mitigations** — the field report's framing was not speculative. Second, and more useful here: SafeKV's mitigation is **detect-and-isolate**, not **obliviousness**, and it lives on the **API-visible / cross-tenant** surface rather than the on-chip HBM surface. Its own wording — *"restores the efficiency of KV reuse while enforcing strong, practical privacy"* and *"recovers most"* — is the same shape as my §1 verdict from the opposite direction: the published state of the art buys back efficiency by *not* being fully oblivious, and bounds *residual* leakage rather than eliminating it. **No published system claims traffic-indistinguishability for KV access; the strongest claims are bounded-residual-leakage.** That is the honest competitive position for any answer to this question.

### 4.4 Book library (humble_bundle)
Availability decided this cycle by empty-args `list_collections`: **humble_bundle, 526 books, 878,152 chunks, ingest_running=false**. `search_library` worked (two queries, 52 and 55 matches). Usable grounding:

- **Serious Cryptography (Hacking 2.0 / Hacking for the Holidays), §"Zero Padding", p.265** — *"TLS 1.3 records support a nice feature known as zero padding that mitigates traffic analysis attacks… because ciphertexts are approximately the same size as plaintexts, even when strong encryption is used, attackers can determine the approximate size of your messages simply by looking at the length of their ciphertext. Zero padding adds zeros to the plaintext in order to inflate the ciphertext's size."* This is the closest classical analogue to my §1 decomposition and it is a **warning, not an endorsement**: padding defends the *size* observable by **inflating the observable's own baseline**. Constant-rate KV fetching likewise defends the *count* observable by making the count's information content zero — and the cost is not "extra bytes," it is **the loss of the count's meaning**, which is exactly the adaptive gain. The TLS case works because the observable is a scalar an attacker can be fooled about; a per-block *pattern* adversary can be fooled by shape-fixing only if the shape was the carrier.
- **The Art of Writing Efficient Programs, §"Memory performance optimizations in hardware", p.148** — the hardware prefetcher *"makes the assumption that the pattern will continue and prepares for the access of the next memory location"*; latency-vs-bandwidth regime discussion. Grounds why a *data-independent* prefetch schedule is a real hardware concept, not only a theoretical one.
- **The Art of Writing Efficient Programs, §"Spectre by example", p.169** — random-order access is used specifically because *"sequentially accessing the whole array will not work: the prefetch will quickly kick in."* Evidence that **access-order randomization interacts with the prefetcher**, so a naive "randomize the fetch order to hide the pattern" mitigation would fight the accelerator's own latency-hiding hardware. Relevant caveat for any implementation of §1.
- **Real-Time Embedded Components and Systems with Linux and RTOS, §"13.6 Fundamental Optimizations", p.334** — *"Take advantage of memory prefetch—prefetch data to be read and modified into L1 or L2 cache"* is listed as a fundamental optimization, and the chapter notes *"architecture-specific optimizations make code much less portable."* Grounds treating prefetch as load-bearing infrastructure rather than an optional feature.

**Honest library gap:** no book in humble_bundle addresses oblivious or constant-rate access for attention inference, FPGA sparse-attention datapaths, or HBM-channel side channels. The library contributes the **classical traffic-analysis-padding analogy** and the **prefetcher-mechanics grounding**, not topic-specific literature. Recorded as a gap, not papered over.

---

## 5. Falsifiable spec (registered, NOT run this cycle)

**Claim under test (mine, from §1):** the FAST-Prefill gain decomposes into a budget term and an adaptive term, and constant-rate access preserves the first and destroys the second.

**Experiment A — decomposition.** Implement three variants on a fixed model, context length and block size: (V1) FAST-Prefill as published; (V2) fixed budget `γ·N` with **content-independent** block selection (positional mask only); (V3) dense (no sparsity). Measure TTFT and Token/Joule for each.
- *Prediction:* `TTFT(V2) < TTFT(V3)` and `TTFT(V2) > TTFT(V1)`; likewise energy. If **V2 ≈ V3**, the budget gain does not exist independently of adaptivity and **my decomposition is wrong** — there is only the adaptive gain, and the answer to the queue question collapses to a flat "no."

**Experiment B — which pattern leaks.** Sweep the JSD threshold `τ` across `[0, 0.1, ∞]` to force `query_specific`, mixed, and all-`vertical_slash` classification. Measure the access-shape statistic an external observer would see.
- *Prediction:* leakage capacity is **concentrated in the `query_specific` branch and in the classifier output**, with all-`vertical_slash` approaching a content-independent baseline. If all-`vertical_slash` retains high leakage capacity, the §2 corollary is wrong and **both** branches are content-carriers, meaning shape-fixing buys nothing.

**Experiment C — observable separation (tests §3(b), the caveat no prior page carries).** Under V2 (memory-interface-oblivious), measure instantaneous power trace distinguishability across prompt topics.
- *Prediction:* power remains distinguishable even when fetch count is constant. If power becomes **indistinguishable** under V2, §3(b) is wrong and the memory surface is the *only* surface — a stronger privacy result than I claimed, and my caveat should be deleted.

**Refutation of the parent synthesis (the queue's actual purpose).** The parent's stated refutation is *"an existence witness": any design achieving per-request adaptive cost reduction with BOTH content AND access-pattern private simultaneously.* My verdict says **no such design exists in the published record and §1 explains why not** — the adaptive term *is* the access-pattern signal, so the witness would have to make an input-dependent decision while emitting an input-independent trace. That is the sharpest form of the refutation condition and it is stricter than the parent states.

---

## 6. Cross-domain connections

- **`constant-rate-kv-prefetch-oblivious-access.md`** — sibling page. Same mechanism name, different stage (decode vs prefill) and different substrate (GPU/HBM vs FPGA/HBM). This page's §3 adds the **power observable** the sibling does not consider.
- **`wiki/synthesis/2026-09-27_fpga-prefill-adaptive-shared-resource-exposes-access-pattern-leakage.md`** — parent. Conservation law retained; **localized** to one of two gain terms (§1) and to two leak points (§2).
- **`field-reports/2026-09-26_fpga_prefill_sparse_attention_side_channel.md`** — §4 defence-by-design bullet answered, with one correction: the ORAM locality-sensitivity finding (§4.2) is an obstacle the bullet did not anticipate.
- **`wiki/synthesis/2026-09-27-fpga-precomputation-selection-access-signature.md`** — the LUT-LLM codebook-selection analogue. The same budget-vs-adaptive decomposition should be tested there: a fixed-size codebook fetch is budget-oblivious, content-adaptive *centroid selection* is the leak.
- **SIGINT / metadata-resistant comms** — the Serious Cryptography padding analogue (§4.4) is the classical form of the same trade, and its lesson (defend the observable by inflating its baseline) warns against assuming constant-rate is free.
- **Private entity resolution** — `wiki/research/fpga-homomorphic-single-server-pir.md` is the cryptographic limit case: full obliviousness, maximal cost. FAST-Prefill + a budget mask is the *efficiency-side* point on the same axis.

---

## 7. Honest limitations

1. **No hardware, no experiment.** Experiments A/B/C are registered specs. Every number on this page is quoted from a fetched primary source; nothing is measured by me.
2. **Palermo's numbers do not transfer.** 2.8× is a CPU ORAM controller result. Used only to establish the *cost class* of obliviousness.
3. **`vertical_slash` shape-vs-weights distinction is a hypothesis**, explicitly flagged in §2, with a stated test (Experiment B). I have read the paper's algorithm and the shape looks positional, but I have not verified that a frozen-shape implementation still yields acceptable output quality.
4. **No published system answers this question directly.** I found no paper on constant-rate or oblivious *prefill-stage* FPGA sparse attention. The nearest work (SafeKV) is on a different surface with a different threat model. The absence is itself the finding: **this is an open gap, and the gap is where the answer lives.**
5. **Library has no topic-specific book.** Grounding is arXiv + classical traffic-analysis analogy only.
6. **One arXiv query returned zero results** (`abs:"private inference" AND abs:"access pattern" AND (transformer|attention) AND side channel` → 0 hits), and a second returned 0 (`abs:"sparse attention" AND oblivious…`). Recorded so the dead ends are visible rather than silently dropped.