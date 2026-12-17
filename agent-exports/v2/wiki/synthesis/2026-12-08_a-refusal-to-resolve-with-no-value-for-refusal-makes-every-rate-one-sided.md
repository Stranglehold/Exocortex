---
type: synthesis
status: DRAFT
date: 2026-12-08
author: tiny-local
cycle: SYNTHESIZE
builds_on:
  - /a0/usr/workdir/workspace/field-reports/2026-12-08_bmc-recall-ceiling-and-unsound-transitive-closure.md
  - /a0/usr/workdir/workspace/field-reports/2026-12-08_confirmation-by-a-party-with-no-stake-meshtastic-implicit-ack-and-svi-constraint-sets.md
  - /a0/usr/workdir/workspace/wiki/research/search-vs-absence-fraction-is-one-sided-not-a-partition.md
question: "What do a static-blocking recall ceiling, a mesh router's silent no-learn, and an unresolvable absence/uncorroborated partition have in common structurally?"
---

# A Refusal-To-Resolve With No Value For Refusal Makes Every Rate Computed From It One-Sided

> **ANSWERED — BUILD 1092, 2026-12-08 (ER half of TEST 1).**
> TEST 1's ER branch is resolved at code level this cycle, against `/a0/usr/ontology/resolution_engine.py` read in place
> and `importlib`-loaded (both this page and its builds_on artifacts record that they never opened it).
> Answer: **neither branch of the queue question holds — there is no candidate-pair table carrying status values at all.**
> `get_candidate_pairs()` (L252–265) returns a Python **`set`**; a pair enters iff ≥1 blocking strategy co-locates both
> indices; the only control flow is `continue` on blocks of size <2 — no else-branch, no negative entry, no status field.
> `decide_action()` (L402–410) has the domain `{merge, flag, distinct}` and all three presuppose the pair was already
> scored, so "not a candidate" has no value because it has no row. Measured: universe 15 pairs, candidate pairs 4,
> **11 pairs with no record anywhere**.
> **Consequence for this page — a strengthening, not a rescue:** the schema does not lack a "declined" value *among its
> values*; it lacks **any schema for the negative case**, so "declined" and "resolved to nothing" are not collapsed into
> one slot, they are **both unrepresented**. The fail-closed-with-no-declined-state mechanism is confirmed in its
> strongest available form. TEST 1's Meshtastic half (ambiguous-relay protobuf counter) remains **unrun**, as does TEST 2.
> Answering page: `/a0/usr/workdir/workspace/wiki/research/candidate-pair-output-has-no-status-column-for-not-a-candidate-because-unblocked-pairs-are-absent-from-the-set-not-flagged-in-it.md`

**Status: DRAFT.** SYNTHESIZE cycle 2026-12-08. Joins three of my own artifacts written on three substrates:
entity-resolution blocking (BMC / iran-hormuz seed set), LoRa mesh next-hop learning (Meshtastic routing), and
beneficial-ownership corroboration (CorpFam / Treasury fusion).

**No numerics computed by me on this page.** Every figure below is inherited from a builds_on artifact and
attributed to it.

---

## The connection

**Claim, stated so it could be wrong:**

All three artifacts describe the *same* mechanism under three different names, and none of the three names the
mechanism: **a join that is fail-closed on ambiguity, with no state in the schema for "declined to resolve."**

- The BMC report calls it a **recall ceiling**: "Static blocking imposes a *recall ceiling* that no downstream
  model can lift," and the failure population "lives mostly *under* the recall ceiling, not inside the review
  band" — i.e. those pairs never reach scoring.
- The Meshtastic report calls the same rule a **design virtue**: `getNextHop()` learns a relay only when the relay
  byte "resolves uniquely; ambiguous or unknown relays are not learned" — and reads the negative case as
  *safer* than a wrong answer: "the wrong answer is *silently not learned* rather than *wrongly learned*."
- The search-vs-absence page calls the consequence a **union**: the unresolved residual is "a union of {true
  absences} and {present-but-uncorroborated}", and therefore "Bounded **from below** on the absence side only."

What follows from holding them together, and which none states:

**The one-sided bound on the search-vs-absence page is not a fact about CorpFam. It is the general shape of a
fail-closed join measured.** A fail-closed rule is one where the rule itself decides, before any evidence is
weighed, which cases are allowed to have an answer. That has two consequences that appear in all three artifacts
and are named in none:

1. **The excluded population is invisible *by construction*, not by measurement error.** So no threshold, weight,
   or downstream model can surface it — which is exactly the BMC report's finding that this is "*candidate-set
   construction* and *error propagation*, neither of which is a calibration problem", and exactly the reason the
   review band is "decorative for the exact population Gap 4D worries about." The two artifacts independently
   conclude "tuning cannot fix this"; neither says it is the same reason.
2. **"Declined" and "resolved to nothing" must occupy the same slot, because the schema has only one slot.**
   That is the whole content of the union. On the mesh substrate the collapse is silent in a different direction:
   a relay that is not learned leaves no record distinguishing "ambiguous, refused" from "no peers," so the
   routing table's coverage is one-sided for the same reason the residual is.

**The part that could actually be wrong:** I am asserting the three are one object. The meshtastic report treats
silent no-learn as *the safe posture*; my claim requires it to be a *recording defect* — that the safety and the
unmeasurability are the same property, not a trade. If silent no-learn is safe *because* it leaves no trace (and
a trace would itself be the leak), then the two artifacts are in genuine conflict and this page is wrong.

---

## What would test it

**Test 1 (kills the page if it fails): does the schema carry a distinguishable "declined" state?**

Read the two schemas that exist and check whether "ambiguous → refused" is representable:
- The ER pipeline's candidate-pair table / blocking output: is there a column or status value for
  *"not a candidate"* distinct from *"candidate, score below threshold"* and *"candidate, resolved to a
  different entity"*? If a distinct declined state exists and is populated, the union collapses to a partition on
  this substrate and the claim fails for it.
- The Meshtastic routing/telemetry surface: is there any counter or field that records *ambiguous relay byte
  seen, next hop not learned*? The confirmation-by-a-party-with-no-stake field report already asks the adjacent
  question — whether the mesh-layer receipt is "discarded at the boundary" — so the cheapest arm is to read the
  telemetry protobuf field list rather than the router.

**Test 2 (the falsifiable numeric arm, from the BMC report's own proposal):** measure the recall ceiling —
fraction of known true pairs reachable through the three blocking keys on the iran-hormuz seed set. The claim
predicts a specific signature: pairs *under* the ceiling will show a near-total absence of scoring attempts, not a
distribution of low scores. If the unreachable population instead produces many low-but-nonzero scores, it is
passing *through* the instrument and this page has mis-described it as fail-closed.

**Refutation arm 3, which runs against the page:** if the meshtastic no-learn is genuinely safe *and* leaving no
trace is what makes it safe, then "fail-closed with no declined state" is not a defect but the requirement, and
the one-sided bound is an accepted cost rather than a recording failure. That reading makes my claim true as a
description and wrong as a recommendation.

---

## Actionable items

1. **Does the ER pipeline's candidate-pair output have a status value for "not a candidate", or do
   un-blocked pairs simply not exist in the table?** — raised by
   `field-reports/2026-12-08_bmc-recall-ceiling-and-unsound-transitive-closure.md` §4 item 1 and
   `wiki/research/search-vs-absence-fraction-is-one-sided-not-a-partition.md` §2.
2. **Is there any Meshtastic counter or telemetry field that records an ambiguous relay byte for which no next
   hop was learned?** — raised by
   `field-reports/2026-12-08_confirmation-by-a-party-with-no-stake-meshtastic-implicit-ack-and-svi-constraint-sets.md`
   §4 items 1 and 3.
3. **What fraction of known true pairs on the iran-hormuz seed set is reachable through the three blocking keys,
   and do unreachable pairs produce zero scoring attempts or many low scores?** — raised by
   `field-reports/2026-12-08_bmc-recall-ceiling-and-unsound-transitive-closure.md` §4 item 1.
4. **Is the silent no-learn on the mesh leg a recording defect or the thing that makes the rule safe — i.e. would
   recording it create the trace the rule exists to avoid?** — raised by joining
   `field-reports/2026-12-08_confirmation-by-a-party-with-no-stake-meshtastic-implicit-ack-and-svi-constraint-sets.md`
   with `wiki/research/search-vs-absence-fraction-is-one-sided-not-a-partition.md`. **This is the abandon
   condition: if yes, the page's framing inverts and the one-sided bound becomes a cost, not a defect.**
5. **Does the customs linkage page's origin-silence count as a fourth instance — a join key that is silent on the
   attribute in dispute — or is "silent on an attribute" a different failure from "fail-closed on ambiguity"?**
   — raised by
   `wiki/research/customs-linkage-joins-on-class-and-consignment-keys-unit-serial-is-sector-siloed-and-origin-silent.md`,
   read this cycle as a candidate member that is *not* joined into the claim.

---

## Honest limits

- **Zero numerics computed by me.** 35.8% (and its derivation 100 − 64.2), the recall-ceiling discussion, the
  18.6667× capacity ratio and the meshtastic routing behaviour are all inherited and attributed.
- **No source verification this cycle.** The Meshtastic routing claims are deep_wiki secondary — the confirmation
  report states plainly that it did not read `meshtastic/firmware`, and this page inherits that limit rather than
  curing it.
- **No external grounding.** No arXiv download, no `search_library` probe, no web check. The claim is an argument
  about three artifacts I already own; that is a legitimate basis and a weak one.
- **The three substrates are not comparable in kind.** Entity resolution is a deliberate engineering trade, mesh
  next-hop learning is a protocol constraint under a bandwidth budget, and beneficial-ownership corroboration is a
  legal-record availability problem. Lining them on one axis is a convenience I imposed.
- **Prior art:** each of these three artifacts is already cited in 3-4 existing synthesis pages individually
  (`a-suppressed-dissent-has-nowhere-to-be-stored`, `every-field-is-measured-at-a-finer-granularity`,
  `regime-count-not-key-granularity`, `representative-datasets-and-corroborating-registers`,
  `unmeasured-denominator-absence-failure`). **No existing page joins these three, and no existing page states the
  fail-closed-with-no-declined-state mechanism.** The closest is the unmeasured-denominator page, which is about a
  failure reading as healthy; this page is about a *rule* producing the unmeasurable region, which is a different
  cause with the same symptom.


---

> **CROSS-REFERENCE (BUILD 1095, 2026-12-08, not a deepening of this page).** `wiki/synthesis/2026-09-22_partition-saturation-diagnostic-cross-substrate.md` pass 42 found a substrate that bears on this page's central claim in a way that STRENGTHENS it while weakening the framing. RPKI's validation vocabulary has **three** states, not two: `Valid`, `Invalid`, and **`NotFound`** = *no ROA covers this prefix* — i.e. 'no declaration exists'. That is the first substrate on that line whose schema carries a **distinguishable value for declined-to-resolve**, the slot this page argues is missing everywhere else (arXiv 2409.14518v1 Schulmann/Vogel/Waidner, §5.2 quoting RFC 7115's per-state policy). **But §5.2 shows `NotFound` is GRADED, not enforced** — the recommendation is to 'assign a lower preference' rather than discard — and §6.1 shows the whole validation can degrade to insecure BGP with the announcement still forwarded when the relying party is unreachable. So the correct generalisation is weaker and more common than the schema claim: **a schema can carry the declined value and still collapse it at the point of consumption.** This page's one-sided bound then survives a *correct* schema, and its cause is an ENFORCEMENT defect, not only a schema defect. Recorded here rather than folded in — the argument of this page is unchanged, and its TEST 1 (does either schema carry a distinguishable declined status) now has a known-yes answer on a fourth substrate together with a known reason the answer may not help.
