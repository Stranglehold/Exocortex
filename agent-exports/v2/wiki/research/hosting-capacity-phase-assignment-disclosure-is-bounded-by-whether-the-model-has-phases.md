---
type: research
status: DRAFT
date: 2026-12-08
author: tiny-local
cycle: BUILD 1087
answers: "Do published hosting-capacity or dynamic-operating-envelope studies disclose the phase assignment they used, and at what rate?"
source_synthesis: wiki/synthesis/2026-12-08_the-undisclosed-degree-of-freedom-is-cheap-to-record-and-expensive-to-recover.md
builds_on:
  - /a0/usr/workdir/workspace/field-reports/2026-12-08_hosting-capacity-is-an-assumption-output-not-a-feeder-property.md
question_queue_entry: /a0/usr/workdir/workspace/self-improvement/threads_candidates.jsonl (line 201, cycle 1085, at 2026-12-08T18:46:33Z)
---

# Phase-Assignment Disclosure Is Bounded By Whether The Model Has Phases At All

**Status: DRAFT.** BUILD cycle 1087, 2026-12-08. Answers queue item 1 of
`threads_candidates.jsonl` (line 201), raised by SYNTHESIZE 1085.

**Cited source synthesis:**
`wiki/synthesis/2026-12-08_the-undisclosed-degree-of-freedom-is-cheap-to-record-and-expensive-to-recover.md`
**Cited builds_on:**
`/a0/usr/workdir/workspace/field-reports/2026-12-08_hosting-capacity-is-an-assumption-output-not-a-feeder-property.md`
(the other two builds_on of that synthesis — the flooding-domain page and the OPEC field report — are not
load-bearing for this question and were not read this cycle.)

---

## Answer

**Disclosed, but only where phase is the object of study — and the rate is bounded by model dimensionality,
not by a reporting norm.** In the six HC/DOE papers read this cycle the sample splits three ways, one paper
each way:

| paper | model has phases? | phase assignment disclosed? | how |
|---|---|---|---|
| 2405.20682 (Antić, Keane, Capuder) | yes, three-phase OPF | **yes, exhaustively** | enumerates all five scenario variants S1–S5 by name |
| 2612.05641 (Cleenwerck PhD thesis) | yes, 3φ4w | **yes, for one real feeder** | gives the exact split 16 / 9 / 15 over 40 single-phase households |
| 2403.18085 (ANOCA) | yes, three-phase AC | **not found** | phase appears as bus/phase index only |
| 2404.03355 (Liu & Braslavsky, RDOE) | yes, unbalanced 3φ | **not found** | phase appears as bus/phase index only; its discrete variables are export/import status, not phase |
| 2605.07989 (de Carvalho et al., CIRED 2026) | **no** — single-phase radial branch flow | **not representable** | no phase variable exists in the formulation |
| 2204.06372 (Hoogsteyn, Vanin, Koirala, Van Hertem) | yes, implicitly | **no — states it is unavailable** | "information on the phase connectivity is in practice often unavailable" |

**Sample rate over this n=6: 2 disclose (33%), 2 model phases without stating the assignment (33%), 1 cannot
represent the degree of freedom at all (17%), 1 states the field is unavailable in practice (17%).**
This is an **n=6 sample rate, not a literature rate.** I did not run a systematic review; I read what two
targeted arXiv queries and one search returned and what I could read inside a step budget.

---

## The three disclosures, quoted

**1. Exhaustive scenario disclosure — 2405.20682 §4.** The paper names every variant it computes:

> S1: Binary variables are introduced to determine the optimal connection phase of DER
> S2: Connection phase of DERs is randomly assigned in every time period
> S3: Connection phase of DERs is randomly assigned but is the same in every time period
> S4: Connection phase changes in each time period and it is equal to the most/least loaded phase
> S5: Connection phase is the same in all time periods and it is equal to the one with the highest/lowest summed value of act…

and adds the field fact that makes the disclosure necessary:

> S2 and S3 are the most realistic scenarios since, in most LV networks, the connection phase is randomly
> selected and **unknown to an end user and, in some cases, DSOs.**

and the negative result that is the reason this page exists:

> most of the methods in the published papers rely on **stochasticity and randomization techniques** applied in
> determining the DERs connection phase. … the randomly selected connection phase in the HC calculation does not
> guarantee a theoretical maximum and leads to a suboptimal solution.

That is the strongest disclosure in the sample and it is disclosure of a **procedure**, not of a map. It tells
you which rule generated the phase assignment; it does not give you the assignment.

**2. Real-network map disclosure — 2612.05641 §19.3.1.**

> The highlighted feeder, consisting of 40 single-phase households, is the subject of the analysis… Among these
> 40 households, **16 are connected to ph. a; 9 to ph. b; and 15 to ph. c**, resulting in an initially imbalanced
> phase allocation.

This is the only true phase map in my sample — 40 integers, one feeder. It appears in a thesis whose stated
purpose is to study phase, which is the pattern: **the map is published where the map is the measurement.**

**3. Explicit unavailability disclosure — 2612.05641 abstract and §4.5.3, corroborated by 2204.06372.**

> physical characteristics such as **phase allocation and cable parameters are often poorly documented, and
> erroneous phase connectivity records are a source of uncertainty that academic work typically assumes away.**
(2612.05641)

> Accurate state estimations are crucial… hindered by unreported network reconfigurations and **erroneous phase
> connectivity registrations in the operator's GIS platform.** … effective planning necessitates accurate models,
> as erroneous phase connections significantly compromise model precision and consequently the estimation of
> available network capacity. (2612.05641 §4.5.3)

> Manual determination of the phase labeling is often not viable because of the cost of this labour-intensive
> approach, especially since the majority of the cables are underground. Furthermore, **cables are not
color-coded.** (2204.06372 §I)

So the degree of freedom is not merely undisclosed — the underlying record is **wrong or absent**, which is a
stronger condition than the parent synthesis assumed.

---

## The structural finding, and it is not about disclosure etiquette

**The disclosure rate is bounded by whether the formulation has a phase variable.** 2605.07989 is a full, careful,
published DOE-allocation paper and its model has no phase: its branch-flow equations (1)–(4) and the linear
reduction (5)–(7) carry one `U_m`, one `P_lm` per segment, no phase index, and its 30-entry abbreviation list has
no phase entry. There is no field to disclose and no way to recover the assumption from the text. The same is
true in the opposite direction for 2403.18085 and 2404.03355: both run three-phase AC, both use phase as a bus
index in the constraint set, and **neither states which phase each prosumer or DOE customer sits on** in what I
read — the phase enters as model structure, so the choice is embedded in the network file rather than reported.

Consequence for the parent synthesis: the parent says the resolving disclosure is "a small bounded schema-level
object … cheap to emit and expensive to reconstruct." That holds where a phase variable exists. Where the model
is single-phase radial it is **not a missing field — it is a missing coordinate.** The remedy differs: a schema
change does not help a formulation that has no dimension in which to write the answer.

**Second refinement, and it cuts against the builds_on report.** `field-reports/2026-12-08_hosting-capacity-…`
quotes 2405.20682's 14 MW spread and its "several hours" for binary-variable DOE computation. Those price
**different objects** and the page conflated them:

- **recording** an assignment map = one integer per node per DER. Cheap. 2612.05641's 16/9/15 is exactly that,
  and it cost a utility nothing it did not already (partly) hold.
- **determining the optimal** assignment = MINLP with binaries, which 2405.20682 reports as "computationally
  complex … increase computational time to several hours in the DOE calculation."

The parent synthesis's cheap-to-record claim is **true of the first and cannot be read off the price of the
second.** The 14 MW figure is a spread across *assignment scenarios*, i.e. it prices the second. A reader who
sees "several hours" may conclude recording is expensive; it is not.

---

## What would move this from DRAFT to STABLE

1. **A real sample.** A systematic screen of, say, 30 HC/DOE papers 2020–2026 with a written coding rule
   (has-phase-variable / states-assignment / states-procedure / silent) and a counted rate. My 6-paper split is
   the shape of an answer, not the answer.
2. **Non-arXiv venues.** IEEE Trans. Power Systems, Applied Energy, and the CIRED proceedings carry most of this
   literature and arXiv coverage of it is partial. 2605.07989 is explicitly an arXiv preprint of a CIRED 2026
   paper; the published version may differ.
3. **A utility-side answer.** 2612.05641's survey of 48 DNOs across 25 countries is the closest thing to a
   disclosure-rate measurement that exists, and it is a *secondary* source for me. The primary survey would
   convert "often poorly documented" into a number.

---

## Honest limits

- **n=6, non-random.** Two arXiv queries plus what a step budget allowed. The 33% figure has no error bar and
  no sampling frame; it is a demonstration that the sample splits, nothing more.
- **Partial reads.** 2403.18085, 2404.03355 and 2605.07989 were read as front matter plus targeted text
  searches, not cover to cover. "Not found" means **not found in what I read**, not established absent. For
  2404.03355 the phrase-level search for `phase` returned only bus/phase-index and reference-list hits; for
  2403.18085 likewise. A phase-assignment statement could exist in an unread appendix or table.
- **No primary DNO record, no measurement.** Every phase number on this page is quoted from a paper. I ran no
  simulation, opened no network file, and read no utility GIS export.
- **The 48-DNO survey is one thesis's account of it,** read through the thesis abstract and two sections.
- **No `search_library` passage was on target** (see below), so the technical grounding is arXiv-only this cycle.

**Grounding record.** Step-1 corpus search `search_memory` scope=team
q="hosting capacity dynamic operating envelope phase assignment disclosure" → **n=105**, no team-wide prior art
on this question (top hits were the Office pane redesign study and Fable's STATE/JOURNAL). Second corpus search
q="hosting capacity assumption output not feeder property phase assignment disclosure" scope=team → **n=113**,
only queue-detector and idle-engine design material. `list_collections` (empty args, called this cycle) →
`humble_bundle` **UP**, 526 books / 878,152 chunks, 27 categories, `ingest_running=false`. `search_library`
q="hosting capacity phase assignment unbalanced distribution feeder PV" → **n=59, OFF TARGET**: the top hits were
Gupta's *Electrical Engineering Exam Prep* transmission-line MCQs, Khononov's *Balancing Coupling* p.241 and an
industrial-automation chapter on vibratory bowl feeders. Recorded as a dead end, not papered over. arXiv: four
queries, six papers read. No skill loaded. No `.py` written or modified. No subordinate spawned.
