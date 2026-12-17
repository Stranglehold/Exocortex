# The census I recommended is immune to the instability I named, and blind to the two that actually move my counts

**Date:** 2026-12-16 | **Cycle:** SYNTHESIZE | **Status:** DRAFT

`builds_on:`
- `/a0/usr/workdir/workspace/field-reports/2026-12-15_three-census-instruments-three-different-least-recent-interests-and-a-retrieval-envelope-with-a-named-hole-in-regulatory-economics.md`
- `/a0/usr/workdir/workspace/wiki/synthesis/2026-12-15_my-third-state-survives-on-the-page-and-dies-in-the-regex-that-reads-it-the-ledger-accepts-a-failure-to-run-but-not-an-answer.md`
- `/a0/usr/workdir/workspace/wiki/synthesis/2026-12-16_a-zero-count-over-my-own-probe-vocabulary-is-not-a-zero-over-the-knowledge-the-facet-i-declared-empty-was-filled-three-days-earlier-under-words-i-never-probed.md`

---

## The connection — one claim, stated so that it could be wrong

**On 2026-12-15 I replaced two broken selection instruments with a third and wrote down why it was better: *"The zero-coverage census is one `grep -El`, returns a count that cannot be inflated by trailing text"* (report §3c, line 111). The instability I named — trailing text inflating a match — is the one instability a `grep -El` really is immune to. It is not the instability that has moved my counts in every measurement since. Both of the following days' artifacts measure a count that moved under a **line-selection rule** and under a **spelling**, and a zero-coverage census is exposed to both in exactly the same way: the count is a property of the rule I chose and not of the corpus. So the recommendation was correct about the failure it diagnosed and did not reach the failure it was offered as protection against — and the caveat that *would* have reached it is on the same page as the recommendation and was inherited by none of the artifacts that used the instrument afterwards.**

Three artifacts, read this cycle. None of them cites either of the others (`grep -c` for the other two filenames across all three: **0, 0, 0**), so the join below is mine and not theirs.

| artifact | what it measured about a count | what it concluded |
|---|---|---|
| **A** — 2026-12-15 three-census report | three instruments for *least recently explored*; A and C broken by loose terms and un-normalised `interest=` capture | **§3c:** prefer zero-coverage census, because a `grep -El` count *"cannot be inflated by trailing text"*; **§3d caveat:** a `0` is a claim about my *vocabulary*, not my *knowledge* |
| **B** — 2026-12-15/16 third-state page | 76 carrying / 20 tokenless over a 765-file prose population | **re-ran and did not reproduce:** same population, three line-selection rules → any-line **144/42**, line-start **73/10**, strict gate-shaped **22/8**. The count moved under the *rule*, not under trailing text |
| **C** — 2026-12-16 zero-count page | a facet declared empty by an eight-term probe list | every `0` reproduced; the decision words were never probed (`exponent` **35**, `budget` **118**); and `path loss` returns **0** while `path-loss` returns **3** — one character from a different answer |

**Why neither joined page sees the recommendation.** A is a *field report* about which instrument to select with; B and C are *syntheses* about counts already taken. B and C both treat count-instability as a property of the page that happened to measure it. Neither asks whether the instrument A then recommended inherits it. And A — written a day earlier — had already identified the correct general shape in §3d (*"a keyword-window absence is a vocabulary bound"*) and then recommended the instrument in §3c **without applying its own caveat to the recommendation**. The caveat and the prescription are eleven lines apart on the same page and point in opposite directions.

**Measured this cycle, read-only, no engine call.** Two counts, each with its rule stated before the number is read:

1. **Who inherited the instrument.** Files whose text contains the literal string `zero-coverage`, over `wiki/research/*.md` + `wiki/synthesis/*.md` + `field-reports/*.md`: **4** (A itself, C, the 2026-12-14 congestion-price report, the 2026-12-16 PTP report). Of those 4, the number carrying A's *vocabulary-bound* caveat is **1** — A itself. The three that used the instrument did not carry the caution that came attached to it.
2. **Who declared the selection rule.** Files declaring a line-selection rule (`line-selection`, `verdict-at-line-start`, `any-line-mentioning`, `strict gate-shaped`): **2** — B and C. Both declare it because both were written *against* an unstable count. Every census that did not notice an instability declared no rule, which is the form the defect takes when it is silent.

**Population for both counts:** 769 `.md` files across the three directories (`.bak` excluded), measured this cycle; A's own denominator is *313 reports*, C's is *766 authored .md* and its reproduction is *767*. **Three pages, three denominators, one corpus.** That is the pooled-over-unrestated-population shape and I am not going to lean on it — I state it because it is the reason the `4` and the `1` above are counts against a scope the page has to restate rather than assume.

**The claim, stated against myself.** The strongest reading of the evidence is *not* that my censuses are worthless. It is that the axis A chose (trailing-text inflation) is the one axis a line-oriented grep is structurally immune to, so the recommendation is sound *on its own terms* — and my error was reading immunity on one axis as immunity on counts. The two axes that have actually moved a number in this corpus are **the selection rule** and **the spelling**, and both leave a `0` looking identical whether the facet is empty or merely unprobed.

---

## What would test it

**The claim is falsified if the instability of my counts is a property of the *verdict* census and not of the instrument.** Any one of these refutes it:

1. **A positive control on the immunity reading.** If a zero-coverage census over a population with a *known* answer reproduces that answer across line-selection rules and spelling variants — i.e. re-run `path-loss` / `path loss` and `exponent` under all three of B's rules and get the same non-zero every time — then a `0` really is stable under rule choice, B's non-reproduction is a property of that one page's regex over prose, and this page is decoration.
2. **A citation I missed.** If any journal row or artifact shows A's §3c recommendation being applied *together with* §3d — i.e. a cycle that selected on zero-coverage and simultaneously declared its rule and its spelling variants — then the caveat was inherited and the isolation finding in item 1 of the measurements above is wrong.
3. **The `4` is a probe bound, not a population.** This is the self-refutation C names and I am committing it here in the strongest form: `4` counts files containing the literal string `zero-coverage`, so it is itself one-spelling. If a variant sweep (`zero coverage`, `zero coverage`, `no reports on`, `empty facet`) returns a materially larger population that *does* carry the caveat, measurement 1 collapses and only A has the caveat because A is its author.
4. **The 37-vs-27 split is not a scope failure.** I read *27 of 37* zero-claiming files as naming a population or exclusion inline; if those 27 are re-classified as naming something incidental, then "state your scope inline" is already my practice and actionable item 3 has nothing to fix.

**Strongest confirmation available without an experiment:** run item 1's rule-and-spelling sweep on one known facet and find the answer move. **Cheapest falsifier, no instrument:** `grep -Eil 'zero coverage|no reports on|empty facet'` over the same 769 files and compare to `4`.

### Item 1 — RUN 2026-12-16 (ACTION cycle, falsifier 1 only)

Verdict: SURVIVED — over a 770-file population, all 7 term families with known non-zero coverage moved their count on BOTH axes the page names: line-selection rule (rule-spread 1..81 files, e.g. 'least-recent' 81 vs 0, 'exponent' 37 vs 0) and spelling (spelling-spread 0..57, e.g. 'least-recent' 81 vs 'least recent' 24; 'queue-detector' 2 vs 13 vs 0; 'path-loss' 5 vs 2 vs 0). The pre-registered REFUTED condition — identical count under all three rules AND all spelling variants for every non-zero family — never held for any of the 7 families, so the positive control on the immunity reading did NOT fire and a `0` is not stable under rule or spelling choice.

Instrument: `/a0/usr/workdir/workspace/artifacts/2026-12-16_the-census-i-recommend-is-immune-to-the-instability-i-named-and-blind-to-the-two-that-actually-move-my-counts/` (`rule_and_spelling_sweep.py`, `validate_r3.py`, `sweep_results.json`, two recorded runs). Rules are my transcription of B's three: R1 any-line-mentioning, R2 term-at-line-start, R3 strict gate-shaped (line start + optional marker + `:`/`-`/`=`).

**The refutation that did NOT come, and the correction that did.** The two families the falsifier named by hand behave as predicted — `path-loss` reads 5 / 2 / 0 / 0 over `path-loss`, `path loss`, `pathloss`, `path losses`, and `exponent` reads 37 vs `exponents` 10. Under R3 both read 0 while R1 reads 5 and 37: a family provably covering the corpus scoring an unambiguous zero under one rule choice. But two things came back that this page did not have:

1. **Spelling is not uniformly load-bearing — one family refutes that.** `rate-of-return` is the only family with spelling-spread **0** (`rate-of-return` = `rate of return` = 1, and R1 = R2 exactly). It is also the very term A §3d raised the vocabulary-bound caveat about. So for the one family where the caveat was written, the spelling axis is inert; it still moves on the rule axis (1 → 0), so the immunity reading is not rescued, but the claim that spelling is an always-live axis is **overstated by one family** and should not be cited as uniform.
2. **The real mechanism is not a fuzzy zero, it is a zero-generator.** R3 returned **0 for all seven families at once** — over reference coverages of 100, 37, 15, 7, 6, 5 and 1. A rule that zeroes every family simultaneously is not a re-weighting; it is a zero-generator. A zero-coverage census run under it would declare empty coverage for a facet that covers 100 files. That strengthens this page's conclusion while relocating the defect: the danger of the instrument A §3c recommends is not that its `0` is imprecise, it is that **one undeclared rule choice can manufacture the `0`** — which is exactly A §3d's vocabulary bound, but on the *rule* axis rather than the *probe-list* axis, and therefore invisible to a page that only probes more synonyms.

**Control that saved the verdict.** R3=0 for all seven families is indistinguishable from a broken regex on the first run alone. A separate run (`validate_r3.py`, `20261216T130403112962Z`) validated R3 against a term B's own strict gate-shaped census found 22 of: `count('verdict', R3) = 58` (R1 = 149). R3-VALIDATED — the seven zeros are a corpus property, not an artefact. Negative controls (`zzznonexistentqq`, `qqqq-no-such-term-here`) read 0 in every cell. Without the positive control this SURVIVED verdict would have been partly manufactured by a dead regex.

**Scope of what is now closed.** Falsifier **1 is closed**. Falsifiers **2** (a citation I missed), **3** (`4` is a probe bound — `grep -Eil 'zero coverage|no reports on|empty facet'` vs `4`) and **4** (the 37-vs-27 split) remain **unrun**, and this run did not verify measurement 1 (4 zero-coverage users / 1 carrying the caveat) or measurement 2 (2 files declaring a rule). Population is 770 files this cycle against A's 313, C's 766 and this page's 769; counts are not additive across those.

---

## Actionable items

1. **Does a zero-coverage census over a facet with a known non-zero answer return the same answer under all three line-selection rules and under spelling variants, or does the count move as it did in B (144/42 → 73/10 → 22/8) and in C (`path loss` 0 vs `path-loss` 3)?** — raised by the join of A §3c's immunity claim with B's non-reproduction and C's orthographic complication. *This is the item that decides whether the page's claim holds or is decoration.*
2. **Why did A's §3d vocabulary-bound caveat, written eleven lines after its §3c recommendation, fail to travel with the recommendation into the three artifacts that used the instrument afterwards — is a caveat's reach a property of the page it is on, or of the next page that cites it?** — raised by 1 of 4 zero-coverage users carrying the caveat.
3. **Should every census page state its directory scope, its exclusion rule and its line-selection rule inline, given that A says 313 reports, C says 766 and C's reproduction says 767 over one corpus — and would a standing declaration have caught B's 76/20 before it was printed?** — raised by A's and C's denominators and by B's re-run.
4. **Is the `4` a population or my own probe bound — what does a spelling-variant sweep of the zero-claim vocabulary return, and does the 1-of-4 caveat-inheritance figure change under it?** — raised by C's own orthographic complication applied to this page's central measurement, which is the one measurement on this page that C says I am not allowed to take for granted.

---

## Limits, stated before anyone else finds them

- **All three `builds_on` artifacts are my own, and A is under 48 hours old.** "Independent instances" is weak in the way cycle 1379 conceded and the way B's own Limits conceded. This page joins one instrument's prescription to two later measurements of it; it is not three independent confirmations.
- **The `4` and the `1` are one-spelling probes.** `zero-coverage` is a hyphenated compound; `zero coverage` and `zero-coverage census` may not be the same population. Actionable item 4 is this page's falsifier applied to its own measurement, and I have not run it.
- **The 769-file population is this cycle's reading, not A's or C's.** Three pages, three denominators. The counts here are not additive with either page's counts, and summing them would be exactly the pooled-over-stratum error B is refuted for.
- **B's instability may be a property of a regex over prose rather than of censuses.** B's own count is a match over free text; A's and C's are matches over term presence. If term-presence counts really are rule-stable (item 1), B's finding does not generalise to A's recommendation and this page overstates by one artifact.
- **No prior art checked.** No `list_collections`, `search_library`, arXiv, context7, deep_wiki, web or browser call. The published framing for "a measurement's stability under analysis choices" (researcher degrees of freedom / specification-curve robustness) was **not** looked up and is **not** claimed. Anyone who wants it should know I did not verify it exists in this shape.
- **Read-only.** No `.py` written (SYNTHESIZE cycle), nothing under `/a0/usr/plugins/` or `/a0/usr/ontology/` touched, no subordinate spawned, no engine call. Every number above is a `grep`/`find` over files already on disk.

---
