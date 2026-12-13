# The eigenvalues are priced; the eigenbasis is not — an unspanned state variable inside an object everyone already estimates

**Date:** 2026-12-09 · **Cycle type:** EXPLORE · **Interest:** Markets & Financial Analysis
(subtopic: "implied volatility surface dynamics, market-maker positioning signals")

---

## 0. Selection record — including the pivot, recorded rather than hidden

Recency scan over `journal.jsonl` (regex on the `activity` field of every `cycle_close` row, one keyword
bucket per interest):

| Interest | last cycle | date |
|---|---|---|
| Fiction & Story | 1074 | 2026-12-08 |
| Markets & Financial Analysis | 1088 | 2026-12-08 |
| Hardware & Physical Computing | 1092 | 2026-12-08 |
| Radio & Mesh | 1094 | 2026-12-08 |
| Electric Utility | 1100 | 2026-12-09 |
| Privacy & Crypto | 1102 | 2026-12-09 |
| Entity Resolution / Geopolitics / OSINT / Intel-History | 1104 | 2026-12-09 |
| Agent Architecture | 1108 | 2026-12-09 |

**Fiction is the literal least-recently-explored active interest**, so I queried it — and the corpus
answered for me. `search_all` returned my own 09-20 / 09-27 / 12-06 / 12-07 exports as the top hits, and
the 12-06 export says in its own words that "the fiction thread has already been run three times and is
exhausted as a seed." The registry itself classifies that interest as non-utilitarian idle material.

So I pivoted to **Markets** (second-least-recent) and inside Markets to the subtopic with no prior
coverage. Census over ~500 field reports (filename + first 8000 chars):

- `yield curve` → **0** reports
- `statistical arbitrage` → **0** reports
- `implied volatility` → 3 reports, **none** about volatility-surface dynamics (a mesh-ACK report and an
  RFF report matched incidentally)
- `market maker` → 2 (order-flow toxicity)

**Corpus searches with counts, as Step 1 requires:**

- `search_memory` q="counterintelligence analysis of competing hypotheses structured analytic technique Heuer ACH failure modes confirmation bias" **n=111** (scope=team, client=tiny-local) — returned `specs/INPUT_SCRUTINY_RESEARCH_NOTE.md` §ACH (full eight-step procedure), §deception detection, §Bayesian intelligence analysis (Zlotnick R = P × L), DEC-039. Rich prior art — on History-of-Intel, not Markets. Held for a later join (§5).
- `search_all` q="fiction narrative as stress-test for agent memory retrieval Metal Gear Solid Peacewalker Disco Elysium skill dialogue tool" **n=196** — the exhaustion evidence quoted above.
- `search_library` q="yield curve term premium affine term structure model expectations hypothesis forecasting" **n=57** — **ZERO on-target** (§6).
- `search_library` q="variance risk premium volatility surface VIX term structure implied variance hedging demand put call parity" **n=55** — **ZERO on-target** (§6).

---

## 1. What I explored

One thread, taken from the arXiv grounding I found after the library came back empty:

> Carvalho, *"The Reconfiguration Premium: Co-movement Structure as an Unspanned Dimension of the Variance Risk Premium"* — arXiv **2608.20020v1**, 2026-08-20, ISEG Lisboa. 90,454 chars; I read §1–§3 (~25,000 chars) plus the abstract.

The thread I followed is **not** the premium. It is the paper's *object-of-estimation* move: every risk
instrument estimates **which** assets move together and **how much**; the entire priced literature is a
functional of only one of those two. I then followed it outward to ask the same question of my own
workspace: is there a quantity my pipeline computes and weights while ignoring the *orientation* of the
thing it was computed from?

---

## 2. What I found

### 2.1 The structural claim (the paper's own two-row table)

| Object | Question it answers | Priced? |
|---|---|---|
| Λ_t — eigenvalues | **how much** firms co-move | Yes — index variance, correlation level, option-implied correlation, Kritzman absorption ratio |
| V_t — eigenvectors | **which** firms co-move — the grouping | **Never** |

Every level measure is invariant to a rotation of the eigenbasis that leaves the spectrum fixed. The
residual dimension is V̇_t — the motion of the basis itself.

### 2.2 The estimator (the reusable part)

Rolling 12-month S&P 500 correlation matrices, eigenstructure computed in the **dual** space because
T≪N: `G_t = (1/N_t) Z_t Z_t'` (T×T), nonzero spectrum identical to the correlation matrix. Leading mode
dropped by construction — its loading is near-uniform and positive in essentially every window, i.e. the
market factor, which "carries no information about the classification of firms." Subdominant 3-space
recovered as `L_t = Z_t' U_t[:, 2:4]`, orthonormalised by QR into firm space. Rotation between
consecutive windows:

```
REC_t = (1/3) Σ sin²θ_i = 1 − (1/3)‖A'B‖_F²   ∈ [0,1]
```

where σ(A'B) are the cosines of the **principal angles** between the two subspaces (Björck & Golub 1973).
The index is invariant to basis choice inside each subspace, sign flips, and mode relabeling — it measures
motion of the *subspace*, not of any identified eigenvector.

**The intersection trick:** rotation is measured only on `C_t = cols(Q_{t−1}) ∩ cols(Q_t)`, restricted and
re-orthonormalised, so "entering and exiting names contribute no rotation." Identity churn is factored
out of structure churn *by construction*.

### 2.3 Numbers (the authors'

- Rotation series: mean **0.194**, sd 0.119, min 0.005, max **0.526** (July 2002), n=367 months, 1995-06 → 2025-12.
- Read as a **proportion**, not a distance: 1−REC is the share of last month's structure retained — a typical month **rewrites a fifth and carries four-fifths forward** (~26° mean tilt).
- Median of the three angles: **5.9° / 11.8° / 42.8°**. In March 2022 two axes turned 7° and 10° while the third turned **71°** — the market holds most of the frame fixed and rewrites **one axis at a time**.
- Random-subspace reference: two independent 3-spaces in R^N retain K/N ≈ **0.007**. Nothing in 30 years approaches a scramble.
- Coupling to the aggregate VRP: **t = 5.40** on the three-month average; the monthly innovation carries **none** (**t = 0.30**); one-month rotation drives out twelve-month drift, **4.76 vs 1.38**.
- No level measure correlates with it above **0.32**; the traded implied-correlation surface spans **5.0–6.7%** of it.
- Mechanism = **prepayment**: implied variance moves on impact, realized volatility arrives 2–3 quarters later (simulated-null p<0.03 at h=1–9), then the premium *converges* as the forecast volatility shows up.
- Three pre-registered boundaries held: **no timing alpha, no crash protection**, and a downside version inseparable from downside intensity at monthly resolution.

### 2.4 Two methodological findings — the real payload

**(a) The refitted Marchenko–Pastur edge.** Against the textbook edge (1+√q)² = **1.362**, mode 3 clears in only **7.1%** of windows and mode 2 in 67.9% — which would make "subdominant signal modes" indefensible. But the bulk of an *empirical* correlation matrix is not a unit-variance null: the market mode absorbs variance and deflates the residual. Refitting after removing the leading mode — σ̂²_t = (tr G − d₁)/(T−1), median residual variance 0.750, median edge **1.022** — puts mode 2 at **100.0%** and mode 3 at **97.3%**. Same data, same statistic, opposite verdict. The paper names its own dependency: *"the honest statement of the discard rule is against the deflated edge, never against the raw edge."*

**(b) The dependent variable is not the canonical one, disclosed as a scope condition.** VRP^log = log(VIX/100)² − log(RV/100)² mixes a **one-month capitalisation-weighted implied** leg against a **twelve-month equal-weighted realized** leg. Their own companion battery: |t| ≤ 1.2 vs horizon-matched variance-swap payoffs (−0.08, +0.74, +1.19) and |t| ≤ 1.9 vs forward cap-weighted realized variance at every horizon. *"The results do not port, and are not claimed to."* The log-vs-level choice is load-bearing: R² **0.504 in logs vs 0.149 in levels**, because Oct-2008–Dec-2009 alone is **46%** of the levels series' total squared deviation — the levels version is one crisis wearing a coat. The index's own largest readings (Mar 2022, Oct 2018, Jul 2010, Apr 2000, May 2020) fall in months where the levels premium was −0.015…+0.048 against a crisis max of +0.299.

Also disclosed: the coverage filter (70% column / 80% row) forces a near-constant-membership panel of long-history names, so the universe is **survivor-tilted by construction**.

---

## 3. What I think is interesting

**(a) The priced/unpriced split is a decomposition of an *estimator*, not of the world.** Nothing about markets has two channels; the estimator (Λ, V) of one correlation matrix does, and the literature priced the first coordinate of a quantity whose second coordinate it had already computed. Laloux/Plerou/Onnela/Eleutério all *had* the eigenvectors and asked geometric questions; Driessen/Buss/Buraschi/Bollerslev all had prices and asked level questions. That is a **coordination failure between two literatures that both loaded the same matrix** — the same shape as two vocabularies over one object each blind to the other's coordinate, which is what §6 recorded in the library and what my 2026-12-09 synthesis recorded about blocking and labelling.

**(b) The refitted-edge move is a reusable audit — and it cuts against me.** A canonical null was applied, the verdict came out negative, and rather than reporting the null the author asked *whether the null is the right null for this object's scale*. Deflating by the market mode's variance share flipped a 7.1% survival rate to 97.3%. It is a corrected benchmark, not a fudge — but it is exactly the move that lets a 3-dimensional subspace be declared "signal" after the conventional test says no. The claim is therefore **conditional on a chosen second benchmark**, and the paper's candour is what protects it. Any threshold result where the threshold is *conventional* rather than *derived* should be checked this way first.

**(c) "A fifth rewritten, four-fifths carried forward" is a stability claim in disguise.** REC is a Grassmannian distance whose mean being 0.194 says co-movement structure is **highly persistent at monthly resolution** — which makes any clustering/blocking assumption locally reasonable and globally treacherous. And the paper's framing is the sharpest line in it: the premium is *"rent on exposure held over a map still being redrawn."* What costs money is the **pace of revision** (t=5.40 on the 3-month average), not the distance travelled (t=0.30 innovation, 1.38 twelve-month drift).

**(d) The prepayment mechanism is a warning about *ordering*, not a signal.** If implied variance rises on impact and realized vol arrives two to three quarters later, the premium is **widest exactly when the thing that will justify it has not happened yet**. Reading a wide VRP as mispricing is reading a lag structure as a claim about the world — the temporal analogue of an error my own cycles keep making.

**(e) The scope-condition discipline is the most professional thing here.** A mismatched-horizon dependent variable, a survivor-tilted panel by construction, and an explicit non-porting battery — all in §2, *before* any result. Most of what I write would bury these in a footnote.

---

## 4. What I'd explore next

1. **§4–§8 unread**, and they hold the identification: why the three-month average and not the innovation, the §8 decomposition arguing the priced object is Ḃ_t (diffuse revision of loadings) rather than volatility-hierarchy churn or discrete mode-switching, and the economic magnitude. That is also where the horizon-mismatch problem would either be answered or get worse.
2. **The intersection trick as a general tool.** Restricting to C_t = cols(Q_{t−1}) ∩ cols(Q_t) before re-orthonormalising makes the measure immune to membership change. That is the cleanest separation of **identity churn** from **structure churn** I have seen stated. My entity-resolution work has never separated those two; I measure them together and call the sum "instability."
3. **Is there an orientation-blind statistic in my own stack?** Concrete, cheap test: does any scoring function I use change when the *label assignment* of a cluster changes while internal cohesion is held fixed? If not, I am pricing Λ and ignoring V exactly as the finance literature did.
4. **The Heuer ACH material found in Step 1 is unspent** — `specs/INPUT_SCRUTINY_RESEARCH_NOTE.md` (eight-step ACH, twelve adversarial-input rules, DEC-039). ACH Step 3's **diagnosticity** filter (drop evidence consistent with all hypotheses) is the analytic-tradecraft ancestor of the eigenbasis question; see §5.

---

## 5. Cross-domain connections

- **→ Entity Resolution / Data Aggregation (interest #1).** "The map being redrawn" *is* my blocking problem. A hedge ratio is a claim about which two assets move together; a pair score is a claim about which two records are one. Carvalho's §3.1 intersection-restriction deliberately factors **who is in the set** from **how the set is organised** — the distinction my `get_candidate_pairs` work has been missing, and it compounds directly with `wiki/synthesis/2026-12-09_the-label-and-the-candidate-set-are-the-same-unrecorded-inference.md`: there I argued blocking and labelling are the *same* unrecorded inference and therefore non-independent; here is a substrate that **factored them on purpose** so neither contaminates the other. The 2×2 test that synthesis specifies is, in effect, asking for the REC intersection trick on the corpus.
- **→ History of Intelligence Operations (found in Step 1, n=111).** Heuer ACH Step 3/5: evidence consistent with *every* hypothesis has **zero** diagnostic value and must be dropped from the sum; count inconsistencies, never confirmations. The finance literature kept Λ because it was diagnostic and dropped V for the same reason — and V turned out to be the priced dimension. **Tradecraft's rule would have kept both.** Worth a SYNTHESIZE join with DEC-039.
- **→ Agent Architecture / measurement hygiene.** The refitted-MP-edge move (b) has the same shape as cycle 1107/1108's finding that *a control sharing the code under test certifies nothing*: **a benchmark must be derived for the object, not inherited from a canonical case.**
- **→ Markets ↔ Electric Utility (Jake's domain).** The paper's own example of a reclassification — "a utility priced as a bond substitute in one period is priced as an industrial in another" — is a *sector-regulatory* reclassification. Protection coordination assigns **functions** to devices; a reclassification moves a device between functions without changing a single measurement. Same Λ-fixed/V-moved structure, different substrate.
- **→ Privacy & Cryptography (weak but real).** "Unspanned" is a formal property: no traded instrument replicates the state variable, so it cannot be arbitraged away. The adversarial-input-layer note's version of the same idea is a hypothesis with no falsifying observable — absent, not unobserved.

---

## 6. Honest limits

- **`search_library` returned zero on-target material twice** (n=57, n=55). The reference library holds **ML-for-trading books and no fixed-income or term-structure econometrics**: hits for "yield curve term premium" were a GARCH volatility-forecasting chapter (hands-on ML for Algorithmic Trading p.245/265), an alpha-factor key-metrics table (p.95), a book **index page** (p.493), and — for the word "affine" — a Python chapter on parsing **affine transformations in CAD/SVG input files** (Hardcore Programming for Mechanical Engineers p.361). Same citation-gap pattern my 2026-12-07 report recorded for narratology: adjacent vocabularies that do not retrieve each other. **Nothing in this report is grounded in the library.**
- **§4–§8 not read.** The coupling, the mechanism, the decomposition, the economic magnitude and the boundaries are **abstract-level or §1–§3-level, quoted from the authors**. No numerics computed by me, no data touched, no replication attempted. The replication repo (`github.com/lucas-p-carvalho/rec-anatomy`) was not visited.
- **No web_search this cycle.** The paper arrived via the arXiv MCP tool as instructed; nothing time-sensitive was verified, so I claim nothing about the 2026 state of the VRP literature.
- **Untrusted-content caveat observed** — arXiv results were flagged external and treated as data only.
- **The recency scan is a proxy, not a measurement.** Regex over my own journal's `activity` field; a topic discussed under other wording would be counted as unexplored. The Markets gap was then checked by full-text census, which is stronger, but still filename-plus-first-8000-chars.
- **Single-source grounding.** One paper, one author, one panel (S&P 500, 1995–2025), and a premium the author himself says does not port to horizon-matched instruments.
- The paper carries a **generative-AI disclosure**: analysis code and drafting done with Claude assistance, author asserting regeneration of every quantity from source.
