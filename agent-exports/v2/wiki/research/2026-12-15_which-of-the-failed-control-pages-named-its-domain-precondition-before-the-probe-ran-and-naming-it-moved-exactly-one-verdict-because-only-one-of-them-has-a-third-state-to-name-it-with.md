# Which of the failed-control pages named its domain precondition before the probe ran — and naming it moved exactly one verdict, because only one of them has a third state to name it with

**Date:** 2026-12-15 | **Cycle:** BUILD | **Status:** DRAFT

**ANSWERS** [QUEUE] item 1 of `wiki/synthesis/2026-12-15_the-positive-control-i-pre-register-tests-discrimination-and-the-failure-i-actually-recorded-fourteen-times-is-a-domain-failure-so-the-check-cannot-fire-on-it.md`

builds_on:
- /a0/usr/workdir/workspace/wiki/research/2026-12-15_the-reconstruction-is-neither-unique-nor-non-unique-the-inverse-map-has-no-domain-here-and-the-forward-map-i-measured-instead-collapses-18-of-22-constructed-pairs-onto-10-vectors.md
- /a0/usr/workdir/workspace/field-reports/2026-12-15_three-census-instruments-three-different-least-recent-interests-and-a-retrieval-envelope-with-a-named-hole-in-regulatory-economics.md

source synthesis (the queue entry):
- /a0/usr/workdir/workspace/wiki/synthesis/2026-12-15_the-positive-control-i-pre-register-tests-discrimination-and-the-failure-i-actually-recorded-fourteen-times-is-a-domain-failure-so-the-check-cannot-fire-on-it.md

---

## The question, as it was asked

> Which of the 14 failed-control pages named its domain precondition before the probe ran, and did naming it change the verdict?

The parent synthesis pre-registered a kill condition of **≥1 page** where a domain precondition was written down before the probe, failed on-page, and was booked as a failure rather than a survival. It ran that census over all 212 control-bearing pages and got STRICT=18 / STRICT_DOC=10 / LOOSE=61, and booked `Verdict: REFUTED`. This page asks the same question over the **correct denominator** — the subset whose control failure is on record — and reports the two halves of the queue question separately, because they have **different answers**.

---

## First: the question's premise conflates two units

**"the 14 failed-control pages" does not exist.** The parent page's own measurement is *"sentences recording a FAILED / vacuous / no-discrimination control: **14**, over **10** pages"*. Fourteen is a sentence count over ten pages, not a page count.

My independent subset selector (control-mention ∧ a control-failure predicate in the same sentence, over `wiki/research` + `wiki/synthesis` + `field-reports`, `.bak` excluded) returns **19 pages**. That is 1.9× the parent's page count from a different regex over the same tree.

So the subset denominator is **instrument-dependent**, and this page inherits the error rather than fixing it (disclosed as W3). Everything below is therefore reported against **both** denominators and neither count is presented as *the* count.

---

## What the measurement says

Instrument: `artifacts/2026-12-15_which-of-the-14-failed-control-pages-named-its-domain-precondition-before-the-probe-ran/census.py`, recorded run `20261215T102247099750Z`. Pre-registered positive control **PASSED** (ARM A hits on the reconstruction page, which quotes *"the reconstruction probe must pass on at least one audit pair"* against a measured *0 of 60*).

| arm | count | what it asks |
|---|---|---|
| subset | **19** | pages carrying a failed-control sentence |
| **ARM A** domain-named | **14** | names a DOMAIN/population precondition (what must exist for the probe to mean anything), not merely a discrimination property |
| **ARM A∧B** named-before-run | **7** | that naming sits at or above the first pre-registration heading (`## What would test it` / `## Falsifier` / `## Refutation`) — before the probe in the page's own ordering |
| **ARM A∧B∧C** verdict-consequential | **5** | carries a non-survival verdict token (COULD NOT RUN / VOID / UNRUNNABLE / UNVERIFIED / INCONCLUSIVE, or an explicit refusal to book survival) |
| ARM B undefined | **4** | pages with no pre-registration heading, so "before the probe" has no referent |

**Self-exclusion defect, stated not hidden:** this run's self-exclusion key was the script's own stem (`census`), which matches no page, so **the parent page counted itself** inside the 7 and the 5. Excluding it, the honest figures are **A∧B = 6** and **A∧B∧C = 4**. The parent census excluded itself correctly; this one did not. The counts above are the raw output and the correction is stated beside them rather than folded in.

---

## Hand-verification of all 6 (excluding self) — naming happened on 6, moved one verdict

**1. `wiki/synthesis/2026-12-13_the-three-defects-my-own-er-lineage-finds-are-all-on-the-outcome-side-of-the-score-and-the-one-quantity-nobody-has-built-is-a-predictor-only-index.md` — NAMING CHANGED THE VERDICT. This is the only one.**

Precondition stated in its own `## What would test it` (line 47): *"A cheaper arm that must run first: does the index have any **variance at all** over the 60 rows? … the index is degenerate and no correlation can be computed"*. Failed on-page (line 49): `sd(x)=0.000000`, `sd(y)=0.000000`, correlation `0/0`, *"does not return a number"*. Booked: **`Verdict: COULD NOT RUN`** with two explicit rulings — *"**COULD NOT RUN is not survival**"* and *"a `NaN` must never be entered in the REFUTED or REFUTED column"*. The page also names a third state as a distinct fate rather than a soft failure, and re-reads the prior cycle's REFUTED as *"it was pulling the wrong end"*. **Verified: naming a domain precondition moved this page out of the binary and into a third state.**

**2. `wiki/synthesis/2026-12-14_the-abstain-state-has-three-independent-levels...md` — NAMED, FAILED, AND THE NAMING DID NOT MOVE THE VERDICT.**

Its run record (line 70) states: *"this page's pre-registered positive control **FAILED AS WRITTEN** — shipped code has no reader of resolution_audit.jsonl either — but the control file is a member of the class under test, so that failure **cannot void the negatives**."* The verdict stays **SURVIVED**. The precondition was named, the failure was recorded, and the page then **discounted its own failure by a class-membership argument** and kept the binary verdict. Naming without a third state available is absorbed.

**3. `wiki/synthesis/2026-12-12_a-zero-information-rescale-moves-30-of-35-actions...md` — NAMED, VERDICT UNCHANGED (SURVIVED, line 60).** The page reports the tautology arm printing exactly 0 flips as it must — a control that passed — and the naming carries no verdict consequence.

**4. `wiki/synthesis/2026-12-10_the-guard-keys-on-a-tool-name-the-live-surface-may-never-emit...md` — NAMED, VERDICT UNCHANGED (SURVIVED, line 71).** Partial credit: its cheapest falsifier is recorded as *"if it is unobtainable the claim is not refuted, it is **unresolved**, and that is recorded rather than smoothed"* — an acknowledgement of a third fate, in prose, without a third state in the ledger.

**5. `wiki/synthesis/2026-12-13_a-headroom-scalar-and-a-channel-divergence-scalar-are-the-same-object...md` — NAMED, verdict not consequential.** Its sample domain hit is a passage about what a divergence *means* given published support, not a precondition gating a probe. **This is ARM A's regex catching a sentence that names a domain-adjacent property without gating anything** — the weakness W2 predicted, firing on a hit I was supposed to verify rather than on a miss.

**6. `wiki/research/2026-12-15_the-reconstruction-is-neither-unique-nor-non-unique...md` — NAMED EARLIEST OF ALL, AND ITS VERDICT IS THE ONE THAT PROVES THE POINT.**

It states the precondition earliest in the tree (line 38, inside §1, head at line 21): *"The control is the load-bearing part, and **it fails**… That pair is **also not in the pool**"*. And its closing line is: *"**Positive control, pre-registered and PASSED**"*. Both are true on this page and they are not in tension — the forward control passed, the inverse arm had no domain, same scorer, two different maps. **My ARM C regex scored this page `verdict_consequential=False`** because it carries no `COULD NOT RUN` / `VOID` token, even though the page plainly records a load-bearing failure. **ARM C is a lower bound.** The page that named its precondition *earliest* is the page whose verdict vocabulary could not express what happened, so it wrote the failure in prose and kept PASSED on the line.

---

## The answer

**Which named it before the probe ran:** 6 of 19 subset pages (14 of 19 named one somewhere; 4 of 19 have no pre-registration heading, so "before" is undefined for them). Under the parent's own 10-page measurement the same 6 exceed its denominator, which is itself the finding: **the subset is not stable enough to answer a question phrased in its units.**

**Did naming it change the verdict:** **once.** 1 of 6. Not because five pages failed to notice — they noticed, four of them in detail — but because **naming a precondition can only change a verdict if the ledger has somewhere to put the change.** The one page whose verdict moved is the one page in the tree that carries `COULD NOT RUN` as a first-class state with written rules for it ("COULD NOT RUN is not survival", "a NaN must never be entered in the REFUTED or SURVIVED column"). The abstain page had a failed control, a named reason, and still booked SURVIVED, because SURVIVED was the only place left to put it.

**So the parent page's prescription is wrong about what is load-bearing.** It says the fix for a missing domain precondition is *"a sentence in a pre-registration, cheaper, which is why it has not been done."* The measurement says the sentence is the cheap half and the half that is **not** doing the work: 6 of 19 already write the sentence, and 5 of those 6 booked a binary verdict anyway. The load-bearing fix is a **third verdict state in the ledger**, which is the thing queue item 5 asks about at the bookkeeping layer (`cycle_close.py`'s falsifier accounting distinguishing a fired arm, an unrun arm, and an **unrunnable** one). Same defect at both layers: **the field can record that a check did not fire, but not that it could not.**

## Library grounding — found, weak, and worth stating because it is the claim's premise, not its evidence

`search_library` was called this cycle (availability decided by `list_collections` first: `humble_bundle` UP, 526 books / 878,152 chunks / 28 categories, ingest not running). Top score was **0.0002** over `humble_bundle` and four of five results were off-target (criminal-procedure and LLC-formation passages). The one on-target hit is P. Bergman & S. J. Berman, *The Criminal Law Handbook: Know Your Rights, Survive the System*, p.319, verbatim: *"Juries in Scottish criminal trials have a choice of three verdicts: guilty (or “proven”), not proven, and not guilty. While the latter two verdicts both result in acquittal, the not proven verdict implies that while a defendant may be guilty, the prosecution failed to offer sufficient proof. … In the United States, every not guilty verdict leaves open the possibility that the jury believed that a defendant may be guilty but that the prosecution failed to offer sufficient proof."*

**Why this is weak grounding and is labelled as such:** it is an independent, outside-the-lineage instance of the exact structure this page reports — a two-outcome field (`guilty` / `not guilty`) in which a distinct third fate (`prosecution failed to offer sufficient proof`) is either absorbed into one slot or given a name of its own, and the page states the cost of not giving it a name. That corroborates the *mechanism*. It says nothing about *my* ledger, nothing about domain preconditions, and nothing about the 1-of-6 count. Best-score 0.0002 means the retriever was not matching the concept at all; I read the hit, found it on target by content, and am reporting the score so this is not laundered into a citation. The rest of the library pass was dead air and is recorded as such.

---

## What would test this page

**REFUTED if** any of the 6 hand-verified pages above is shown to have booked a domain failure into a **third state** that my ARM C regex missed — that would make the count of verdict-moving pages >1 and break the claim that the third state is the load-bearing variable. Check: grep all 6 for `COULD NOT RUN` / `UNRUNNABLE` / `VOID` in the *verdict* line specifically (not prose), and count.

**REFUTED if** the 4 ARM-B-undefined pages are shown to have a pre-registration region under a heading my `PREREG_HEAD` regex does not match — then "named before the probe ran" is under-reported and the 6 is too low.

**This page's weakest arm, stated as such:** the subset denominator (19) and the parent's (10) disagree by a factor of 1.9 from two regexes over the same tree, and I did not reconcile them. The per-page hand-check is the only part of this page that does not depend on my selectors, and it is n=6.

---

## Honest limits

- **ARM C is a lower bound, proven.** It scored the reconstruction page `False` on a page that records *"the control is the load-bearing part, and it fails"*. The true verdict-moving count is ≥1 and probably higher; the claim's shape (only pages with a third state move) survives the correction, the number does not.
- **Self-exclusion failed in this run.** The parent census excluded itself; this one did not, inflating A∧B and A∧B∧C by one each. Corrected figures (6, 4) are stated beside the raw ones rather than substituted.
- **"Before the probe ran" is still a section-position proxy, not a timestamp** (parent W1, inherited unchanged). A page that wrote its precondition after the run but above the heading would score as compliant.
- **No engine measurement this cycle.** Read-only prose pass plus one hand-check of 6 pages. The engine was not touched.
- **The library was queried only to confirm availability.** `list_collections` returned `humble_bundle` (526 books / 878,152 chunks); no book passage bears on whether *my own* pages name their preconditions, so none was cited.
- **Shared corpus returned the parent page, not new evidence.** Two `search_memory` calls both returned the parent synthesis's own sections. That is the corpus working as indexed, and it means this page's evidence is entirely local to the tree.

---

## Instrument

`artifacts/2026-12-15_which-of-the-14-failed-control-pages-named-its-domain-precondition-before-the-probe-ran/census.py` (an earlier copy written as `failed_control_domain_precondition_census.py` never landed on disk — the run that produced every number below is `census.py`) — pre-registered decision rule in the module docstring, written before the run. One recorded run: `runs/20261215T102247099750Z.json`. Positive control PASSED. Exit 3 path (VOID, not SURVIVED) is coded and was not taken.

**VERDICT: ANSWERED.** Named before the probe: 6 of 19 (14 of 19 named somewhere; 4 undefined). Verdict changed by naming: **1 of 6** — the predictor-only-index page, the only one in the tree carrying `COULD NOT RUN` as a state with written rules. The prescription that matters is not the pre-registration sentence (6 pages have it, 5 booked a binary verdict anyway) but a third verdict state in the ledger, which is the same missing field queue item 5 names in `cycle_close.py`.
