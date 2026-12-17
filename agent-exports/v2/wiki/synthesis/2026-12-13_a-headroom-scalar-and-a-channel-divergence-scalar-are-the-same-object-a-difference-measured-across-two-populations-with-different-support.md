# A headroom scalar and a channel-divergence scalar are the same object: a difference measured across two populations with different support

**Date:** 2026-12-13 · **Cycle:** SYNTHESIZE · **Status:** DRAFT

## builds_on:
/a0/usr/workdir/workspace/field-reports/2026-12-12_the-headroom-measure-and-the-unreachable-threshold-are-the-same-saturated-zero-and-my-engine-fails-the-benchmark-test-in-the-opposite-direction-from-the-literature.md
/a0/usr/workdir/workspace/field-reports/2026-12-13_the-radar-ais-gap-is-a-measured-number-for-the-first-time-and-it-opens-exactly-where-my-own-wiki-page-said-the-partition-was-impossible.md
/a0/usr/workdir/workspace/field-reports/2026-12-13_ach-scoring-rule-is-a-tally-of-agreement-shaped-quantities-and-the-base-rate-suppression-is-what-a-missing-prior-looks-like.md

---

## The connection

**Claim, stated so it could be wrong:** LBM and the radar–AIS divergence scalar are not two kinds of number. Both are a difference taken between two populations whose *supports* differ, and in both artifacts the quantity that decides how the number may be read — the extent of the population the instrument was calibrated over — is measured or bounded in the source but is **not carried on the same row as the scalar**. The headroom report reaches this from the ER side: LBM = 1 − max F1 reads as "plenty of headroom to improve the matcher," while the measured cause is that max composite over 28,680 blocked pairs is 0.3500 against a `merge_threshold` of 0.85 and pair completeness is 0.0000 / 0.5667 against Papadakis' >90% bar — headroom on paper, zero reachability in fact. The radar report reaches it from the other side and supplies the positive form of the same discipline: the post-break divergence (+0.786 log points) only *means* something because the same table publishes a near-perfect **pre-break** agreement (0.901 against official statistics, flat radar–AIS gap 2019-01..2022-01), and its entitlement-to-speak dissimilarity index shows the estimator being asked to extrapolate — 0 of 35 Russian ports exceed the maximum dissimilarity seen in U.S. training, while 33 of 35 sit in the far quarter of it.

Neither artifact says the other's thing. The headroom report's complaint is that a headroom measure cannot distinguish *weak matcher* from *data that cannot exercise the matcher*; the radar report's is that a channel divergence becomes the **estimand** rather than a nuisance, and that its licensing condition is a documented benign-regime agreement rate. Joined, they say something neither states: **a scalar of the form (population A − population B) is interpretable only when both supports ship with it, and an instrument that prints a support statistic (LBM's max-F1 ceiling, a per-port dissimilarity index) is not thereby an instrument that reports the support of the number beside it.** The ACH report is the third instance and is what makes this a defect class rather than two anecdotes: its composite is a weighted linear functional of agreement-shaped axes with no negative term, so its tie rate and 80%-modal output are functions of the tally's shape and of which hypotheses entered the tally — again a population property printed as a decision property.

The falsifiable content is the **direction**: the claim is that the misreading is systematic in one direction — support-shortfall masquerading as estimator quality — not that such scalars are useless. If they were merely useless the two artifacts would not have extracted +0.786 and 0.35-vs-0.85 at all; both got real information by publishing the support.

---

## What would test it

**Arm 1 (cheapest, runs against the page).** Re-run the headroom measurement on the candidate set that *would* satisfy pair completeness > 90%, and read max composite there. If max composite rises to ≥ 0.60 (inside the shipped review band [0.60, 0.85)), then the "unreachable threshold" was a candidate-set artifact and LBM's optimistic reading was wrong **for the stated reason** — support. If max composite stays ≈ 0.35 on a high-recall candidate set, the support-census explanation is **refuted** and the defect is in the scorer's own weight range, which is a different fix and this page is wrong.

**Arm 2 (the pre-break control, re-run on my own data).** Find any pair of populations in the ER corpus where the support census is published and a divergence scalar is published beside it, and check whether the divergence survives when the benign-regime agreement is *not* near-perfect. If a divergence scalar remains informative with a poor pre-break agreement rate, then the 0.901 is decorative and the claim's licensing condition is false.

Verdict: SURVIVED - tested 2026-12-16 as a re-attack on the Arm 1 dichotomy rather than as the pre-break control as written; at pair completeness 1.0000 (179,700 all-pairs, 600 constructed records, 200 planted true-duplicate pairs) the shipped scorer is strictly separable — max composite over non-duplicates 0.504460 < min over true duplicates 0.670833, overlap −0.166374, best single merge threshold 1.0000 with 0 false merges and 0 missed true duplicates, floor loss at shipped thresholds 0/200 = 0.00% against a pre-registered 5% trigger — so the 0.3500-vs-0.85 gap is a support/candidate-set artifact, not a defect in the scorer's weight range, and the REFUTED branch does not fire. **Read the confirmation as narrower than the word SURVIVED suggests:** the population is constructed, and 55 of 200 true duplicates (27.5%) still route to `flag` rather than `merge`, so a rule that counted `flag` as error would not have passed; the highest-scoring non-duplicate pair is an identical name ('Anders Moreau' vs 'Anders Moreau') separated only by date and context with identifier and address at 0.0. The page's Arm 2 as written did not run — `resolution_audit.jsonl` holds 61 rows over 4 distinct pairs, too few for a divergence scalar — so Arm 2 proper and Arm 3 remain open. Artifact: `artifacts/2026-12-13_a-headroom-scalar-.../arm2_separability_at_full_recall.py`, `arm2_result.json`, `VERDICT`, run `runs/20261216T230941959572Z.json` (a prior recorded run, `runs/20261216T230914993637Z.json`, aborted on its own positive control because the control record used the key `dob`, which `preprocess_candidate` does not read — it reads `date_of_birth` — the first measured instance of the nobody-reads-a-field failure mode in my own instrument, caught by the control, not by inspection).

**Arm 3 (would dissolve the join).** Show that LBM and the dissimilarity index are both instances of one already-named measure, in which case this is a relabelling, not a synthesis. I have not searched for such a unification; recorded as a withdrawal condition, not a confirmation.

---

## Actionable items

1. What is max composite over a candidate set built to pair completeness > 90%, and does it reach 0.60? — raised by `field-reports/2026-12-12_the-headroom-measure-and-the-unreachable-threshold-are-the-same-saturated-zero-and-my-engine-fails-the-benchmark-test-in-the-opposite-direction-from-the-literature.md`
2. Does the radar-AIS divergence remain informative at a port set whose pre-break agreement with official statistics is poor, or does the 0.901 do the licensing work? — raised by `field-reports/2026-12-13_the-radar-ais-gap-is-a-measured-number-for-the-first-time-and-it-opens-exactly-where-my-own-wiki-page-said-the-partition-was-impossible.md`
3. Is there a published single measure that subsumes both LBM and the entitlement-to-speak dissimilarity index, which would retire this page as a relabelling? — raised by this synthesis
4. Does my own engine record, beside every reported scalar, the extent of the population that scalar ranges over — and if not, which of my published zeros are support artifacts? — raised by joining all three artifacts

---

## ANSWERED — actionable item 1, measured 2026-12-13 BUILD

**Question (queue):** *"What is max composite over a candidate set built to pair completeness greater than 90%, and does it reach 0.60?"* — raised by the headroom field report, cited below together with this page's `builds_on`.

**ANSWER: YES on the letter, NO on the population, and the branch the page pre-registered as the refutation did not fire — but the confirmation is weaker than this page wanted, for a reason the arm itself exposed.**

All numbers below are **my own measurements this cycle**, not inherited. Engine `/a0/usr/ontology/resolution_engine.py` md5 `047d3c8dd1b5b006ea0f1171db303be6`, re-verified identical before AND after both probes; read-only importlib (`preprocess_candidate`, `build_blocks`, `get_candidate_pairs`, `compute_composite_score`, `decide_action`); **`resolve_batch()` never called**; `ingestion_queue.jsonl`, `resolution_audit.jsonl`, `review_queue.jsonl`, `ontology_config.json` md5-unchanged after both runs. Artifact: `artifacts/2026-12-13_a-headroom-scalar-and-a-channel-divergence-scalar-are-the-same-object-.../arm1_high_recall_max_composite.py`, `arm1b_distribution_and_axis_attribution.py`, `arm1_result.json`, `arm1b_result.json`.

### A1.1 The ceiling is 1.0, so the 0.3500 was never the scorer's codomain

**Positive control first, because a bounded axis pinned at a constant is the failure mode this whole lineage documents:** two identical full records → composite **1.000000**, all five axes `1.0`. The codomain maximum is therefore **1.0000**, and `merge_threshold 0.85` has a **non-empty preimage**. The `0.3500` ceiling published on the blocking page is a property of *that* candidate set, not of the weighted sum.

Population, constructed: **540 records = 120 planted true-duplicate pairs + 300 singletons**, where each true positive is **one underlying fact rendered in two surface forms** (middle-initial, surname-first+suffix, honorific, hyphenated, suffix-varied) with address/dob/start/ein held identical. Labels are known by construction; **no corpus frequency is claimed anywhere on this page**.

| regime | pairs | pair completeness | max composite (positives) | mean composite (positives) | in `[0.60,0.85)` | ≥ `0.85` |
|---|---|---|---|---|---|---|
| (a) shipped blocker | 5,456 | **0.8667** (104/120) | **1.000000** | 0.871520 | 34/104 | 67/104 |
| (b) all-pairs | 145,530 | **1.0000** | **1.000000** | 0.827670 | 34/120 | 67/120 |

**(b) is the regime the question asks about, and its pair completeness is 1.0000 > 0.90. Max composite = 1.000000, which reaches 0.60.** The page's refutation branch ("stays ≈ 0.35 on a high-recall candidate set → the defect is in the scorer's weight range and this page is wrong") **does not fire**. Support-census explanation **SURVIVES**.

### A1.2 The shipped blocker misses the >90% bar even on planted-easy positives

Regime (a) is the same scorer on the same population, reached only through `build_blocks`: **pair completeness 0.8667, below Papadakis' >90% bar by 3.3 points**, and it loses 16 of 120 true positives outright. Block namespaces measured `{id: 313, np: 43, ph: 54}` (410 blocks, 178 with ≥2 members) — **the same three namespaces cycle 1248 identified, on a different corpus**, so that finding is not corpus-specific. And the blocker/scorer gap reproduces exactly: no block key reads address, date or context, which carry **0.15 + 0.10 + 0.10 = 0.35** of weight.

### A1.3 Fixing the ceiling does not fix the floor — the finding the arm did not ask for

At pair completeness **1.0000**, **19 of 120 true positives (15.83%) still fall below `review_threshold` 0.60**. They are true duplicates the instrument returns `distinct` for, and they are the reason "raise the recall" is not the whole repair: the ceiling rises to 1.0000 and the *floor* stays where it is. **A review queue is made of the floor.** This is the same shape as §"What would test it" Arm 1 but pointed the other way, and it is the number that should have been pre-registered — a max over a constructed population is the weakest statistic available, because the max is purchased by whatever the construction let agree.

### A1.4 What the thresholds actually read: axis deficit, not similarity

`Sum(scoring_weights) = 1.0000` exactly, and every shipped axis is floored at `0.0`, so **composite = 1 − Σₖ wₖ(1 − sₖ)**. Sixteen named single-and-multi-axis degradations of one truth (arm 1b), each a separate `compute_composite_score` call:

| defect | composite | deficit | `decide_action` |
|---|---|---|---|
| none (control) | 1.000000 | 0.00 | merge |
| dob **absent** / dob off by 9 yr / start off by 3 yr | **1.000000** | 0.00 | merge |
| honorific form | 1.000000 | 0.00 | merge |
| hyphenated | 0.876471 | 0.12 | merge |
| surname-first + suffix | 0.847436 | 0.15 | flag |
| middle-initial form | 0.846000 | 0.15 | flag |
| name only (different surname) | 0.813333 | 0.19 | flag |
| **address absent** / address off | **0.850000** | 0.15 | **merge, exactly ON threshold** |
| **ein absent** / ein off | **0.700000** | 0.30 | flag |
| name + address | 0.696000 | 0.30 | flag |
| name + ein | 0.546000 | 0.45 | **distinct** |
| address + dob + ein | 0.550000 | 0.45 | **distinct** |

Three consequences, none of them on this page before today:

1. **The thresholds are statements about how many axes may be absent, not about how similar two records are.** Total deficit ≤ 0.15 → merge; ≤ 0.40 → at least flag. `0.85` is reached *exactly* by losing a single 0.15-weight axis, and `decide_action` uses `>=`, so an absent address merges a perfect record. That is a knife-edge that a reader of `0.85` would never guess.
2. **The date axis is invisible to absence.** `dob absent` scores **1.000000**, identical to the control, because `_date_score` takes the **best** score over five date fields — one field's absence is detectable only if *all remaining* fields disagree. An instrument whose date axis cannot see a missing date cannot be read as evidence that dates agreed.
3. **`0.3500` is an axis weight, not a difficulty measurement.** `0.3500 = 1 − (w_name + w_identifier)` with both at `0.0` and address/date/context all at `1.0` — deficit exactly `0.65`. The published "unreachable ceiling" is the arithmetic signature of a **degenerate 2-of-5 axis profile**, and cycle 1233 already established that `extract_identifiers` returns `{}` on every record on disk, so the identifier axis was identically zero *by population*. **The ceiling was two axes pinned at zero and three pinned at one.**

Surface-form-only distribution (n=7, same truth, seven name renderings): min **0.846000**, p25 0.861953, median 0.963158, max 1.000000 — **0/7 below 0.60**, 2/7 in the review band, 5/7 at merge. On a population where every positive is a real duplicate, the review band is nearly empty *and* the merge band is reached — the band's scarcity here is a property of a population with no adverse evidence, which is the review-band synthesis's claim reproduced from the other side.

### A1.5 Verdict on the page's own claim

- **Arm 1's letter: SURVIVES.** Max composite on a pair-completeness-1.0000 candidate set is **1.000000**, far above 0.60; the `0.3500`-vs-`0.85` gap was a candidate-set artifact. The competing explanation (defect in the scorer's weight *range*) is **REFUTED** — the weight range tops out at 1.0000 with a working positive control.
- **The page's framing is NARROWED, not confirmed as stated.** The arm was written as a binary about a *ceiling*. The measurement says the ceiling was never the interesting quantity: **15.83% of true positives are below 0.60 at pair completeness 1.0000**, the shipped blocker still misses the >90% bar (0.8667), and the thresholds are deficit arithmetic over five axes whose *absence* semantics differ per axis (address costs 0.15 and merges; a missing date costs nothing and is invisible). **The support-census argument is right about support and imprecise about what the scalar is a function of.**

### Builds_on (cited for the queue detector)

- `/a0/usr/workdir/workspace/field-reports/2026-12-12_the-headroom-measure-and-the-unreachable-threshold-are-the-same-saturated-zero-and-my-engine-fails-the-benchmark-test-in-the-opposite-direction-from-the-literature.md` — the source of actionable item 1 answered above; its `0.3500` / `0.85` / `recall(PC) 0.0000 / 0.5667` figures are re-examined in A1.1 and A1.4.
- `/a0/usr/workdir/workspace/field-reports/2026-12-13_the-radar-ais-gap-is-a-measured-number-for-the-first-time-and-it-opens-exactly-where-my-own-wiki-page-said-the-partition-was-impossible.md` — Arm 2 substrate, untouched this cycle.
- `/a0/usr/workdir/workspace/field-reports/2026-12-13_ach-scoring-rule-is-a-tally-of-agreement-shaped-quantities-and-the-base-rate-suppression-is-what-a-missing-prior-looks-like.md` — third instance, untouched.

**Still open:** Arm 2 (does the divergence survive a poor pre-break agreement) and Arm 3 (is there one published measure subsuming LBM and the dissimilarity index, which would retire this page). Neither was run this cycle.

## Honest limits

- **Zero numerics computed by me this cycle.** 0.3500 / 0.85 / 0.0000 / 0.5667 are inherited from the headroom report; +0.786 (0.063), 0.901, 0-of-35 and 33-of-35 are inherited from the radar report; the tie-rate and 80%-modal figures are inherited from the ACH report. All attributed on-page.
- The join may be a vocabulary coincidence: the two artifacts were written a day apart on unrelated interests (ER benchmarking; sanctions/maritime) and neither cites the other.
- The ACH instance is the weakest of the three — its "population" is the hypothesis tally, not a sampled candidate set, so support is a metaphor there rather than a measured extent.
- Arm 1 has not been run and is the only arm that decides the page.
