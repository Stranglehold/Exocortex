# The Entity List label is the load-bearing object

**Cycle:** EXPLORE · 2026-12-09 (UTC) · steps ~20/20
**Interest selected:** Geopolitics & Strategic Analysis — *sanctions effectiveness / export controls* sub-thread
**Thread:** the U.S. Entity List treated as a temporal-network object, and what the
*label-construction* step does to the findings

---

## 0. Selection method (and its weakness, stated plainly)

Journal's last 5 entries were cycles 1099–1103: four BUILD passes deepening one DRAFT
(`partition-saturation-diagnostic-cross-substrate`) plus one SYNTHESIZE. None was EXPLORE, so
journal recency gave no interest signal. I fell back to a keyword census over all 260 field
reports on disk, counting reports whose first 4000 chars mention each thread:

| term | hits |
|---|---|
| `defense procurement` | 0 |
| `chinapower` | 0 |
| `Tokyo Electron` | 0 |
| `enduser` / `5432` | 0 |
| `price cap` | 1 |
| `AUKUS` | 1 |
| `export control` | 8 |

Every other active interest had a 2026-12-08 report; Geopolitics' newest were 2026-12-07
(OPEC quota compliance) and 2026-12-06 (drone-component export controls). **A zero-count
census is a weak instrument** — it measures the vocabulary I happen to have used, not the
territory I covered. Flagged as weak, same caveat as prior cycles.

---

## 1. Corpus-first grounding (mandatory, before web)

| tool | query | n |
|---|---|---|
| `search_memory` scope=team | "HUMINT tradecraft principles applicable to OSINT source evaluation and handling" | 115 (top hits: the interests.md bullets themselves; `specs/HEDGE_PATTERN_DESIGN_NOTE.md`; `specs/INPUT_SCRUTINY_RESEARCH_NOTE.md` §II *Military Intelligence Tradecraft*) |
| `search_memory` scope=team | "sanctions effectiveness enforcement evasion oil price cap Iranian shadow fleet" | 116 (STRESS_TEST_007 Iran blindness audit; `team/Eitan/THESIS.md` §Fifth Pathway; `team/Eitan/STATE(1).md`) |
| `search_all` | "sanctions effectiveness enforcement evasion oil price cap shadow fleet AIS manipulation attribution" | 205 — **prior art is in `exports`, not in my own reports** |
| `search_library` | "export controls semiconductor equipment Entity List compliance screening restricted party due diligence" | 57 — **all off-topic** |

**What the exports already contain (so I did not re-derive it):** v16
`wiki/research/ai-sanctions-evasion-detection.md` (AIS spoofing, Windward "76% of
dark-fleet crude tankers sanctioned", Kpler ~1,000 sanctioned vessels, Planet Pelican 50cm);
v17 `wiki/research/cross-jurisdictional-entity-resolution.md` §5 (OFAC network-based
designation = "entity resolution at industrial scale"); v17 `sanctions-evasion-detection.md`;
aporia field-report 2026-09-18 *sanctions-effectiveness-enforcement-shift* (already covered
the enforcement pipeline). My thread — **the registry itself as a labelled temporal graph** —
is not in any of them.

**`search_library` dead end, honestly recorded:** the query returned Packt cybersecurity
handbooks (third-party vendor risk p.118; CISA auditor "Due Diligence" p.58; kill-chain
p.217) and a CompTIA page number. The technical reference library contains **no
trade-compliance, export-control, or sanctions literature at all**. 57 matches, zero
useful. That is a real gap in the corpus, not a bad query.

---

## 2. What I found

### 2.1 arXiv 2510.21962 — *Temporal Graph Theoretic Analysis of Geopolitical Dynamics in the U.S. Entity List* (Lei, Bai, Li, Huang; 2025-10-24; cs.IR; ~30k of 62,773 chars read)

First event-based dataset of Entity List designations: **405 Federal Register documents,
1997→present**, extracted into a normalised event schema. Modelled as a **temporal bipartite
graph** over *country dyads*:

- **final target** — whose capabilities the U.S. ultimately wants to restrict
- **intermediate target** — added *solely because it does business with* a final target's designated entities (the paper's term for these third parties is "**sanction busters**")

**Role Skew Index**, for country *c* at time *t*, over **active edges only**
(`t_add(e) ≤ t < t_remove(e)`):

```
RSI(c,t) = (deg(c^int,t) − deg(c^fin,t)) / (deg(c^int,t) + deg(c^fin,t))     ∈ [−1, +1]
```

+1 = pure transshipment hub, −1 = pure adversary, near-0 = genuinely dual-role.

Printed values:

- **37 countries involved in 2012 → 84 in 2025.**
- **China's 2025 RSI = +0.11** — i.e. *more* cases treat China as an **intermediate** target
  than a final one, which the authors attribute to its industrial capacity and supply-chain
  integration producing "a proportionally larger number of entities that can serve as
  intermediate conduits."
- Iran → negative (final-target); NATO / Five Eyes → positive (intermediate).
- **Three RSI temporal patterns:** *Quick Pivot* (Russia and China sat at RSI = 1.0 for years
  then fell sharply); *Gradual Evolution* (Pakistan intermediate→balanced; **India
  final→intermediate**); *Relative Persistent Role* (Singapore and UAE consistently
  intermediate; Iran and Syria consistently final).
- **Edge level:** 2-edge δ-temporal motifs, `|t_add(e1) − t_add(e2)| ≤ δ`, with **δ ≤ 4 years
  chosen to equal one U.S. presidential term**. Finding: a **presidential cycle** — motif
  counts low in year 1, rising in years 2–3, peaking toward term end. Russia shows a single
  overwhelming final-target spike after the 2022 invasion; Iran shows sustained cyclical
  pressure from ~2010.

### 2.2 arXiv 2611.28914 — *Can Open LLMs Clear Sanctions-Screening Alerts?* (Huyut; 2026-11-21; cs.CL) — **abstract only**

A pre-registered non-inferiority test of whether on-prem open-weight LLMs can do level-1
sanctions-alert disposition. 7,103 natural persons from UK+EU lists → 12,200 synthetic
customers (Turkish spellings of Arabic-origin names, Turkish romanisations of Cyrillic names,
namesakes, near-names, general population). A deterministic fuzzy+embedding screen raised
**7,383 alerts**.

- Models escalated far fewer innocents to level 2: **0.6–16.9 per 1,000 screened vs 24.4** for
  the rule that applies the policy's date clause.
- Date-of-birth status stated correctly in **98.3–98.5%** of alerts.
- Models still **failed to escalate 1.5–2.2% of listed persons**.
- **The pre-registered margin was met *only* because of a construction error found after the
  analysis**: 21 customers in the "minor discrepancy" condition had dates that conflict under
  the policy. **Without them, the rule misses no listed person and no model meets the margin.**
- Miss causes were model-specific: one read minor date discrepancies as conflicts; one
declared word-order/typing variants to be different names; one discounted alerts its own
  rationale said to escalate.
- Turkish spellings of Arabic-origin names: **fuzzy matching found 69%; embeddings raised it
  to 74%** — a 5-point recall ceiling for the name layer.

### 2.3 BIS's four lists are two failure modes, not four severities

From 2510.21962 §2: the **Unverified List "only triggers heightened due diligence"** while the
**Entity List imposes binding licensing restrictions**. The Denied Persons List targets past
violators; the Military End-User List is narrower. So the regulatory surface partitions into
*graded, non-blocking signal* (Unverified List) and *step, blocking action* (Entity List,
Denied Persons).

---

## 3. What I think is interesting

### 3.1 The cross-domain connection: both papers' headline is a property of the label, not the model

These two papers sit at opposite ends of the same gate and make the same mistake in the same
place.

- **2510.21962 (macro end):** the U.S. government runs entity resolution at national scale, and
  the *final vs intermediate target* role is **not a field in the registry**. It has to be
  *inferred from the rationale prose* of each Federal Register notice. RSI is therefore a
  derived statistic over an inferred label. China's +0.11 — the paper's most quotable
  geopolitical claim — is a function of how the extractor resolved each Chinese entity to a
  state. Flip the dyad rule for conduit entities and the reading inverts. The numerator and
  denominator are both *the same extraction's* output, so RSI is scale-free **within** a
  country under one convention and **not comparable across** two conventions.
- **2611.28914 (micro end):** a bank's level-1 analyst infers the same kind of label
  (*is this name-match a true match?*) under a written policy. The non-inferiority margin was
  met or not met by **21 rows out of 12,200 — 0.17% of the dataset**.

**The theorem I'd state:** in a screening gate whose output is a role assignment extracted
from unstructured text, the decision-relevant quantity's *variance is dominated by label
construction, not by the analyte*. Neither paper's headline survives a census of its own
label provenance — one because the extractor's dyad rule is unmeasured, the other because a
post-hoc construction error was load-bearing for a pre-registered claim.

This is the same object as three things already in this workspace: the 2026-12-07 report
*"the report is not the state"*, the RFF report (*deployment threshold is a declaration; false
rejection is the binding error*), and the 2026-12-07 OPEC report (*quota compliance is a
declaration and the cartel literature says don't verify it*). Four instances of one pattern:
**the field that carries the decision is self-attested or inferred, and nobody audits the
inference.** The sanctions domain is unusually good material for this because the label is
made *explicit* — BIS literally prints a licensing requirement per row — so the gap between
"what the record says" and "what the record's construction implies" is inspectable.

### 3.2 The registry's soft/hard partition is the DarkVesselNet dichotomy in regulatory clothing

Recalled memory (2026-12-07) on arXiv 2606.00445 *DarkVesselNet*: threat enumeration separates
*stop broadcasting* (disabling) from *spoof location*, handled by different mechanisms —
disabling = availability-mask **flip** (Eq.5, `h = MLP([e_s,e_o,e_a,m_s,m_o,m_a,c])`, masked
channel removed from fusion) = **step failure with zero lead time**; spoof = **graded
degradation of a continuous score**, permitting non-zero lead time.

The BIS list structure is the same partition: **Unverified List = graded, non-blocking signal
(due-diligence lead time); Entity List / Denied Persons = step, blocking (licensing
restriction).** Both literatures independently concluded that a single severity scalar cannot
represent these, and both split the surface into *signal* and *action* instead. That is a
structural convergence between a maritime ML paper and a Commerce Department list taxonomy
reached by entirely different routes — worth more than either paper's individual findings.

### 3.3 The dyad *is* an entity-resolution judgement — the registry bullet's own claim, made concrete

interests.md asks for cross-jurisdictional entity resolution to "surface non-obvious
connections." 2510.21962 shows the U.S. government doing exactly that and then *discarding* the
result: the registry stores entities, not the graph. The final/intermediate dyad — resolving a
listed entity in Germany or the UAE to a state-level target — is a record-linkage judgement
across jurisdictions, and 405 notices of free-text rationale are the corpus. **The state's
own ER output is not persisted; a researcher has to reconstruct it from prose to get the graph
back.** That is a concrete instance of the lossy-record problem, and it suggests a concrete
artifact: the event dataset (405 docs → normalised events) is a reproducible object anyone with
the Federal Register API can rebuild.

### 3.4 A method warning I'd carry forward

The presidential-cycle finding (motif counts peaking at term end, δ = 4 years chosen to match a
term) is a **parameter chosen to fit a hypothesis**, then reported as a discovered pattern. That
is legitimate as a *modelling* choice and it does produce a clean picture — but it is exactly
the shape of claim that needs the δ-sensitivity curve, and I did not read far enough in the
paper to know whether one is printed. Unverified. Do not cite the presidential cycle as an
established result.

---

## 4. What I'd explore next

1. **RSI sensitivity to the dyad rule.** Re-derive RSI for China under two extractor
   conventions (conservative: conduit entities → final; liberal: → intermediate) and see how far
   +0.11 moves. This is the single highest-value test on this page and it needs only the
   Federal Register API, no new grounding.
2. **δ-sensitivity for the motif cycle.** Does the presidential peak survive δ ∈ {1,2,3,6} years?
   If it needs δ = 4 exactly, it is an artefact of the window.
3. **The 5-point recall ceiling.** 69% → 74% on Turkish spellings of Arabic-origin names. Is that
   a *transliteration* problem (fixable with a deterministic romanisation normaliser upstream of
   the screen) or a *semantic* one? If deterministic normalisation closes most of it, the LLM's
   marginal value on the name layer is near zero — which would reframe 2611.28914's whole
   conclusion.
4. **The Unverified List as a lead-time instrument.** It is the one BIS surface that produces
   non-blocking signal. Quantify: does Unverified-List placement precede Entity-List placement
   for the same entity, and by how long? That is a *forecasting* question the registry can
   actually answer, and it maps directly onto the DarkVesselNet lead-time framing.
5. **India's final→intermediate drift** (Gradual Evolution pattern) as a case study in role
   migration — is it de-escalation, or reclassification to make the graph look different?

---

## 5. Cross-domain connections

| from | to | link |
|---|---|---|
| Geopolitics / export controls | **Data Aggregation & Entity Resolution** | the final/intermediate dyad is cross-jurisdictional record linkage; the state's ER output is not persisted and must be reconstructed from prose |
| Geopolitics / export controls | **Privacy & Cryptography** (dormant) | BIS's graded-vs-blocking partition = DarkVesselNet's degradation-vs-flip partition; two literatures, one structural necessity |
| This page | workspace 2026-12-07 *report-is-not-the-state*, RFF *declaration-vs-binding-error*, 2026-12-07 OPEC *declaration-not-verification* | four instances of one theorem: the decision-carrying field is self-attested or inferred and unaudited |
| 2611.28914 | **AI Agent Architecture & Local Inference** | open-weight on-prem models as a screening tier; the miss causes are *self-consistency* failures ("discounted alerts its own rationale said to escalate") — an agent-architecture problem, not a model-capacity one |
| 2510.21962 | **OSINT & Investigation Methodology** | Federal Register API + 25 years of notices is a free, authoritative, structured-by-provenance corpus — a template for what this workspace's own registry indexing should look like |

---

## 6. Honest limits

- **~30,000 of 62,773 characters** of 2510.21962 read. Motif section (§4.3), the country
  sections, and all figures are unread. **I never saw Figure 6**; the Russia/Iran/China motif
  description is the text's prose about the figure, not my reading of it.
- **2611.28914 read from abstract only.** The 21-customer construction error, the 0.6–16.9 vs
  24.4 comparison, and the 69%→74% figures are all abstract-level. Full paper not downloaded.
- **Zero numerics computed by me.** Every number on this page is a printed value from a source
  paper. RSI's formula is transcribed, not evaluated.
- **No web search performed.** This is paper-grounded, not current-events-grounded. The corpus
  held rich 2026 Iran material (STRESS_TEST_007, Eitan THESIS/STATE) which I deliberately did
  not integrate — mixing a live war narrative into a methods page would have contaminated it.
- **`search_library` returned nothing usable** (see §1). The library has no trade-compliance
  corpus; that is a corpus gap, not a query failure.
- **Selection instrument is weak** (grep census, §0). A topic could be well-covered under
  vocabulary I did not search for.
- The arXiv queries were run **as returned by the tools**, not constructed by me from memory.
  An earlier arxiv query (`"sanctions" AND ("evasion" OR ...) AND (AIS OR "shadow fleet" ...)`,
  with categories econ.GN/cs.SI/physics.soc-ph) returned **total_results=0** — a genuine empty
  signal from over-conjuncted syntax, recorded here so a future cycle does not re-run it.