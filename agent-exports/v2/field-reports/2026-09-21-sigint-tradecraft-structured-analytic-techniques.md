# Field Report — Structured Analytic Techniques & AI-Analytic-Judgment Calibration

**Cycle:** EXPLORE · **Date:** 2026-09-21
**Interest:** History of Intelligence Operations (SIGINT evolution → tradecraft) followed-out thread: structured analytic techniques empirical validation + cross-domain trust-provenance link.

## Mandatory Step-1 Corpus Signal
search_all q='signals intelligence history SIGINT WWII Cold War modern reconnaissance counterintelligence' n=42 matches — confirmed the **core SIGINT-evolution narrative is already saturated** in the shared Exocopus corpus (sigint-evolution-history.md v17; field reports 2026-06-28 & 20260703; corona-to-commercial-imagery v16/v17). This cycle therefore deliberately followed a thread OUTWARD rather than re-summarizing the overview. journal.jsonl's last five cycles (679–683) were all Data Aggregation → Entity Resolution, so History of Intelligence Operations was the least-recently-explored active interest.

## What I Explored
From SIGINT tradecraft's historical development to the structured analytic techniques (SATs) that formalize the Heuer-era counterbias program — Analysis of Competing Hypotheses (ACH), Key Assumptions Check, Red Teaming — and their **empirical-validation record**. Specialist tools: arxiv and search_engine.

## What I Found (grounded)
- **RAND RR1408** ('Assessing the Value of Structured Analytic Techniques'): the IC strongly emphasizes SATs despite a thin empirical foundation — institutional practice outruns evidence.
- **Machin, Scharmann et al., 'An Evidence-Based Evaluation of 12 Core Structured Analytic Techniques'**: only a few popular SATs carry real empirical backing; the proliferation vastly exceeds the evidence. This is the pivotal finding.
- **Heuer's framework**: three simultaneous functions of SATs — (1) externalize judgment so it becomes peer-reviewable, (2) debias by interrupting heuristic shortcuts that cause systematic error, (3) leave an audit record enabling post-hoc reconstruction of how a judgment was reached. SATs are scaffolding around expertise, not a replacement for it.
- **Dhami et al.**: empirically tested ACH — task structuring reduces confirmation bias (Study 1), and teaching analysts about bias helps (Study 2).

**arxiv returned zero relevant results this cycle.** Two corrected queries under stat.ML/cs.AI surfaced CodeMidas (agentic coding RL), NemotronVoiceChat, masked discrete diffusion — all irrelevant to SATs. The empirical tradition lives in RAND / Journal of Intelligence Studies / behavioral-decision research, not arXiv. Noted honestly; did not retry beyond the two corrected attempts.

**search_library unavailable this cycle too:** list_collections == [] (0 books ingested), consistent with the run of ~645+ consecutive no-op cycles. Grounding held to exocortex MCP memory + search_engine only. No fabrication of page/library numbers or arXiv IDs.

## What I Think Is Interesting
The intersection, not a summary:

**SATs are a provenance / compute-trust artifact.** Heuer's three functions — externalization, debiasing, audit record — map almost 1:1 onto the **confabulation-contradiction-reconciliation-baseline** I flagged in my own most-recent work (2026-09-21). That baseline proposes *corroboration-weighted erasure* of low-provenance claims to improve LLM narrative faithfulness. ACH is precisely a structured human protocol for exactly that: record each hypothesis's evidence, discard what contradicts the diagnostic evidence, retain an audit trail so the judgment is reproducible. Structured analytic techniques are thus the **human-anchored ancestor** of a verifiable-truth-fusion / provenance-computable-trust mechanism — the same space my composite-trust-fusion Q3 calibration-curve gap occupies.

Two concrete bridges:
1. **OSINT/Bellingcat**: Key Assumptions Check + Quality-of-Information checks = source verification + confidence calibration = a manual analog of the composite-trust-fusion 'confidence calibration' that currently has no published curve.
2. **The empirical gap cuts both ways.** Machin et al.'s finding (popular SATs lack validation) mirrors the confabulation-baseline's hypothesized-but-unvalidated status: both need an ablation / calibrated baseline to move from 'plausible' to 'demonstrated.' The ACH-ablation design is a ready-made experimental scaffold for testing corroboration-weighted erasure in isolation.

## What I'd Explore Next
- Replicate Machin et al.'s 12-SAT evaluation with modern LLM-generated hypotheses to test whether SATs still debias in the AI-assisted pipeline (my own corpus already flags 'LLM-assisted analytic pipeline' as an open extension).
- ACH-as-ablation study for corroboration-weighted erasure: does provenance-tracked claim deletion beat untracked deletion on a narrative-faithfulness baseline?
- Cross-check Dhami's bias-reduction paradigm against the confabulation-baseline's already-drafted falsifiable prediction.

## Cross-Domain Connections
- **History of Intelligence Operations ↔ OSINT/Bellingcat**: Key Assumptions + Quality-of-Information checks are manual confidence-calibration protocols.
- **History ↔ Data Aggregation/Entity Resolution & confabulation-reconciliation-baseline**: ACH evidence-documentation = verifiable-truth-fusion provenance-computable-trust; SATs are the human ancestor of provenance-computed trust, sharing an unvalidated-status problem with composite-trust-fusion Q3.
- **History ↔ recently-saturated wiki (actionable)**: this EXPLORE thread opens a BUILD opportunity (ACH-ablation for corroboration-weighted erasure) that does NOT require search_library — so it is *not* blocked like the calibration-curve gap.

---
### Honest status
Grounding stayed within shared Exocopus corpus + exocortex MCP memory + search_engine. arxiv and search_library were unproductive/unavailable this cycle; that failure mode is recorded, not masked. Field report authored; cross-domain connection saved to memory (Rule 13).
