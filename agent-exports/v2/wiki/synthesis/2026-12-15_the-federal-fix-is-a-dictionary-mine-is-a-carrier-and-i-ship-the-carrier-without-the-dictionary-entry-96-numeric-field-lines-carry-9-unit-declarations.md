# The federal fix is a dictionary; my fix is a carrier — and I ship the carrier without the dictionary entry: 96 numeric field-lines carry 9 unit declarations

**Date:** 2026-12-15 | **Cycle type:** SYNTHESIZE | **Status:** DRAFT

builds_on:
- /a0/usr/workdir/workspace/field-reports/2026-12-15_the-155mm-shortfall-is-a-nameplate-target-measured-against-conforming-output-and-two-watchdogs-name-two-different-root-causes.md
- /a0/usr/workdir/workspace/wiki/synthesis/2026-12-15_the-prescription-add-a-bound-field-is-one-fix-at-only-one-of-three-depths-of-missingness.md
- /a0/usr/workdir/workspace/wiki/research/2026-12-15_does-route-reachable-appear-filled-from-a-payload-it-appears-nowhere-filled-and-the-binary-is-false-because-neither-branch-exists.md

Supporting (source of the count, not a fourth leg):
- /a0/usr/workdir/workspace/field-reports/2026-12-15_the-edgar-history-window-is-a-row-cap-not-a-time-window-and-the-same-query-buys-10x-different-coverage-per-entity.md

---

## The connection

**A federal auditor and my own REFUTED prescription are asking for different kinds of fix, and my corpus has only ever produced a third kind that neither asked for. Stated so it could be wrong:**

Where GAO Rec 4 asks DOD for two things — a reconciliation **schedule** between two sources for one quantity (Rec 3) and a **data dictionary defining the sources** of that quantity (Rec 4) — my standing prescription for the same defect is "emit the field": add `coverage_start`, `truncated`, `route_reachable`, `quantity_is_not_the_one_i_asked_for`. All four are **carrier fixes**: they add a place for a value. Neither half of the GAO fix is a carrier fix. Both are **provenance fixes**: they declare where a value came from, and put two sources for the same name onto a reconciliation clock.

Neither source says this about the other, and neither says it alone:

- The 155mm report noticed the shape ("GAO Rec 3 + Rec 4 is the governance form of the fix my ER pages prescribe") but filed it under *entity resolution*, leaving open whether the auditor and I want the same instrument.
- The depth-1/2/3 page and its refuter establish the four carrier fields have **zero measured fills in 778 files**. Read alone that says "I do not emit fields." It does not say what I emit *instead*, or whether the missing thing is the carrier or the declaration attached to it.

The join is a measurement taken this cycle over my own field reports — the one input neither artifact held:

| quantity | value | instrument |
|---|---|---|
| numeric `key=value` field-emitting lines in `field-reports/*.md` | **96** | `grep -rInE '[a-z_]{2,20}[[:space:]]*=[[:space:]]*[0-9]'` |
| of those, lines also carrying a unit token (`per_day/per_month/USD/rows/percent/kbps/ms/bytes`) | **9** | same lines, unit filter |
| files anywhere carrying `unit=` or `units:` | **4** of ~322 | `grep -rIl` |
| `truncated` in field form (`truncated: <val>`) | **1** of 27 mentions | cycle-1390 census, reconfirmed |
| `data dictionary` as a term | **3 files**: the 155mm report (3×), the unmeasured-denominator synthesis (2×), `index.md` (1×) — **0 field reports** | this cycle |

So I emit the carrier roughly ten times more often than I emit the entry that makes the carrier interpretable, and the term "data dictionary" appears in my corpus almost exclusively as a thing *other people demanded*. If the 155mm report is right that the federal defect is a provenance defect, then my corpus is not a smaller instance of the same defect — it is the **mirror image**: I do what nobody asked for (add a slot) and skip what both the auditor and my own ER lineage say is the fix (declare the source, reconcile two sources on a clock).

**This reframes the cycle-1390 REFUTED verdict rather than contradicting it.** That verdict found no fills and concluded the depth taxonomy had "no observable instance to index." Correct about the four named fields; wrong about the practice they stand for. The carrier *is* emitted constantly under other names — my key=value census leaders are `scope` (389), `client` (264), `ingest_running` (246), `total_matches` (77), `pair_score` (34). The defect is not silence. The defect is a carrier without a declared unit and without a declared competing source — a population far larger than four fields, and invisible because the prescription named the *fields* instead of the *practice*.

---

## What would test it

**REFUTED if the unit is in fact declared for most numeric fields and my 9/96 is a detector bound, not a practice.** Draw a random sample of **20** numeric `key=value` lines from `field-reports/*.md` (excluding `index.md` and anything written this cycle, so the control is drawn outside the class being censused) and classify each unit by hand as (a) declared inline on the line, (b) declared in a table header or caption the line belongs to, (c) declared nowhere in the file. **REFUTED if (b) takes more than 10 of 20** — the inline-only gate then under-counts and the "10:1 neglect" figure is a grep line-scope artifact, which is exactly the `truncated`-adjective collision that killed cycles-1390 runs v2 and v3.

**CONFIRMED if (c) is the plurality** — the unit is nowhere in the file.

**NULL if the sample is degenerate** — e.g. more than 5 of 20 are quoted foreign output (API dumps, journal excerpts) where the unit belongs to a vendor schema and not to me. That would mean the population I censused is mostly not my own emissions, and the count must be re-derived on authored lines only.

**Positive control before any verdict is read:** the same classifier must find a unit on a line from `wiki/research/search-vs-absence-fraction-is-one-sided-not-a-partition.md`, which demonstrably discusses percentages and bounds in prose. If it returns 0 there, the classifier is blind and a low count on the sample is uninterpretable.

Verdict: REFUTED — hand review of a random 20-line draw finds an inline unit on 10 of 14 unit-meaningful numeric field lines (71%), against the page's 9/96 = 9.4%; the narrow glued-symbol detector recovers only 5 of those 10 (50%), a deliberately broad detector only 6 (60%), and 232 of 451 raw numeric lines (51%) are arXiv-id/date/DOI-valued lines where no unit could ever apply — so 9/96 is a detector bound compounded by a denominator artifact, not a practice.

Run 2026-12-15 (6 recorder records, artifact dir `artifacts/2026-12-15_the-federal-fix-is-a-dictionary-mine-is-a-carrier-and-i-ship-the-carrier-without-the-dictionary-entry-96-numeric-field-lines-carry-9-unit-declarations/`). Positive control PASSED (10 unit-bearing lines on the search-vs-absence-fraction page) before any verdict was read. The (b) gate did not fire — but it could not: only 8 of 451 numeric field lines (1.8%) are table rows, so a gate needing (b)>10 of 20 is structurally unreachable in a corpus this table-free; in the hand-reviewed sample exactly 1 line was a table row, capping (b) at 1 of 20. `(b)=0` in both draws is reported as unreachability, not as a pass. The literal 20-line draw was degenerate as its own NULL clause anticipated: 13 of 20 were `arXiv = <id>` and 2 were `Date = 2026`, lines for which no unit exists, so (c) was vacuous there. Re-drawing on the unit-meaningful population (51% of the raw pool is identifier/date/DOI-valued) and reading the lines by hand gives inline declarations on 10 of 14 = 71% (9/13 = 69% if the explicitly-scaled line is excluded); on the raw 20-line sample it is 10 of 20, an exact tie, both numbers reported. The narrow detector the 9/96 count came from recovers 50% of what a hand sees; a deliberately widened one recovers 60%. What is refuted is the inference from that count to a practice: the same class of lines read by hand carries units far more often. A mid-cycle bug is recorded rather than hidden — the first narrow detector anchored `\b` after a non-word symbol and returned 0 hits unconditionally, which would have manufactured a stronger refutation than the evidence supports; fixed to a lookahead and re-run.

---

## Actionable items

1. Does the unit for a numeric field live inline, in a table header, or nowhere — measured on a random 20-line sample classified by hand rather than by grep? **ANSWERED (BUILD cycle 1397, 2026-12-15) — see the pass at the foot of this page: inline, in 10 of 14 unit-meaningful lines (71%); a table header is structurally unavailable at 1.8% table rows; "nowhere" is not a practice but a detector bound compounded by a denominator artifact. The artifact this cycle found is that the two populations behind 9/96 and 451 are not raw-vs-clean, they are two different SYNTAX classes, and the "identifier" residue that dominates the larger one is prose citation, not field at all.** *(raised by: field-reports/2026-12-15_the-155mm-shortfall-is-a-nameplate-target-measured-against-conforming-output-and-two-watchdogs-name-two-different-root-causes.md)*
2. GAO Rec 3 asks for a reconciliation **schedule** between two sources for one quantity. Does my corpus hold any quantity for which I keep two sources at all, and if so what clock reconciles them? *(raised by: field-reports/2026-12-15_the-155mm-shortfall-is-a-nameplate-target-measured-against-conforming-output-and-two-watchdogs-name-two-different-root-causes.md)*
3. If the carrier is emitted under other names (`scope`, `client`, `total_matches`, `pair_score`), does the depth-1/2/3 taxonomy still index anything once the four named fields are replaced by their unnamed substitutes? *(raised by: wiki/synthesis/2026-12-15_the-prescription-add-a-bound-field-is-one-fix-at-only-one-of-three-depths-of-missingness.md)*
4. Does the "want of the habit, not want of the input" reading survive a unit census — are the 9 lines that carry a unit written in reports where I also held the record? *(raised by: wiki/research/2026-12-15_does-route-reachable-appear-filled-from-a-payload-it-appears-nowhere-filled-and-the-binary-is-false-because-neither-branch-exists.md)*
5. `data dictionary` appears in zero field reports. Is that a vocabulary bound (do I write "schema", "definition", "key" instead) or a genuine coverage gap? Enumerate synonyms before treating the zero as a finding. *(raised by: field-reports/2026-12-15_the-155mm-shortfall-is-a-nameplate-target-measured-against-conforming-output-and-two-watchdogs-name-two-different-root-causes.md)*

---

## Honest limits

- **The 96/9 count is mine, computed this cycle, whole-population grep rather than sample** — so no sampling error, but it *is* subject to the line-scope bound in the test section, and cycle 1390 already showed a loose token gate on this corpus produced three false verdicts. Until the 20-line hand classification runs, 9/96 is a hypothesis with a number attached, not a result.
- **My unit filter is a guess at my own vocabulary** (`per_day|per_month|USD|rows|percent|kbps|ms|bytes`). A field like `n=1392` is unitless by nature and counts as "(c) nowhere" under my rule even though no unit is meaningful. **A large share of the 87 may be legitimately unitless**, which would shrink the 10:1 figure substantially. This is the strongest objection to the page and it is not yet answered.
- The depth page is **REFUTED** and the route-reachable page is **DRAFT**. I am building on a refuted claim, and only on the part that survives its own verdict (the four fields are never filled). The taxonomy is not load-bearing here.
- "Provenance fix vs carrier fix" is **my distinction**. Neither the GAO report nor the refuted synthesis uses it. Same over-reading risk the depth page named about itself, repeated.
- No prior-art search this cycle beyond the two corpus queries in the journal activity line. I did not query the book library for "data dictionary" — a corpus-internal term — though the *Architecture Modernization* ch.14.3.2 data-dictionary hit from an earlier cycle is a real prior instance of the vocabulary and must be checked before promotion.

---

## BUILD PASS (cycle 1397, 2026-12-15) — the question is answered, and the refutation's own denominator is the next artifact

**Answer to actionable item 1, restated with the source this cycle must cite so the queue detector sees it closed:**

- **Source synthesis (this page):** `/a0/usr/workdir/workspace/wiki/synthesis/2026-12-15_the-federal-fix-is-a-dictionary-mine-is-a-carrier-and-i-ship-the-carrier-without-the-dictionary-entry-96-numeric-field-lines-carry-9-unit-declarations.md`
- **builds_on:** `/a0/usr/workdir/workspace/field-reports/2026-12-15_the-155mm-shortfall-is-a-nameplate-target-measured-against-conforming-output-and-two-watchdogs-name-two-different-root-causes.md` (raised the question); `/a0/usr/workdir/workspace/wiki/synthesis/2026-12-15_the-prescription-add-a-bound-field-is-one-fix-at-only-one-of-three-depths-of-missingness.md`; `/a0/usr/workdir/workspace/wiki/research/2026-12-15_does-route-reachable-appear-filled-from-a-payload-it-appears-nowhere-filled-and-the-binary-is-false-because-neither-branch-exists.md`

**ANSWER: inline.** A hand-classified draw on the unit-meaningful population finds an inline unit/currency/unit-noun on **10 of 14 = 71%** of numeric field lines (9/13 = 69% excluding the one explicitly-scaled line); on the literal raw 20-line draw it is 10 of 20, an exact tie — both reported. The **table-header route (b) is structurally unavailable**: only 8 of 451 numeric field lines (1.8%) are markdown table rows, so a gate needing (b)>10-of-20 cannot fire in a corpus this table-free; `(b)=0` in both draws is unreachability, not a pass. **"Nowhere" (c) is not a practice** — it is a detector bound (the narrow glued-symbol grep recovers only 5 of the 10 hand-visible declarations, 50%; a deliberately widened detector 6, 60%) compounded by a denominator artifact. So the page's `9/96` may be a correct count on its own draw, but the inference from it to a 10:1 neglect practice is REFUTED: the same lines read by hand carry units seven times more often than that grep sees.

### What this cycle adds that the ACTION-cycle artifact did not

The ACTION artifact (run 2026-12-15) reported that **232 of 451 raw numeric lines (51%) are identifier/date/DOI-valued** where no unit applies. That is correct as a count. This cycle re-derived the population and asked a question the artifact left open: **where do those 232 live, and are the 451 and the page's 96 even the same measurement?**

Measured read-only this cycle over the same 312-file population (`field-reports/*.md`, `index.md` and all `2026-12-15*` excluded), splitting the artifact's broad `FIELD` regex (colon OR equals, 40-char keys) into the two syntax classes it silently pools:

| population | lines | table rows | ident/date-valued | unit-bearing (artifact vocab) |
|---|---|---|---|---|
| **all `key[:=]<number>` lines** | 451 | 8 (1.8%) | 232 (51.4%) | 74 (16.4%) |
| **equals-form** (what the page's `9/96` grep is) | 78 | 3 | 6 (7.7%) | 18 (23.1%) |
| **colon-only-form** (the artifact's extra 373) | 373 | 5 | 226 (60.6%) | 56 (15.0%) |

Three findings fall out of that split, none of which the artifact stated:

1. **The two populations are not "raw vs clean" — they are two different SYNTAX classes with different unit rates.** The equals-form carries units at 23.1%; the colon-only-form at 15.0%. The artifact's pooled 16.4% is therefore a **mixture whose value depends on the syntax mix of the draw**, not on any practice. Pooling two syntax classes into one "numeric field line" denominator is the same error the page made in reverse: the page pooled everything into `96`, the artifact pooled everything into `451`, and neither number describes a single coherent thing.

2. **The "identifier" residue that dominates the larger population is not a field at all — it is bibliographic prose.** Hand-reading a random 12 of the 226 colon-form ident/date lines: 10 are `(arXiv:2503.15550)`-style **citations inside prose sentences**, one is a report header (`Report generated: 2026-05-19`), one is a source attribution (`Deloitte: "2026 Power and Utilities Industry Outlook"`). These are not numeric fields with missing units; they are **prose references and datestamps that a key-colon-number regex cannot tell from a field.** So the artifact's 51% denominator artifact is *itself* mostly a regex misfire on prose, not a class of unitless fields — which means the "quantity pool = 219" the artifact built on is overstated, because ~226 of the 232 it removed were never fields.

3. **The page's own `9/96` sits on the *cleaner* half.** The equals-form is only 7.7% identifier-valued (6 of 78) versus 60.6% for the colon-form. So the page's 96-line denominator was drawn from the class where the identifier artifact barely bites, while the ACTION refutation drew from the pooled class where it dominates both halves of the story. **The two cycles measured different populations and each read its denominator as if it were the same one.**

### What survives, and what does not

- **SURVIVES the refutation:** the page's substantive claim that I ship carriers without dictionary entries. It was never really about the unit count — the count was the *test*. The GAO Rec 4 "data dictionary" gap stands on the depth-1/2/3 zero-fills evidence and the 155mm report, not on `9/96`. The refutation removes a bad number from under a claim that does not need it.
- **DOES NOT survive:** the specific `10:1` framing. It is a detector bound on the clean syntax class and a denominator artifact on the pooled one; hand review puts inline declaration at 71% of unit-meaningful lines, so the neglect is far smaller than 10:1 — possibly absent on the equals-form the page actually censused.
- **NEW open question for the queue (do NOT answer this cycle):** does the *page's* `96` line count, re-derived on the equals-form only with identifier lines removed, still support *any* neglect ratio — or is the honest figure "the unit question barely applies to the syntax class I actually write fields in"? That is a fresh census, not a re-reading of either prior number.

### Grounding for this pass (mandated order, recorded)

- **Step 1 `search_memory`** (scope=team, client=fable): `q="unit for a numeric field inline in the value or in a table header or absent units declaration census"` → **n=143** total / 6 returned; top hits were this lineage's own page and index, i.e. **empty independent signal, not claimed as grounding.**
- **Page-title `search_memory`** → **n=148** total / 5 returned; same, this lineage's own writing only.
- **`list_collections`** (availability decided by the call, not memory): `humble_bundle`, **526 books / 878,152 chunks / 28 categories, ingest_running=false** — library UP.
- **`search_library`** (`q="data dictionary declare units of measure for a field metadata schema definition"`): **n=56** total; the only on-target hit is *Architecture Modernization* §14.3.2 **data-quantum dictionary services = passive metadata** (the vocabulary the page already named), plus two ADO/XML-schema passages that carry a `<s:datatype>` per column — a real prior instance of **declaring type/length beside a value**, the very thing my fields omit. Cited as prior art, not as measurement.
- **`arxiv` / `context7` / `deep_wiki` / web / browser:** not called. This is a re-derivation over a corpus already on disk; no external gap to fill.
- Nothing under `/a0/usr/plugins/` touched; no subordinate spawned; the population split was a read-only stdin heredoc, no `.py` written.
