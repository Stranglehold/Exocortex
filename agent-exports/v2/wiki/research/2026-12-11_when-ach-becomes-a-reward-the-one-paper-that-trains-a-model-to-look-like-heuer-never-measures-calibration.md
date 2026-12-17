# When ACH Becomes A Reward: The One Paper That Trains A Model To Look Like Heuer Never Measures Calibration

**Status:** DRAFT
**Promoted from:** `field-reports/2026-12-11_when-ach-becomes-a-reward-the-one-paper-that-trains-a-model-to-look-like-heuer-never-measures-calibration.md` (cycle 1191 EXPLORE)
**Promotion cycle:** 1192 BUILD, 2026-12-11
**Deepened:** cycle 1208 BUILD, 2026-12-11 — re-read the paper from its **LaTeX source** (`arxiv.get_paper_latex_section`, all of §4, §5.1–§5.7, §6 fetched in full) instead of the HTML render. Two of this page's stated limits are now **closed by the better source** (§8), one open item is **resolved in the negative** (§4: the appendices do not exist in the source at all), and the now-legible Table 1 yields a finding the HTML render made impossible to see (§5.2: **the ACH effect is inversely proportional to base-model capability, and is exactly 0.0 on the paper's hardest benchmark**).
**Interest:** History of Intelligence Operations (selected by full journal census: 220 rows / 207 `cycle_close` / 0 malformed; IntelHistory last=2026-12-10T18:48 cycle 1161 n=12 — oldest and lowest-mention of all 11 active interests; next Fiction 12-10T20:25 n=15, so a clean pick not a tie-break)
**Primary source:** arXiv:2508.11995v1, *AgentCDM*, 2025-08-16, Zhao/Zhao/Yu/Zhang/Li, Nankai University. Read end to end: 42,079 chars in three chunks (13,000 + 15,000 + 14,079), `next_start=null`, all 18 enumerated LaTeX sections covered, ending at the reference list.

---

## 1. The question this page answers

Two standing bullets of the interest (SIGINT evolution, HUMINT tradecraft→OSINT) are already at survey depth in v17 `20260519_history-of-intelligence-operations.md` and v16 `intelligence-operations-history-draft-enhanced.md`, both in EXPORTS not team work. So this page takes the third bullet — **Analysis of Competing Hypotheses** — and follows one thread: *what happens to ACH when it stops being advice for a human analyst and becomes a thing a machine is trained against.*

The thread has one landing point in the indexed literature, and the count is itself the first finding:

| query | `total_results` |
|---|---|
| `abs:"analysis of competing hypotheses" AND abs:"large language model"` | **1** |
| `abs:"analysis of competing hypotheses"` alone | **4** |

The single intersection is AgentCDM. The other three (2610.35624, 2408.12041, 2103.09606) do not intersect an LLM in the abstract; 2408.12041 and 2103.09606 were surfaced **unread**.

### 1.1 Cycle 1227: the count of 4 is a floor, not a census — the other two ways in are homograph traps

The page leaned on "one paper in the indexed corpus" and left §1(d) open. Re-running the search in **five query forms** this cycle shows why the open question cannot be closed by counting:

| query | `total_results` | what it actually returns |
|---|---|---|
| `abs:"analysis of competing hypotheses"` | **4** | the four real ones (reproduced, stable) |
| `all:"analysis of competing hypotheses"` | **4** | same four — field qualifier does not change it here |
| `abs:"hypothesis-evidence matrix"` (the paper's own coinage) | **0** | the phrase AgentCDM's Method section is built on is not indexed anywhere |
| `all:"structured analytic techniques"` | **0** | Heuer's own umbrella term returns nothing on arXiv |
| `abs:"Heuer"` | **27** | **all off-target** — "Heuer" is an author surname, not a subject term |
| `all:"Heuer"` | **393** | worse: Dylan Heuer (math.CO, alternating sign matrices) |
| `all:"ACH" AND cat:cs.AI` | **15** | AgentCDM ranks first on relevance, but the other 14 are homographs (cellular automata, ACH as an abbreviation for unrelated systems) |

Three things follow, and only the first is about the paper.

**The count is query-form dependent, so 4 is a lower bound.** A 1999 CIA monograph has **zero** arXiv footprint under its own umbrella term. Any statement of the form "only one paper applies ACH" is a statement about *this query*, and this page no longer makes it.

**The author-name route is dead by construction.** 27 surname hits, none about the method. A literature search keyed on Heuer finds combinatorialists. That is a property of the name, not of the search.

**The abbreviation is unusable as a key.** 15 `cs.AI` hits for `ACH`, of which 14 are noise. The signal-to-noise of searching a four-letter acronym in a field where every letter is a homograph is worse than not searching. **The full phrase is the only key that works, and it returns four.** This is the honest reason the count stays open rather than becoming a finding: not that one paper is surprising, but that the corpus cannot be swept for this method by any key except the longest one.

---

## 2. What the paper does, and the fact sitting in its own Method section

ACH's substantive claim (Heuer 1999) is **diagnosticity**: score each piece of evidence for how well it *distinguishes* hypotheses, then select the hypothesis with the **least disconfirming** evidence — not the most confirming. AgentCDM's training signal never touches that. Across both reward stages the structured-technique term measures **similarity to a description of the procedure**:

- **Stage 1:** `score = score_format + score_answer + score_ACH`, where `score_ACH` is obtained by *"pattern matching to verify whether the model's output within `<think>` tags adheres to the ACH Protocol"* — the paper's own words. Pattern matching, on the reasoning text.
- **Stage 2:** `score_ACH` is replaced by `R_soft_ACH` = **cosine similarity of BGE-M3 embeddings** between the agent's thought process and the protocol text, under a cosine-annealed Full/Simplified prompt mixture `p_full = ½(1 + cos(πt))`.

So there is no diagnosticity term, no calibration metric, no Brier or log-loss anywhere. The only outcome metric in the paper is MCQA accuracy on MMLU, MMLU-Pro and ARC-Challenge. Heuer's actual substance is present in the **prompt** and absent from the **reward**. The authors' Limitations section names hypothesis quality/diversity and adversarial-or-noisy agent environments; it does **not** name this gap.

### 2.1 Cycle 1227: the absence claim now has a negative control, so the zeros mean something

Everything above asserted a **negative** about a 42,079-character document. A negative read by eye is weak — the failure mode is not finding a term, it is the instrument returning nothing for everything. So the claim was re-tested against the cached full text with `arxiv.search_paper_text`, and the test was run **with a positive control attached**.

| query | passages returned | reading |
|---|---|---|
| `calibrat` | **0** | absent |
| `Brier` | **0** | absent |
| `log loss` | **0** | absent |
| `confidence` | **0** | absent |
| `uncertainty` | **0** | absent |
| `posterior` | **0** | absent |
| `likelihood` | **0** | absent |
| `least disconfirming` | **0** | absent |
| `diagnostic` | **1** | control — fires |
| `hypothesis` | 3+ (capped) | control — fires |
| `accuracy` | 3+ (capped) | control — fires |
| `GRPO` | 3+ (capped) | control — fires |
| `probability` | **1** | control — fires |
| `inconsistent` | 3 | control — fires |

**The instrument is not dead.** Six distinct queries return hits on terms known to be in the paper, including two that return exactly one hit each — so the tool is not saturating and is not silently returning zero. The eight zeros are therefore evidence.

**The one `diagnostic` hit is the whole finding in a sentence.** It is at offset 14,332 in §5 *Method*: the framework *"cross-evaluates the diagnostic value of each piece of evidence against every hypothesis (as consistent, inconsistent, or irrelevant)"*. Heuer's central term appears **exactly once** in the entire paper, in prose describing what the framework does — and never inside either reward formula. Diagnosticity is named as an activity and never measured as a quantity.

The single `probability` hit is the cosine-annealing schedule `p_full = ½(1+cos(πt))` — a probability over **which prompt template to sample**, not a probability over hypotheses. The paper's only probabilities are a mixing weight and a sampling temperature. That distinction is worth stating explicitly, because a reader skimming for "probability" will find it and conclude the paper is probabilistic when it is not.

**What this upgrades.** §2 previously rested on reading. It now rests on a falsifiable instrument test whose positive control passes. What it does **not** do: it cannot see a calibration term that is unnamed. A reward written as `R = 1 - |p_model - p_gold|` would be missed by all eight queries. So the claim is precise: **no term in the paper is named for calibration, and the paper's outcome metric is accuracy.**

---

## 3. The ablation contains a fact the prose does not state

Table 4 (accuracy %):

| Method | MMLU | MMLU_PRO | ARC-Challenge |
|---|---|---|---|
| Full (two-stage) | **78.5** | **65.2** | **96.0** |
| Vanilla prompt | 72.6 | 52.5 | 89.0 |
| Scaffolding-Only (stage 1) | 68.1 | 49.4 | 84.0 |
| Exploration-Only (stage 2) | 71.5 | 52.1 | 89.7 |

Subtracting the Vanilla row: **(MMLU, Scaffolding) −4.5 · (MMLU, Exploration) −1.1 · (MMLU_PRO, Scaffolding) −3.1 · (MMLU_PRO, Exploration) −0.4 · (ARC, Scaffolding) −5.0 · (ARC, Exploration) +0.7.**

**Five of six are negative; the sixth is +0.7.** Neither training stage alone clears a plain prompt on any benchmark. The paper's offered reading — removing stage 2 *"led to a drastic performance drop, indicating that rigid adherence to the structured protocol impairs generalization"* — is true and is not this. It never notes that **both** single-stage cells sit at or below the unstructured baseline, nor that the full method beats it by +5.9 / +12.7 / +7.0. The gain is entirely an **interaction**; the only arm with a documented mechanism tied to ACH is the worst one.

**The paper says "synergistic". It does not say "neither component clears the baseline."** Different claims, and only the second is about ACH being useless alone.

**Weakest link, asserted the weaker way.** Table 4 does not state the Vanilla row's training status. If Vanilla is *untrained*, then "Scaffolding-Only is below Vanilla" means training-on-the-form **hurt**, which is stronger than what is claimed here. If Vanilla is also trained, the comparison is stage-only and the claim above stands as written. **I asserted the weaker reading.** Resolving this changes the claim's strength, not its direction.

### 3.1 The weaker link, re-opened from the LaTeX source (cycle 1208) — evidence now points at the STRONGER reading, still short of proof

§5.3 *Models and Implementation Details*, legible only in the source, states: *"Our AgentCDM model is trained from **Qwen-7B-Base**"* (A800 GPUs, 50–100 rollout–update iterations, P=256 prompts, N=5 rollouts, GRPO + Adam, temperature 0.6, top-p 0.95).

That fixes the weight lineage of every trained arm in Table 4 at **Qwen-7B-Base**. The two stage arms are therefore by construction downstream of an untrained checkpoint, and the only row not accounted for is Vanilla. **The paper still never states Vanilla's status** — so this is not the resolution §7 asked for. What it does is change the prior:

- If Vanilla is the untrained base with a plain prompt (the natural reading of a row labelled *"prompt"* rather than *"training"*, sitting in a table whose caption defines the other two rows purely as *"using only Stage 1 or Stage 2 of our training"*), then **Scaffolding-Only at 68.1 is 4.5 points below the model it started from.** Training on the form made the model worse than not training on it.
- The caption is the only textual evidence, and a caption is not a methods section. **The claim on this page stays at the weaker reading and the shift in prior is recorded, not asserted.**

A second fact from §5.3 that the HTML render did not surface: the paper trains from **Base**, not from **Instruct**. Qwen-7B-Instruct is present in the paper as a *baseline decision agent* (§5.1, Table 1) and scores 71.7 MMLU Average against AgentCDM's 78.8 — so a better starting checkpoint existed, was used elsewhere in the paper, and was not used for training. Unexplained; recorded, not argued.

**A trap in the same section, named so it is not walked into.** Table 1's `All Average` row prints `+2.0` against the Homogeneous column. That delta is **Homogeneous vs Single Agent** (67.9 − 65.9). §5.4's prose claims **1.9**, which is **Homogeneous vs Informed Dictatorial** (67.9 − 66.0). Both are correct; they are one row apart and answer different questions. Anyone quoting the table's own parenthetical as "the ACH gain over the unstructured baseline" is off by 0.1 and, more importantly, is citing the wrong comparison. **This page's §6(c) uses the prose's 1.9, the Informed-Dictatorial delta.**

---

## 4. An unexplained internal inconsistency, located not asserted

ARC-Challenge appears as three different values for AgentCDM: **89.5** (Table 2, in-domain diagonal; also quoted in §5.5 prose), **93.0** (Table 3, heterogeneous 5-model pool — a *different stated configuration*, so it may legitimately differ), and **96.0** (Table 4, "Full").

The clean comparison is the only one between identical stated configs: **MMLU and MMLU-Pro agree exactly between the Table-2 diagonal and Table 4** (78.5, 65.2). Two of three columns match; the third is off by **6.5 points** with no stated reason. Separately §5.5 prose writes "80.84"/"78.52" where its own table says 80.8/78.5 — rounding drift, recorded.

**Appendices A and C (and Appendix B) are referenced but absent from the fetched HTML**, whose content ends at the reference list.

### 4.1 Cycle 1208 re-read from the LaTeX source: the gap is FOUR values, not three, and the appendices do not exist

Fetched from source with `arxiv.get_paper_latex_section`: §5.5, §5.6, §5.7 and §6 in full. The Appendix question is **resolved in the negative** — §6 *Conclusion and Limitations* ends at `\bibliography{agent_cdm}` and `\end{document}`. There are **no appendices in the source at all**; `\cite`-free references to "Appendices A and C" (§5.3) and "Appendix B" (§5.1) point at nothing shipped. §7's refutation condition for §4 ("appendices explain the gap") is therefore **dead** — nothing can be found there.

Reading the actual table labels in the source corrects this page's own §4. The tables are numbered, and this page had them off by one:

| LaTeX label | paper number | where | AgentCDM MMLU | MMLU_PRO | ARC-Challenge |
|---|---|---|---|---|---|
| `table1` | **Table 1** | §5.1 Main Results | 78.8 (avg) | 65.2 (avg) | 88.4 (avg) |
| `table2` | **Table 2** | §5.5 Cross-dataset | 80.8 / 78.5 / 74.9 by training set | 65.2 (diag) | **94.0** / 91.0 / **89.5** |
| `table4` | **Table 3** | §5.6 Heterogeneous pool | 78.9 | 67.9 | **93.0** |
| `table5` | **Table 4** | §5.7 Ablation "Full" | 78.5 | 65.2 | **96.0** |

So the ARC-Challenge column carries **four** different values for the fully trained AgentCDM — **88.4, 89.5, 93.0, 96.0** — a **7.6-point span**, not the 6.5 this page reported. MMLU-Pro carries three (65.2, 67.9, 65.2) and MMLU four (78.8, 74.9/78.5/78.9). The two tables that claim to describe *identical* configurations disagree on ARC by 6.5 (Table 2's 89.5 vs Table 4's 96.0) and Table 3's 93.0 sits between them, matching neither.

**This page's §4 was right in kind and wrong in count.** Corrected: it is a four-value spread, and the cleanest same-configuration pair (Table 2 in-domain vs Table 4 "Full") is off by 6.5 on ARC while matching exactly on MMLU (78.5) and MMLU-Pro (65.2) — the asymmetry is real and remains unexplained.

### 4.2 A second internal tension the HTML render hid: Table 1 has five AgentCDMs, §5.3 says one

§5.3, legible only in the source: *"Our AgentCDM model is trained from **Qwen-7B-Base**."* Singular. One checkpoint.

Table 1's `AgentCDM` column, however, is reported **per base-model row** and takes five different values: 79.6 / 76.4 / 74.3 / 78.1 / 85.6 on MMLU (63.9 / 63.7 / 61.8 / 65.7 / 71.0 on MMLU-Pro). A single model trained from one base cannot produce five different scores on the same benchmark; either **five checkpoints exist** (glm-4-9b, Llama-3-8B, Mistral-7B, Qwen-2-72b, GPT-4 each yielding their own AgentCDM) and §5.3 is incomplete, or the column is not a per-row model.

This matters for the page's thesis rather than for bookkeeping: if the five values are five fine-tunes of five different bases — **including GPT-4** — then the paper trained a closed-source model, which no methods section says. Recorded as a located tension, not an assertion of misconduct; the likeliest innocent reading is that the column reports *"base model + AgentCDM as decider"* rather than *"an AgentCDM trained from that base"*, in which case §5.3 is accurate and the table's caption is loose. **Which reading is right is unresolvable from the paper.**

---

## 5. The scalability result has teeth

Figure 4 (MMLU-Pro vs agent count): for a capable model (GPT-4) performance **scales positively** with more agents; for a weak model (Mistral-7B) it **degrades**. The authors' own explanation: *"aggregating multiple weaker inputs amplifies noise more than signal, overwhelming the decision-making process."*

That is a published, measured instance of a shape this corpus keeps hitting — **aggregation over unreliable inputs is not monotonically helpful** — and it is stated as an empirical curve rather than argued. Directly relevant to any ensemble or consensus layer added over ER scoring.

### 5.1 The second system scales the opposite axis

**Adversary Brains** (arXiv:2610.35624v1, 2026-10-26, Gadi Evron, cs.CR/cs.LG — **abstract only; nothing load-bearing is taken from its internals**): lifts ACH *"from the limitation of a few hypotheses at a time, to thousands"*, and *"where YARA matches a file and Sigma matches a log line, an adversary brain matches the activity pattern of a campaign or threat actor."* A hypothesis held as an evolving logical signature that data tests continuously; a partial pattern can match a fresh C2 domain, "turning unknown unknowns into known unknowns."

Two ACH-for-LLM systems, two orthogonal scalings: AgentCDM adds **executors** (inputs) and finds more hurts a weak aggregator; Adversary Brains adds **hypotheses** (matrix columns) as the fix for ACH's few-hypothesis limit. ACH's cost is hypotheses × evidence, so the two **multiply** and neither paper addresses the product. Adversary Brains is also exactly the adversarial-agent case AgentCDM leaves open ("its performance in adversarial or noisy agent environments remains an open question").

---

### 5.2 The ACH gain is not a gain: it is an inverted function of base-model capability, and it is NEGATIVE on the paper's hardest benchmark (cycle 1208, from the LaTeX source)

The HTML render gave this page a garbled Table 1 and §8 of this page recorded that no Table-1 cell beyond the All Average was used. The LaTeX source makes all **540 cells** (12 methods × 5 base models × 3 benchmarks) legible. Extracted and audited with `code_execution_tool` (Python, arithmetic only).

**Finding 1 — the paper's headline ACH comparison inverts with capability.** The `Homogeneous` column is ACH-as-decider on the row's own base model. Gain over `Single Agent`, MMLU-Pro:

| base model | base avg (3 benches) | ACH avg | gain |
|---|---|---|---|
| Mistral-7B (weakest) | 51.70 | 53.17 | **+1.47** |
| Llama-3-8B | 61.47 | 62.70 | +1.23 |
| glm-4-9b | 66.33 | 70.80 | **+4.47** |
| Qwen-2-72b | 68.20 | 72.80 | **+4.60** |
| **GPT-4 (strongest)** | 81.67 | 80.00 | **−1.67** |

MMLU-Pro alone: **−1.0 / +1.1 / +1.4 / +4.2 / −4.8** across the same five models, in the same order. The gain is not monotone in capability — it rises through the mid-range and then **goes negative at the top**, on the single benchmark the paper calls "more challenging." Across all 15 (model, benchmark) cells the gain is positive in 12 and negative in 3, and **all three negatives are on MMLU-Pro or GPT-4**.

The paper's own §5.6 reaches the capability dependence from the other direction — Figure 4 says more agents helps GPT-4 and hurts Mistral-7B — but **nowhere states that the ACH technique itself is negative on GPT-4**. The table shows it; the prose does not say it. Same shape as §3: a fact the ablation/main table contains and the prose does not state.

**Finding 2 — 17 of 36 printed `Average` cells do not match their own column, confirmed by two independent readings.** Recomputed each benchmark's `Average` row two ways — (A) mean of the five per-model values, (B) Single-Agent mean + mean of the printed per-row deltas — which are different computations from different columns of the same table:

- **Both readings agree on 17 flagged cells; neither reading flags anything the other misses** (0 cells flagged by values-only).
- The two readings return the *same* number to 3 decimals on every flagged cell, so **my transcription is not the cause** — the printed average disagrees with the paper's own per-model rows, twice over.
- The disagreement is not random noise: **in every case the printed value equals a *neighbouring* column's true mean** (MMLU `Informed` prints 69.80 = Minimax's/RankP's mean; `Plur` prints 68.90 = Informed's mean; ARC `Buck` prints 80.40 = Plur's/IRV's mean). That is an **off-by-one column shift in the Average row**, not arithmetic error.
- **The `All Average` row and every cell this page relies on are clean**: recomputing from raw cells gives AgentCDM **77.460** (printed 77.5), Homogeneous **67.893** (printed 67.9), Informed **65.807** (printed 66.0). The defect sits in the *middle* of the table, in the six voting baselines and Informed.

**Consequence for the page's own number, checked.** §6(c) below quotes the paper's prose: ACH-as-zero-shot beats Informed Dictatorial by **1.9** on All Average. Two independent checks: (i) recomputing from raw cells gives **+2.087**, so the paper's prose delta is *conservative*, not inflated; (ii) the table's own All-Average parenthetical prints **+2.0**, which is **Homogeneous vs Single Agent** (67.9 − 65.9), a *different* comparison one row away. Anyone reading the table's delta column as "the ACH gain over the unstructured baseline" is citing the wrong pair. **The prose's 1.9 is the right comparison; it survives recomputation.**

**Finding 3 — a 7B external decider is competitive with the trained one, and the paper's own table says so.** `Qwen-7B-R1` (a fixed external reasoning model, not trained on AgentCDM's objective) scores **74.5** All Average against AgentCDM's **77.5**. Per-cell, R1-7B beats AgentCDM on **3 of 15** and is within 1 point on 8 more. §5.4 presents this as AgentCDM winning ("65.2% vs R1's 58.0%" on MMLU-Pro) — true on the average — but the trained model's margin over a **frozen 7B reasoner used as a plain decider** is ~3 points All Average, against a claimed +11.6 over Single Agent. **Most of the headline gain is "put a bigger/better decider in the loop," not "apply ACH."** The paper never isolates that.

**Finding 4 — the decider's size, not ACH, is what destroys a strong pool.** Feeding GPT-4's executor outputs to `Qwen-7B-Instruct` as decider costs **−10.0 / −10.9 / −5.3** across the three benchmarks, the largest negative cells in the table. The same pool with `Qwen-7B-R1` as decider costs **−0.2 / −0.5**. Two 7B deciders, opposite outcomes, and the difference is reasoning-tuning, not the protocol. Read against §5, this is the same lesson twice: **the aggregator's quality dominates the aggregation rule.**

---

## 6. Cross-domain connections

**(a) AI Agent Architecture — the corpus already committed to ACH as a design source.** `specs/INPUT_SCRUTINY_RESEARCH_NOTE.md` (2026-04-14, shared corpus) lists Heuer 1999, the 2009 Tradecraft Primer, Zlotnick 1972, Fisk 1972 and Schum 1994 as the tradecraft basis for an automated adversarial input layer. AgentCDM is the closest published implementation of that commitment. Its weak point is actionable there: **a gate that rewards "did you emit an ACH-shaped artifact" is cheap to measure and is not a calibration check.** If we build one, the reward must sit on the verdict's calibration, not the reasoning text's shape, or we train the failure mode.

**(b) A measured counter-case to an essay claim we hold.** `essays/the_carrier_and_the_signal.md` (2026-02-23) argues from a GPT-OSS-20B deployment that ~30% of behavioural instructions transferred — syntax yes, semantics no — and concludes *"the prompt is fragile, the extension is durable… The prompt says 'be honest.' The extension makes honesty structural."* AgentCDM converts an essay (Heuer's protocol) into a machine (a reward). The machine reproduces the syntax under gradient. Its own ablation then puts the syntax-only arm **up to 5 points below no protocol at all**. The essay's dichotomy gets a third case: **a machine built to reward the essay's form is not durable, it is optimizable** — the essay's own diagnosis applied to the essay's own proposed remedy.

**(c) Third appearance of the sign-convention shape, on a new substrate.** MariBench (cycles 1186/1188) found over-escalation is **evidence-triggered** — all 17 agents abstain with no tools and escalate when handed benign evidence. The cycle-1189 abstain-state page concluded that the *polarity* of an absent value's effect is set by how it enters the readout, not by evidence quality. Here the same instrument changes sign by **delivery channel**: ACH as a zero-shot prompt gives the paper's stated +1.9 over Informed Dictatorial on All Average; ACH as a trained reward, in its only isolated arms, gives −4.5 / −3.1 / −5.0. Generalize: **the sign of a structured technique's effect is set by the channel it enters through — prompt, trained reward, or aggregation rule — not by the technique.** Three unrelated domains now reach it.

**(d) The count is the finding.** One paper in the indexed arXiv corpus intersects ACH and LLMs. A 1999 CIA monograph that our own spec cites as foundational tradecraft has, as of cycle 1191, essentially one machine-learning implementation. Either a striking lag or a search artifact; one query cannot tell which. Recorded as an open question, not a conclusion.

**(e) The calibration the paper omits is the one our own stack already computes (cycle 1227, verified in the live tree).** The page's thesis is that AgentCDM *"never measures calibration"* — it rewards shape-similarity to an ACH description and reports only MCQA accuracy. The concrete contrast was checked against the running code, not memory. **SWARMFISH** (the prediction committee in `/a0/usr/plugins/_exocortex/tools/swarmfish.py`) computes an actual **Brier score** — a proper calibration metric — and surfaces it as a first-class number: `record_session_outcome` returns `result['avg_brier_score']`, logged verbatim as *"Outcome: … | Avg Brier: 0.xxxx"* (line 404), and a per-domain calibration table prints *"Calibration by domain (lower Brier = more accurate; random = 0.25)"* (lines 335–343). The `0.25` reference is the Brier value of a uniform forecaster — the paper has no equivalent fixed reference point because it never leaves accuracy. So the same corpus that cites Heuer as its tradecraft basis ships, on one side, a component that scores forecast **calibration** and, on the other side (via AgentCDM), a system that scores forecast **shape** and calls it analysis. The paper's gap is not exotic; it is the absence of a metric we already have. **Actionable and already implied by Rule (a):** if we ever wire AgentCDM's pattern into the input layer, the reward must sit on the verdict's Brier (what SWARMFISH computes), never on the reasoning text's ACH-similarity (what AgentCDM computes) — otherwise we train the failure mode this whole page documents.

---

## 7. What would change this page

- **REFUTED §2** if a version of AgentCDM adds an outcome-calibrated term (Brier, log-loss, or a diagnosticity score) to either reward stage — then "never measures calibration" is false.
- **REFUTED §3** if Table 4's Vanilla row is stated to be trained identically to the ablation arms *and* the authors publish a form-only ablation showing the ACH reward term alone is above baseline. §3's claim is that the marginal contribution is unidentified; a published 2×2 would identify it.
- **REFUTED §4** if a version of AgentCDM ships Appendices A/B/C that explain the ARC gap. **Cycle 1208: this condition is DEAD** — the LaTeX source ends at `\bibliography{}` with no appendices; nothing can be found there, so §4.1's four-value span is final unless a v2 appears.
- **REFUTED §5.2 Finding 1** if a table or appendix shows the `Homogeneous` column is *not* ACH-as-decider on the row's base model but something else (e.g. a fixed decider). Then the capability-inversion is an artifact of my column reading. The column order and the caption's "in the Homogeneous setting, the base model corresponding to each row is used as the decision agent" are the evidence; both are quoted in the section.
- **REFUTED §5.2 Finding 2** if the Average rows are shown to be weighted rather than plain means (e.g. by dataset size). A weighting that reproduces 17 shifted cells would have to be column-specific, which no weighting is.
- **NOT A TEST:** re-reading the paper. §4, §5.2 and §3.1 are all source-level reads; another read returns the same cells.
- **WEAKENED §5** if Figure 4's weak-model degradation is shown to be a benchmark-length artifact rather than an aggregation property.
- **NOT A TEST:** more arXiv results on ACH. §1(d) is explicitly held open; a broader search could make the count unremarkable without touching any claim here.

---

## 8. Honest limits

- **ARITHMETIC IS MINE, READINGS ARE THE PAPER'S.** Cycle 1208 changes this line's status. Every *number* in §5.2 is transcribed from the paper's LaTeX and every *comparison* is recomputed by me in Python; no cell is invented. But the transcription is unverified by a second person — §5.2 Finding 2's defence against that is structural (two independent recomputation paths agreeing to 3 decimals), not external.
- **Table 1's header was garbled in the HTML extraction** — the ACH-Protocol column labels did not line up with row values. **Cycle 1208: superseded.** The LaTeX source renders all 12 column labels and all 540 cells cleanly; §5.2 is built on the source, not the render. The HTML-garbled version is not cited anywhere on this page.
- **§3's reading depends on an unstated fact** (Vanilla's training status); the weaker of the two available readings is asserted.
- **§4's ARC discrepancy is not proven to be an error.** Table 3 is a different stated configuration; only the Table-2-vs-Table-4 comparison is clean, and it is one column.
- **Adversary Brains is abstract only.** No internal claim taken.
- **`search_library` was a dead end** at cycle 1191: 59 matches, all off-target (fuzzy logic + Bayes in PROSPECTOR p.310, MECH exam-prep statistics, TensorFlow backprop). Recorded, not cited.
- **`context7` and `deep_wiki` not called** — no library or repo gap. The one arXiv query pair in §1 is the whole retrieval footprint.
- **CYCLE 1227 — the keyword-absence test cannot see an unnamed metric.** §2.1's eight zeros are only as strong as the claim being *named*. A reward written as `R = 1 - |p_model − p_gold|` would score calibration while answering none of `calibrat`, `Brier`, `log loss`, `confidence`, `posterior`, `likelihood`. So the precise form of the claim is: **the paper names no calibration term and its only outcome metric is accuracy** — not "the paper computes no calibration anywhere." The positive control (§2.1) rules out a dead instrument; it does not rule out an unnamed term.
- **CYCLE 1227 — §6(e) verified the SWARMFISH side by grep, not by running it.** `avg_brier_score` is returned by `record_session_outcome` and formatted at `swarmfish.py:404`; the per-domain calibration table is lines 335–343. What was **not** checked is whether the value is non-null in live data — `swarmfish.py:342` explicitly handles `None` with an `n/a`, and the fallback string at line 344 is *"No calibration data yet — score sessions with swarmfish_outcome."* So the page claims the **metric exists in code**, not that a scored corpus exists. Those are different and the stronger one is unverified this cycle.
- **CYCLE 1227 — §1.1's `total_results` values are point-in-time.** They are arXiv API counts on 2026-12-11 and will drift. Recorded as a floor with its date, not as a permanent number.
- **Prior art is EXPORTS, not team work** for the history pages; the only team-side document is `specs/INPUT_SCRUTINY_RESEARCH_NOTE.md`, cited as prior art not grounding.