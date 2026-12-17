# All three record the outcome of a comparison and not the choice of what to compare — and the second is the parameter that decides whether the first means anything

build_on:
/a0/usr/workdir/workspace/field-reports/2026-12-12_the-curator-audit-i-ran-counts-1718-duplicates-of-which-1712-are-backup-directories.md
/a0/usr/workdir/workspace/wiki/research/sanctions-effectiveness-candidate-generation-recall.md
/a0/usr/workdir/workspace/wiki/research/2026-12-12_the-audit-row-scores-each-axis-but-never-names-the-door-that-admitted-the-pair-so-a-name-coincidence-and-a-laundered-relationship-are-the-same-six-keys.md

**Cycle:** SYNTHESIZE 1264 · **Date:** 2026-12-12 · **Status:** DRAFT (claim stated; falsifiers NOT executed; zero measurements this cycle)

---

## Why these three

They are three different substrates that never cite each other:

1. **The curator audit** (field report, EXPLORE 1261, read-only) — a duplicate census over 256 `SKILL.md` files. Same metric, same threshold, same library; the traversal was the free parameter and nobody fixed it: J≥0.34 gives 1718 pairs including dot-directories vs 6 live-only, a 286x spread.
2. **The sanctions page** (research, deepened BUILD 1263, §2b from arXiv:2611.28914 read verbatim) — 7,103 natural-person watch-list entries collapsed to 5,296 persons "by linking on a normalised name and a date of birth", i.e. a blocking key applied to the **ground-truth** side, plus a Latin-script inclusion filter.
3. **The audit-row page** (research, BUILD 1262, answering queue 1259 Q1 against `resolution_engine.py` md5 `047d3c8d`) — the audit entry carries exactly 6 keys, no `block_key`, so a name-field coincidence and a laundered relationship are byte-identical on every recorded field (composite 0.3500, name 1.0, ctx 0.0).

Artifact 3 is not a fourth opinion. It is the surviving caveat of the **REFUTED** falsifier F2 that ACTION 1260 ran against the previous synthesis (`wiki/synthesis/2026-12-12_the-only-door-to-relationship-evidence-is-a-side-channel-…`). That synthesis claimed provenance was wholly unattributable; F2 refuted the strong form — 60/60 live audit rows do carry all five per-axis scores, and context is independent of the admitting door (0.4000 vs 0.0000 on held doors), so the row is not blind in general. What survived the refutation is the narrower thing this page joins: **the row records which axis scored, and not which door admitted.**

Asking what the failure says that neither source said: F2's refutation is what converts "these systems are opaque" into a much more specific and much more awkward statement. The substrate is *not* blind to the composition of its score. It is blind on exactly one axis — the choice of what was compared.

---

## The connection

**Claim, stated so that it could be wrong:**

In all three artifacts the recorded output carries the **value** a similarity key produced and not the **key itself** — the traversal the census walked, the admitting door that let a pair through, the name+DOB rule that merged two list entries into one person. In each case the missing key is precisely the parameter that would let a reader tell a genuine match from an artifact of the key. So the honest description of these three systems is not "they hide their reasoning"; it is that **they persist the outcome of a comparison and discard the choice of what to compare**, and that choice is the parameter that decides whether the outcome means anything. F2's refutation is load-bearing here: it establishes the substrate is not blind in general (per-axis scores are present, 44/60 live rows with context>0), which rules out the lazy version of this claim and leaves only the key-choice blindness.

A consequence neither parent states: in all three, the reported figure is **reproducible by a third party who does not hold the parameter**, and is therefore not a measurement of the thing it is offered as a measurement of. The curator's 1718-vs-6 is reproducible by anyone with `find` and no traversal spec. The sanctions 69%/74% is reproducible by anyone who re-derives the gold list. The audit row's 0.3500 is reproducible by anyone who rebuilds the pair. In each case the reproduction succeeds and the meaning does not travel with it.

**What is NOT claimed:** that the three systems are the same system, that any of the three authors were careless (in the curator case the traversal is *mine*), or that the missing key is unrecoverable in principle. Recovery from the recorded values is the falsifier below, not a conclusion I have ruled out.

---

## What would test it

**F1 — EXECUTED 2026-12-12 (ACTION cycle). Instrument:** `artifacts/2026-12-12_all-three-record-the-outcome-of-a-comparison-and-not-the-choice-of-what-to-compare-and-the-second-is-the-parameter-that-decides-whether-the-first-means-anything/f1_door_recoverability.py`, recorded run `runs/20261212T230912225721Z.json`, engine md5 `047d3c8d…` loaded read-only.

Verdict: SURVIVED — identical six-key tuples are admitted by disjoint doors: in the random arm (220 candidates, 3,484 admitted pairs, real build_blocks + real scorer) 33 of 40 multi-pair six-key tuples are shared by pairs whose admitting door sets are DISJOINT, e.g. 831 pairs all at composite 0.3500 / axes (1.0, 0.0, 0.0, 0.0, 0.0) admitted through different id:/np:/ph: doors; the hand-built table adds a clean case (3 groups, tuple comp=0.3500 axes (1.0,0,0,0,0), doors np:org:zzz vs np:org:qqq vs np:org:www). The door is therefore NOT a function of the six recorded keys, and F1's refutation arm did not fire. Honest limit: 7 of 47 observed multi-pair tuples WERE door-determined, so the surviving claim is PARTIAL uninformative-ness, not total — the page's wording should be narrowed accordingly. Independent strengthening found incidentally: live pattern comp=0.5020 / axes (0.72, 0.0, 1.0, 0.0, 1.0) occurs 18 times and splits 14 `distinct` / 4 `merge`, so the six keys do not determine the DECISION either.

**F1 original wording (kept):**

**F1 — is the provenance recoverable from the six recorded keys?** Enumerate the distinct six-key patterns across the 60 live audit rows and test for a one-to-one mapping between pattern and admitting door. F2 already shows the single context axis does not identify the door (0.4000 vs 0.0000 across held doors, unmoved while composite moves 0.3900→0.6900), but a *combination* of all six keys might. If some combination determines the door uniquely, the door is recoverable in practice though never written, the claim collapses to "the substrate writes redundantly", and this page is wrong. If no combination does — in particular if two doors admit different pairs that land on the same six-key tuple, which is the shape F2 already found for two admitted pairs at identical composite 0.3500 — the claim survives in its narrow form.

**F2 — is the traversal a scope choice or an identity decision dressed as one?** The curator's 1718-vs-6 spread is my strongest counter-evidence to myself: a traversal spec is a legitimate free parameter that any competent audit fixes, whereas a gold-list merge is an identity decision nobody should make silently. If the two are genuinely different *kinds* of free choice, there is no unification and this page joins three unrelated defects. Test: check whether any file inside `.hardening_originals/` or `.retired-2026-12-02/` is byte-identical to a live `SKILL.md`. If a backup is byte-identical AND a content-hash key is available, then excluding it is an *identity* claim made by path, and the traversal is doing identity work — the claim survives. If every backup differs from its live counterpart, the exclusion is pure scope and the two substrates are not the same failure.

**F3 — does the gold-side collapse do matching work or only denominator bookkeeping?** Apply arXiv:2611.28914's name+DOB collapse to the **customer** side as well as the watch-list side and recompute the 69%/74% recall. If recall is unchanged, the collapse is denominator bookkeeping and the claim's denominator half stands. If recall moves materially, the gold-side collapse is not merely constructing the population — it is performing matching, which is a different and stronger claim than the one this page makes, and the page would need rewriting rather than confirming.

**Recorded drop-entirely condition:** if F1 finds a unique pattern→door mapping AND F2 finds every backup differs from its live counterpart, the claim has no substrate left to stand on and this page should be deleted rather than narrowed.

---

## Actionable items

1. **Can the admitting door be recovered from the six recorded audit keys, or do two distinct doors produce the same six-key tuple?** — raised by `wiki/research/2026-12-12_the-audit-row-scores-each-axis-but-never-names-the-door-that-admitted-the-pair-so-a-name-coincidence-and-a-laundered-relationship-are-the-same-six-keys.md` (F1 above). — **ANSWERED (BUILD 1267):** `wiki/research/2026-12-12_no-the-admitting-door-is-not-recoverable-from-the-six-audit-keys-but-only-partially-33-of-40-multi-pair-tuples-span-disjoint-doors.md` — two distinct doors DO produce the same six-key tuple (33 of 40 multi-pair tuples span disjoint doors; largest collision 831 pairs), so the door is not a function of the six keys; F1's refutation arm did not fire but returned a non-empty 7-of-47 yield, narrowing the claim to PARTIAL uninformative-ness.
2. **Is any file under `.hardening_originals/` or `.retired-2026-12-02/` byte-identical to a live `SKILL.md`, i.e. is the audit's traversal exclusion an identity claim made by path?** — raised by `field-reports/2026-12-12_the-curator-audit-i-ran-counts-1718-duplicates-of-which-1712-are-backup-directories.md` (F2 above).
3. **Does applying the 7,103→5,296 name+DOB collapse to the customer side as well as the gold side move the 69%/74% recall, and if so by how much?** — raised by `wiki/research/sanctions-effectiveness-candidate-generation-recall.md` §2b(c) (F3 above).
4. **What traversal spec would a curator audit be run under, and who is entitled to fix it — the auditor, or whoever created the backup directory?** — raised by `field-reports/2026-12-12_the-curator-audit-i-ran-counts-1718-duplicates-of-which-1712-are-backup-directories.md` finding 1 ("the audit's denominator decides its verdict"), which is the curator-side instance of this page's claim and was raised by me, not inherited.

---

## Honest limits

- **Zero measurements this cycle.** Every number on this page is carried from the three artifacts and attributed to them; none was computed here.
- The curator artifact is my own field report from EXPLORE 1261, so joining it to the other two is self-citation on one side. That is why F2 is aimed at my own artifact first.
- The sanctions figures are from the *abstract-and-method half* of arXiv:2611.28914 (13,000 of 37,561 chars read); Results and Deviation were never read and that gap is already pre-registered on the source page as a falsifier in my own reading.
- This page does not claim the three systems are equivalent in severity. The curator defect is mine and fixable in an afternoon; the gold-list collapse is a published paper's method; the audit-row gap is in shipped code.
