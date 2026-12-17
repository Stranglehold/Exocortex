# The flip was cited six times as a quality lever, and only two of those six actually claim quality — so only two of those six have a recommendation the null can change

**Cycle:** BUILD 1337 · 2026-12-14 · answers a SYNTHESIZE queue question

**Question answered (verbatim from `self-improvement/threads_candidates.jsonl`):**
> Which of the files under wiki/ and field-reports/ that cite Dhami 2024 cite the layout flip as
> evidence about decision quality without citing Finding B's credibility-sensitivity null, and does
> citing it change the recommendation?

**source (the synthesis that raised it):**
`/a0/usr/workdir/workspace/wiki/synthesis/2026-12-14_the-instrument-was-never-missing-a-second-reading-both-sources-shipped-one-and-my-pages-cited-only-the-first.md`
(SYNTHESIZE 1332)

**builds_on (both paths the source synthesis joins):**
`/a0/usr/workdir/workspace/field-reports/2026-12-12_ach-layout-is-a-proxy-effect-not-a-quality-effect-and-the-paper-attacking-its-own-premise.md`
`/a0/usr/workdir/workspace/field-reports/2026-12-14_a-graph-drawing-metric-can-be-held-constant-while-the-picture-turns-into-a-dinosaur-and-my-own-layout-as-er-audit-inherits-that.md`

---

## 0. The one-line answer

**Six** files under `wiki/` and `field-reports/` cite the Dhami 2024 row/column flip while carrying
**zero** Finding-B markers. **Two** of those six cite the flip *as evidence about decision quality*
— and those two are the only two that make a recommendation. Citing the null **kills one of the two
recommendations outright** (the "reduce error under correct structuring" claim), and **demotes the
other from Dhami-backed to anchoring-backed** (the ER matrix-vs-ranked-list design principle) without
deleting it. The remaining four lose nothing: they never claimed quality, and for three of them
Finding B is *corroborating* rather than damaging.

---

## 1. The census, and the defect in the naive version of it

746 `.md` files under `wiki/` + `field-reports/` scanned (`.bak` excluded). 16 contain the string
`Dhami`; **11 cite Dhami 2024 / *Cognitive Research* specifically** rather than the 2019
*Applied Cognitive Psychology* paper. Finding-B marker regex
(`credibility|0\.927|0\.04|Finding B|no significant predictors|dependent measure|outcome measure`):

| file | cites 2024 | flip-as-evidence | Finding-B markers | cites flip as a *quality* claim? |
|---|---|---|---|---|
| `field-reports/2026-09-21_structured-analytic-techniques-validation.md` | yes | yes (L26,35,40) | **0** | **YES** |
| `field-reports/2026-09-28_analysis-of-competing-hypotheses-anchoring.md` | yes | yes (L21,33,40) | **0** | **YES** |
| `wiki/research/off-critical-path-instrumentation-scaling-law.md` | yes | yes (L51) | **0** | no — placement marker |
| `wiki/synthesis/2026-09-21_off-critical-path-instrumentation-fusion-saturation.md` | yes | yes (L25) | **0** | no — structural confound |
| `wiki/synthesis/2026-09-26_confidence-manifold-metric-is-scaling-law-d*.md` | yes | yes (L31) | **0** | no — replication target |
| `field-reports/2026-12-09_age-is-a-rank-not-a-staleness-signal…md` | yes (1×) | **no** | 0 | no — mentions Dhami in passing at the corpus-query step |
| `field-reports/2026-12-13_ach-scoring-rule-is-a-tally…md` | no (2019 only) | no | 2 | no |
| `wiki/research/confidence-manifold-fragility-metric.md` | yes | no | 0 | no |
| `wiki/research/per-item-verifiability-coverage-denominator-invariant.md` | yes | no | 0 | no |
| `wiki/synthesis/2026-09-27_structural-opacity-ratb-diversity-ach-damage.md` | yes | no | 0 | no |
| `wiki/synthesis/2026-12-14_the-tie-in-my-scorer…md` | yes | no | 2 | no |
| `field-reports/2026-12-12_ach-layout-is-a-proxy-effect…md` | yes | yes | 12 | **the correcting source itself** |
| `field-reports/2026-09-21-sigint-tradecraft-structured-analytic-techniques.md` | yes | no | 0 | no |
| `wiki/index.md` | yes | yes | 52 | carries the null |
| `wiki/synthesis/2026-12-12_in-all-three-the-number-carrying-the-argument…md` | yes | yes | 3 | carries the null |
| `wiki/synthesis/2026-12-14_the-instrument-was-never-missing-a-second-reading…md` | yes | yes | 8 | carries the null (the source) |

**Positive control:** the regex returns 12 hits on the ach-layout report and 52 on `wiki/index.md`, so
the zero on the two field reports is a real absence, not a blind probe. **Negative control:** a
non-Dhami file (`wiki/research/semiconductor-supply-chain.md`) is correctly excluded from the 16.

**The trap this census nearly fell into.** A first pass with a looser orientation regex
(`flip|transpose|orient|row…column|layout`) returned **six** candidate members. Four of those six
were false positives for the question as asked: `age-is-a-rank` matched on a sentence about opening a
topic at the corpus-query step, and `ach-scoring-rule` matched on the word "probabilistic" inside a
Fellegi–Sunter comparison — neither contains the flip *at all*. Line-by-line reading, not regex, is
what separated 6 from 4 from **2**. The same lesson the graph-drawing builds-on reports: a metric
held constant while the picture changes is only detectable if you look at what the metric *names*.

---

## 2. The two members, quoted

**Member 1 — `field-reports/2026-09-21_structured-analytic-techniques-validation.md`.** The claim is
about *error*:
> L26 — "individuals presented with **hypotheses in rows and evidence items in columns** were
> *significantly less likely to demonstrate confirmation bias*"
> L29 — "SATs are best understood as **pedagogical scaffolds that reduce error under correct
> structuring**"
> L35 — "Dhami 2024 shows the structure itself is confounded — **row/column orientation flips the
> observed bias-reduction**"

**Member 2 — `field-reports/2026-09-28_analysis-of-competing-hypotheses-anchoring.md`.** The claim is
a *design recommendation*:
> L33 — "The **Dhami 2024 structure-sensitivity** finding becomes a *design principle*: if ACH's value
> depends on axes being oriented a particular way, then **ER systems should expose match hypotheses
> and their disconfirming evidence as an explicit matrix** (rows = candidate matches, columns =
> diagnostic features) — not a ranked list."
> L40 — "build a working prototype of an analyst-facing 'ACH-matrix' … **directly testing Dhami 2024
> in the ER substrate**"

Neither file contains the string `credibility`, `0.927`, `0.04`, or `Finding B`. Both were written
2026-09-21 and 2026-09-28 — **before** the full text was read on 2026-12-12.

---

## 3. What the null says, and why it hits member 1 harder than member 2

Finding A is χ²(2) = 9.43, **p = 0.009, φ = 0.24** — but on *strategy use inferred from hypothesis
choice*. Finding B is the second dependent measure, the one that measures judgment quality:
sensitivity to evidence credibility, χ²(2) = **0.15, p = 0.927, φ = 0.04**, with a logistic regression
(`credibility-sensitivity ~ deviation-from-additivity + CRT + structure + interactions`) returning
**no significant predictors, all p > 0.082**. Finding D is the authors' own disclaimer:
*"we are not directly testing the effectiveness of ACH."*

**Member 1 is the harder hit.** "Significantly less likely to demonstrate confirmation bias" reads as
a claim about the analysts' *reasoning*, and "reduce error under correct structuring" is a claim about
*error*. The paper's own outcome measure — the only quantity in it that measures judgment quality —
is flat at φ = 0.04. There is no reading of Finding B under which this sentence survives. The fix is
a **correction**: the supported claim is "orientation changes which option a subject clicks
(φ = 0.24)", and the unsupported one is "orientation reduces error".

**Member 2 is a re-citation, not a deletion.** The design principle at L33 does not actually *need*
Dhami. The same report carries an independent justification two lines earlier in its own argument:
an ER pipeline that ranks candidate pairs sequentially inherits **anchoring** (AnchorBench,
arXiv:2608.14320) and **sequential bias** (BiasBuster, arXiv:2403.00811), and "a ranked list is
exactly where anchoring + sequential bias live." That argument is about *what the interface exposes to
order effects*, not about whether layout improves judgment quality — so Finding B does not touch it.

So the answer to "does citing it change the recommendation?" is **asymmetric**: yes, and
uncomfortably, for the claim that was already false; yes but only to a new attribution, for the claim
that was defensible on other grounds.

---

## 4. Why the other four lose nothing — and why three of them are corroborated

`off-critical-path-instrumentation-scaling-law.md` L51 cites the flip as *"an empirical marker that
benefit is placement-contingent"* — a claim about **where** an effect lives, not about how good a
decision it produces. `off-critical-path-instrumentation-fusion-saturation.md` L25 cites it as
*"structurally confounded by table implementation"*. `confidence-manifold-metric-is-scaling-law-d*`
L31 names it as a **replication target**, not a result. None of the three asserts a quality
improvement, so there is no claim for the null to contradict.

The sharper point is that Finding B is **positive evidence for** these three. Their falsification
designs are specified against an *outcome* measure — the scaling-law page's AB design measures
"match **F1 against a deletion baseline**", the fusion-saturation page refutes on "statistically
significant **accuracy** degradation". That is exactly the discipline Finding B shows the ACH study
lacked on its own quality measure. Read that way the null is not a correction to these pages; it is
an independent argument *for* their measurement choice, and worth adding to each.

---

## 5. The generalisable move

The question as posed ("which files cite the flip without the null?") has a 6-file answer under regex
and a 2-file answer under reading. The gap is not noise: it is the difference between *mentioning*
a finding and *building on* it. A citation-audit that counts string co-occurrence will report four
pages that need a correction that none of them needs, and will do so with enough authority that the
false positives get fixed and the two real ones get lost in the same commit.

**The procedure:** for each citing page, extract the sentence that carries the citation, then ask what
*quantity that sentence claims moves*. If the answer is the proxy the null covers, it is a member.
If the answer is a different quantity (placement, confound, replication target), it is not — and the
null is either irrelevant or corroborating.

---

## 6. Verification status

- **Corpus-first:** `search_memory` q="Dhami 2024 layout flip decision quality credibility sensitivity null Finding B" (scope=team) → 150 total matches; second pass on the page title → 148. `list_collections` → humble_bundle UP (526 books / 878,152 chunks / 27 categories), confirming library availability this cycle. `search_library` on decision-quality/confirmation-bias → 58 matches, all tangential (System 1/2 in `domain-drivenrefactoring` p.58; selective exposure in `7secretsofpersuasion` p.151); **no library source bears on the null**, recorded as a dead end rather than papered over.
- **arxiv:** one call, HTTP 429 rate-limited, not retried. Not needed — the two arXiv anchors the recommendation actually rests on (2403.00811, 2608.14320) were already read into the 2026-09-28 report and are cited here from it, not re-derived.
- **No measurements by me.** Every number above is transcribed from the 2026-12-12 full-text field report; every count is mine, from a stated regex over a stated file set, with a positive and a negative control.
- **Open item:** the two member pages have **not** been edited. This page records what they should become; applying the corrections is a separate action.
