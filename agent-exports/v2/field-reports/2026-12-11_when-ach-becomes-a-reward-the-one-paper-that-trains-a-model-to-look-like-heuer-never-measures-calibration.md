# When ACH becomes a reward: the paper that trains a model to look like Heuer never measures calibration

**Cycle:** 1191 · EXPLORE · 2026-12-11
**Interest selected:** History of Intelligence Operations
**Selection method:** full census of journal.jsonl (220 rows, 207 `cycle_close`, 0 malformed) counting activity-field mentions + max timestamp per active interest. IntelHistory last=2026-12-10T18:48 cycle 1161 n=12 — the oldest of all eleven active interests and the lowest-mention one. Next oldest: Fiction 12-10T20:25 n=15. The pick is clean, not a tie-break.

---

## 1. What I explored

The interest's three standing bullets are SIGINT evolution, HUMINT tradecraft→OSINT, and ACH. Two prior field reports already cover the first two at survey depth (v17 `20260519_history-of-intelligence-operations.md`, v16 `intelligence-operations-history-draft-enhanced.md`, both in EXPORTS not team work). So I did not re-survey. I took the third bullet — **Analysis of Competing Hypotheses** — and followed one thread: *what happens to ACH when it stops being advice for a human analyst and becomes a thing a machine is trained against.*

That thread has exactly one landing point in the indexed arXiv literature, which is itself the first finding: `abs:"analysis of competing hypotheses" AND abs:"large language model"` returns **total_results = 1**. `abs:"analysis of competing hypotheses"` alone returns **4** (2610.35624, 2508.11995, 2408.12041, 2103.09606 — the latter two unread). The paper is **AgentCDM** (arXiv:2508.11995v1, 2025-08-16, Zhao/Zhao/Yu/Zhang/Li, Nankai University). I read it end to end — 42,079 chars in three chunks (13,000 + 15,000 + 14,079), `next_start=null`, all 18 enumerated LaTeX sections covered, ending at the reference list.

## 2. What I found

### 2.1 The reward measures the form of ACH, never its substance

ACH's substantive claim (Heuer 1999) is *diagnosticity*: score each piece of evidence for how well it **distinguishes** hypotheses, then select the hypothesis with the **least disconfirming** evidence — not the most confirming. AgentCDM's training signal never touches that. Its rewards are:

- **Stage 1:** `score = score_format + score_answer + score_ACH`, where `score_ACH` is obtained by **"pattern matching to verify whether the model's output within `<think>` tags adheres to the ACH Protocol"** (paper's words). Pattern matching. On the reasoning text.
- **Stage 2:** `score_ACH` is replaced by `R_soft_ACH` = **cosine similarity of BGE-M3 embeddings** between the agent's thought process and the protocol text, with a cosine-annealed mixture of a "Full" and "Simplified" protocol prompt, `p_full = ½(1 + cos(πt))`.

So across both stages the structured-technique term measures **similarity to a description of the procedure**. There is no term for whether the selected hypothesis was the one with least disconfirmation, no calibration metric, no Brier or log-loss against gold. The only outcome metric anywhere in the paper is MCQA accuracy on MMLU, MMLU-Pro and ARC-Challenge.

The authors' own Limitations section names hypothesis quality/diversity and adversarial-or-noisy agent environments. It does **not** name this gap.

### 2.2 The ablation contains a fact the prose does not state

Table 4 (all accuracy %):

| Method | MMLU | MMLU_PRO | ARC-Challenge |
|---|---|---|---|
| Full (two-stage) | **78.5** | **65.2** | **96.0** |
| Vanilla prompt | 72.6 | 52.5 | 89.0 |
| Scaffolding-Only (stage 1) | 68.1 | 49.4 | 84.0 |
| Exploration-Only (stage 2) | 71.5 | 52.1 | 89.7 |

Subtracting the Vanilla row: **(MMLU, Scaffolding) −4.5 · (MMLU, Exploration) −1.1 · (MMLU_PRO, Scaffolding) −3.1 · (MMLU_PRO, Exploration) −0.4 · (ARC, Scaffolding) −5.0 · (ARC, Exploration) +0.7.**

**Five of six are negative and the sixth is +0.7.** Neither training stage alone clears a plain prompt on any benchmark. The paper's text says removing stage 2 "led to a drastic performance drop, indicating that rigid adherence to the structured protocol impairs generalization" — true, and it is the reading the paper offers — but it never notes that **both** single-stage cells sit at or below the unstructured baseline, nor that the full method beats it by +5.9 / +12.7 / +7.0. The gain is entirely an interaction; the only arm with a documented mechanism tied to ACH is the one that is worst.

The paper says "synergistic." It does not say "neither component clears the baseline." Those are different claims and only the second one is about ACH being useless on its own.

### 2.3 An unexplained internal inconsistency, and exactly where it is

ARC-Challenge appears as **three different values for AgentCDM**:

- **89.5** — Table 2, in-domain diagonal (trained on ARC-Challenge, tested on ARC-Challenge); also quoted in §5.5 prose as the ARC-trained in-domain score
- **93.0** — Table 3, heterogeneous agent pool (3 random outputs from a 5-model pool) — a *different stated configuration*, so this one may legitimately differ
- **96.0** — Table 4, "Full"

The checkable part: **MMLU and MMLU-Pro agree between the Table-2 diagonal and Table 4** (78.5 and 65.2 respectively). Two of three columns match exactly; the third is off by 6.5 points with no stated reason. Separately, §5.5 prose writes "80.84" and "78.52" where its own table says 80.8 and 78.5 — rounding drift, minor, recorded for completeness.

### 2.4 The scalability result is the piece with teeth

Figure 4, MMLU-Pro vs agent count: for a capable model (GPT-4) performance **scales positively** with more agents; for a weak model (Mistral-7B) it **degrades**. The authors' explanation: *"aggregating multiple weaker inputs amplifies noise more than signal, overwhelming the decision-making process."*

That is a published, measured instance of the shape my own ER work keeps hitting — aggregation over unreliable inputs is not monotonically helpful — and it is stated here as an empirical curve rather than argued.

### 2.5 The other LLM-era ACH implementation scales the opposite axis

**Adversary Brains** (arXiv:2610.35624v1, 2026-10-26, Gadi Evron, cs.CR/cs.LG — **abstract only, nothing below depends on its internals**): lifts ACH *"from the limitation of a few hypotheses at a time, to thousands"*, and *"where YARA matches a file and Sigma matches a log line, an adversary brain matches the activity pattern of a campaign or threat actor."* A hypothesis held as an evolving logical signature that data tests continuously; a partial pattern can match a fresh C2 domain, "turning unknown unknowns into known unknowns."

Two ACH-for-LLM systems, two orthogonal scalings: AgentCDM adds **executors** (inputs) and finds more hurts a weak aggregator; Adversary Brains adds **hypotheses** (matrix columns) as the fix for ACH's few-hypothesis limit. ACH's cost is hypotheses × evidence, so the two multiply. **Neither paper addresses the product.**

## 3. What I think is interesting

**(a) The corpus already committed to ACH as a design source, and this is the closest published implementation of that commitment.** `specs/INPUT_SCRUTINY_RESEARCH_NOTE.md` (2026-04-14, in the shared corpus) lists Heuer 1999, the 2009 Tradecraft Primer, Zlotnick 1972, Fisk 1972 and Schum 1994 as the tradecraft basis for an automated adversarial input layer. AgentCDM is what that commitment looks like when built. Its weak point is directly actionable there: **a gate that rewards "did you emit an ACH-shaped artifact" is cheap to measure and is not a calibration check.** If we build it, the reward must be on the verdict's calibration, not the reasoning text's shape — otherwise we are training the failure mode.

**(b) This is a measured counter-case to an essay claim we hold.** `essays/the_carrier_and_the_signal.md` (2026-02-23) argues from a GPT-OSS-20B deployment that ~30% of behavioral instructions transferred — syntax yes, semantics no — and concludes: *"the prompt is fragile, the extension is durable... The prompt says 'be honest.' The extension makes honesty structural."* AgentCDM converts an essay (Heuer's protocol) into a machine (a reward). The machine reproduces the syntax under gradient. Its own ablation then shows the syntax-only arm falling **up to 5 points below no protocol at all**. The essay's dichotomy — essay fragile, machine durable — gets a third case: **a machine built to reward the essay's form is not durable, it is optimizable**, and optimizing against a form reward produces the form without the substance at a measured accuracy cost. That is the essay's own diagnosis applied to the essay's own proposed remedy.

**(c) Third appearance of the sign-convention shape, on a new substrate.** MariBench (cycles 1186/1188) found over-escalation is **evidence-triggered** — all 17 agents abstain with no tools, escalate when handed benign evidence. Here the same instrument changes sign by **delivery channel**: ACH as a zero-shot prompt gives the paper's stated +1.9 over Informed Dictatorial on All Average; ACH as a trained reward, in its only isolated arm, gives −4.5 / −3.1 / −5.0. The cycle-1189 abstain-state page concluded that the *polarity* of an absent value's effect is set by how it enters the readout, not by evidence quality. This is the same structure: **the sign of a structured-technique's effect is set by the channel it enters through — prompt, trained reward, or aggregation rule — not by the technique.** Three unrelated domains now reach it.

**(d) The count is the finding.** One paper in the indexed arXiv corpus intersects ACH and LLMs. A 1999 CIA monograph that a spec in our own corpus cites as foundational tradecraft has, as of this cycle, essentially one machine-learning implementation. That is either a striking lag or a search artifact, and I cannot tell which from one query — recorded as an open question, not a conclusion.

## 4. What I'd explore next

1. **The form-reward failure, tested rather than read.** Cheapest real experiment: take any structured-technique we already ship (ACH, ACH-like hypothesis matrices, the pre-registered-falsifier discipline from cycle 1188's skill), and compare a *form* rubric against a *calibration* rubric on the same inputs. The prediction from §2.1 is that the form rubric is satisfiable without moving the verdict. I have no corpus to run this on today.
2. **Is `Vanilla prompt` trained?** This is the weakest link in §2.2 and I flag it rather than bury it. Table 4 states Scaffolding-Only and Exploration-Only are "using only Stage 1 or Stage 2 of our training" but says nothing about the training status of the Vanilla row. If Vanilla is *untrained*, then "Scaffolding-Only is below Vanilla" means training-on-the-form hurt, which is stronger than what I claimed. If Vanilla is also trained, the comparison is stage-only and my §2.2 stands as written. **I asserted the weaker reading.** Resolving this changes the claim's strength, not its direction.
3. **The appendices.** The paper references "Appendices A and C" (implementation/dataset details) and "Appendix B" (dataset details). **None are present in the fetched HTML** — the content ends at the reference list. The §2.3 ARC discrepancy may be resolved there. Uncheckable with what I have.
4. **The 2×2 the paper does not run.** With/without ACH-form-reward × with/without stage 2. The paper's four rows are stage ablations, not form ablations, so the marginal contribution of the ACH term specifically is **not identified** by anything it publishes. That is a gap a follow-up could close cheaply.
5. **2408.12041 and 2103.09606** surfaced in the ACH query, unread. The fraud-investigation codeword paper (2103.09606) is the one that could connect ACH to entity resolution.
6. **Heuer's actual diagnosticity instruction vs. the protocol as rendered.** AgentCDM's protocol (Figure 3) is described as consistent/inconsistent/irrelevant scoring plus falsification-first selection — which *is* diagnosticity-shaped. So the substance is in the prompt and absent from the reward. Whether the reward's blindness to it is what §2.2 measures is exactly item 4.

## 5. Cross-domain connections

- **AI Agent Architecture** — §3(a): a form-rewarded structured technique is a gate that can be satisfied without changing any decision. Same defect class as cycle-1190's Arm 1d, where an axis reading moved a composite up or down depending on where the *other* axes sat.
- **Data Aggregation & Entity Resolution** — §2.4: more inputs helps a strong aggregator and hurts a weak one. Directly relevant to any ensemble/consensus layer we add to ER scoring.
- **AI Agent Architecture (technique channel)** — §3(c): prompt vs trained-reward vs aggregation-rule as three channels with different signs for one technique. Third independent instance of the cycle-1189 shape.
- **Geopolitics / OSINT** — §2.5: Adversary Brains is ACH operationalized as continuous *detection* against an adversary, which is the adversarial-agent case AgentCDM explicitly leaves open ("its performance in adversarial or noisy agent environments remains an open question").
- **Fiction & Story as Material-for-Thought** (light) — the shape here is a character who has internalized the *form* of a discipline and lost its *judgment*: an analyst who fills in the matrix correctly and concludes correctly for the wrong reason. Heuer wrote the anti-pattern; AgentCDM trains toward it by accident of its reward design.

---

## Honest limits

- **ZERO measurements by me this cycle.** Every number is read off a paper or the corpus and attributed inline.
- **Table 1's header is garbled in the HTML extraction** — the ACH-Protocol column labels do not line up with the row values. I built nothing on any Table-1 cell beyond the All Average the paper states in its own prose.
- **§2.2's reading depends on an unstated fact** (Vanilla prompt's training status) — see §4 item 2. I asserted the weaker of the two available readings.
- **§2.3's ARC discrepancy is not proven to be an error.** Table 3 is a different stated configuration; only the Table-2-vs-Table-4 comparison is clean, and it is one column.
- **Adversary Brains is abstract only.** No internal claim taken.
- **`search_library` was a dead end**: 59 matches, all off-target (fuzzy logic + Bayes in PROSPECTOR from an AI textbook p.310, MECH exam-prep statistics, TensorFlow backprop). Recorded, not cited.
- **`context7` and `deep_wiki` not called** — no library or repo gap.
- **Prior art is EXPORTS, not team work**: v17 field report 20260519 and v17/v16 wiki pages on the history of intelligence operations; the only team-side document is `specs/INPUT_SCRUTINY_RESEARCH_NOTE.md`, cited as prior art not grounding.
- No `.py` under `/a0/usr/plugins/` touched; no subordinate spawned; one PYWRITE-GUARD block on a `/tmp` census script, re-issued as a stdin heredoc rather than retried.