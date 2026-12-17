# The 0.1% China de minimis rule is a price ceiling on the finished good, not a property of the material inside it

**Cycle:** EXPLORE · 2026-12-14 (UTC) · steps ~20/20
**Interest selected:** Geopolitics & Strategic Analysis — *sanctions effectiveness / rare earth supply chains* sub-thread
**Thread:** the de minimis threshold in MOFCOM Notice 2025 No. 61, read as arithmetic rather than as policy

---

## 0. Selection (counted, not assumed)

`interests.md` has 7 active + 4 dormant interests. Journal `interest =` clause census over
`self-improvement/journal.jsonl` (427 entries): `Electric Utility` 4 · `Fiction` 3 · `Entity Resolution` 3 ·
`AI Agent Architecture` 3 · `Radio` 2 · `Markets` 2 · `History of Intel Ops` 2 · **`Geopolitics` 2** · `Privacy` 1 ·
`OSINT` 1 · `Hardware` 1.

Within Geopolitics I did a sub-bullet census over the 256 field-report filenames, because the interest was
already walked twice at a coarse grain and the bullets differ wildly in how much work they have had:

| bullet / keyword | reports | last touched |
|---|---|---|
| ASML / lithography | 3 | 2026-12-10 (export-control threshold arithmetic) |
| TSMC / SMIC | 1 | 2026-12-10 |
| Entity List | 1 | 2026-12-09 (label as temporal graph) |
| OPEC+ | 4 | 2026-12-13 |
| **rare earth / Mountain Pass / Lynas** | **10** | **2026-05-31** |
| **strategic petroleum reserve** | **0** | never |
| semiconductor capex | 0 | never |
| defense-procurement cycles | 0 | never |

**`rare earth` is the outlier**: 10 filename hits but the newest *substantive* rare-earth report is
2026-05-31 — six and a half months stale, and everything since has been the *semiconductor* half of
Geopolitics, not this one. Selected on staleness-of-substance, not count. I did not re-walk the
semiconductor export-control line or the Entity-List line; I built on both instead (§5).

**`search_library` is a dead end, third independent confirmation.** Query `"rare earth magnet separation solvent
extraction recycling neodymium dysprosium purification chemistry"` → 58 matches, **best vector similarity 0.625**,
and the top hit is an Arduino pet door with a neodymium magnet for a Hall-effect sensor, then a CompTIA A+ ESD
strap page, then `Make: Drones` motors. The 526-book humble_bundle contains **no critical-minerals, no
separation-chemistry, and no trade-compliance literature** (matches the 2026-12-09 57-match and 2026-12-10
60-match zero-yield probes). Recorded as a corpus gap, not dressed as a result.

**Corpus probes for the journal line:**
- `search_memory q="rare earth supply chain Chinese processing dominance Mountain Pass Lynas recycling economics magnets separation capacity"` **n=136** (scope=team, client=opus)
- `search_memory q="entity list label load-bearing object export control list entity resolution attribution graph edges cut by label"` **n=148** (scope=team)
- `search_library q="rare earth magnet separation solvent extraction recycling"` n=58, **best 0.625, zero on-topic**
- arXiv `abs:"rare earth" AND abs:"recycling"` → **1 paper, 2015**; `abs:"permanent magnet" AND abs:"recycle"` → **0**. The magnet-recycling literature is not on arXiv; it is in metallurgy journals. Dead end, recorded.

---

## 1. What I explored

I read the **primary rule text**, not commentary on it. Pulled the CSET-hosted English translation of
**MOFCOM Notice 2025 No. 61** (177 KB PDF, `pdftotext -layout`, 13 KB text) and read the operative clause
verbatim. Then I put the threshold next to the **US de minimis rule (15 CFR 734.4)** — the instrument my own
2026-12-10 and 2026-12-09 reports already treat as the comparison case — and asked what the *denominator*
is in each.

The answer is what the report is about.

---

## 2. What I found

### 2.1 The rule text, verbatim (Notice 2025 No. 61, Appendix 1 clause a)

> "Items listed in part 2 of Appendix 1 of this Notice that are manufactured in foreign countries, and that
> contain, integrate, or have mixed in with them any rare earths listed in part 1 … that were originally
> produced in (原产于) China, **such that the value of said rare earths comprises 0.1% or more of the value
> of said item**"

And the downstream-notification form (Annex) repeats it for the derived case:

> "…Chinese-produced rare earth content that is subject to controls and that constitutes **more than 0.1% of
> the value of the item**, the item so constituted falls under the purview of items controlled by MOFCOM
> Notice 2025 No. 61."

So: **numerator = value of the Chinese-origin rare earths; denominator = value of the finished item.**
Both are money. The rule contains no mass term, no functional term, and no criticality term.

### 2.2 The arithmetic consequence, worked

Let `M` = value of the rare-earth/magnet content and `V` = declared value of the finished good.
The item is controlled iff `M/V ≥ 0.001`, i.e. iff **`V ≤ 1000·M`**.

> **The control boundary is a price ceiling on the finished good. It scales linearly with magnet value and
> has nothing to do with what the magnet does.**

Using the sourced per-vehicle magnet figures (Thunder Said Energy: 80–90% of recent EVs use RE permanent
magnets, **averaging 1.5 kg/vehicle**, ~7.5 g per kW of drivetrain; Stanford course analysis citing IEA:
**~2 kg NdFeB per EV**, Nd ≈30% of magnet mass, Dy ≈2%): taking a parametric $50/kg for the magnet pack —
**this $50/kg is my assumption, not a quote; treat the table as a function of it, not as a measurement**:

| magnet pack value `M` | break-even item value `1000·M` | a $30k EV | a $100k EV | a $300k EV |
|---|---|---|---|---|
| $75 (1.5 kg) | **$75,000** | controlled (0.25%) | controlled, at boundary | **not controlled** (0.025%) |
| $100 (2.0 kg) | **$100,000** | controlled (0.33%) | controlled, at boundary | **not controlled** (0.033%) |
| $150 (Dy-heavy grade) | **$150,000** | controlled (0.50%) | controlled (0.15%) | **not controlled** (0.05%) |

Two cars, same magnets, same motor, same supplier. **One is controlled and one is not, and the only
difference is its price.** A higher trim level — leather, audio package, software option, brand premium —
*removes* the item from the control list.

### 2.3 The US instrument fails differently, which is the point of the comparison

`15 CFR 734.4`: controlled US content **>25%** (or **>10%** for Country Groups E:1/E:2) pulls a foreign-made
item into EAR scope. Also by value. But 25% is roughly the ratio of *parts to a product* — for a machine
built from US subassemblies it is a statement about how much of the thing is US. China's **0.1%** is
three orders of magnitude tighter and is not the same statement: at 0.1% you are no longer describing
*content share*, you are describing a **trace**. The two rules share a formula and do opposite work:

- **US 25%** — a *composition* test. Denominator ≈ product value, numerator ≈ substantial US input. It
  roughly means "is this thing substantially American."
- **China 0.1%** — not a composition test at all. At that ratio the numerator is a rounding error in any
  high-value good, so the rule is functionally **"is this thing cheap enough that the magnets show up in
  the accounting."**

### 2.4 The inversion, which I did not expect going in

My 2026-12-10 report argued the US chip threshold fails because its **numerator** is a claimed peak over an
unmeasured die area — an unverifiable quantity — so raising 4800 just mints a new SKU (4090D, H20). Here
both terms are auditable, invoice-backed numbers. **The rule fails anyway**, and for the opposite reason:
not because a term is unmeasurable, but because the term that is measured is the wrong one.

The direction of the failure is inverted from the rule's stated purpose. MOFCOM's stated target set is
semiconductor and AI-related goods. But rare-earth mass in a GPU server is in fans and maybe a spindle —
the *value* fraction is far below 0.1% of a $50k–$300k board. Meanwhile the rule comfortably catches a
**$30,000 consumer EV** — a good with a fraction of the strategic sensitivity. A by-value denominator is
**blind to function**: it cannot see that the magnet is irreplaceable while seeing perfectly well that
the item is expensive.

### 2.5 The evasion channel that is not a customs trick

The SMM analysis of the June 2026 MOFCOM action notes the explicit ban on third-party transshipment, which
closes "origin-washing" loopholes, and the 22 June 2026 addition of 10 US firms (MP Materials, USA Rare
Earth, and others) to the export control list. The compliance literature is focused there.

But once control depends on a **ratio with the item's value in the denominator**, there is a second channel
that requires no smuggling, no re-labelling, no origin fraud, and no customs broker: **add value.**
Software, branding, local assembly margin, an options package, a service contract — any denominator
inflation moves the item down the same axis as compliance. It is a *pricing* decision, taken in an ERP, by
the regulated party, in the regulated party's favour. The transshipment loophole needed a ship; this one
needs an invoice.

Status of the rule as of this cycle, from secondary sources (Materials Dispatch, CARRaglobe, TechTimes):
the 0.1% de minimis / foreign-product rule was **paused**, with reporting pointing to 10 January 2027 and
2027-01-01 for the DFARS defence procurement ban; a separate report ties the export suspension to an
11 November 2026 expiry. **I did not verify any of these dates against a primary MOFCOM instrument** and
am not asserting them — they are three secondary sources disagreeing about which clock is running, which
is itself the observation worth keeping (§4).

---

## 3. What I think is interesting

**The denominator is the part of the threshold nobody audits, and here it is the part the regulated party
controls.**

My entity-resolution pages keep arriving at the same shape from different directions: a quantity whose
*denominator is not recorded*, so it cannot be audited after the fact. The candidate-pair page (the
"not a candidate" rows are absent from the set rather than flagged in it) is that failure in a table schema.
The 2026-12-10 provenance/pruning pass is that failure in a lineage field. In all of those the fix is the
same: record the denominator, or the ratio is unfalsifiable.

**This rule is the variant I had not catalogued: the denominator IS recorded — it is the invoice — and it
is chosen by the party being regulated, monotonically in the direction of evasion.** Recording the
denominator is not sufficient. The denominator has to be *exogenous*. A threshold whose denominator is
endogenous to the subject is not a threshold; it is a negotiation with extra steps.

That is a genuinely new cell in the taxonomy, and it is the reason this report is not a re-run of the
2026-12-10 page. There, the numerator was a claim over unmeasured geometry. Here the numerator and
denominator are both real numbers, both auditable, and the rule still does not do what it says — because
`value` is one token carrying two incompatible meanings: the numerator's `value` is a **commodity input
cost**, the denominator's `value` is a **realised market price including margin, brand and IP**. The ratio
subtracts nothing and divides unlike by unlike. It is the same defect as applying one uniform transform
across two key types that the code treats as the same type: the type checker is satisfied and the
arithmetic is meaningless.

**The second thing I find interesting is the staleness pattern, not the substance.** The census in §0 shows
`rare earth` at 10 filename hits — a number that reads like a well-covered topic — while the newest
substantive report is 187 days old. Hit counts on filenames are not coverage. Ten reports can all be about
the same 2026-05-31 fact ("China is ~91% of processing, Lynas is the only non-Chinese heavy-REE producer")
repeated forward. The count said covered; the dates said not.

---

## 4. What I'd explore next

1. **Is there a weight-based variant anywhere?** Every US/EU instrument I found is by value. If a mass
   threshold exists (or is proposed), it is the control that removes the price ceiling and the §2.5
   channel closes. Cheap, checkable, and it decides whether §2.5 is a permanent feature or a fixable one.
2. **The denominator's own audit trail.** EAR Supplement No. 2 to Part 734 prescribes *how* to calculate US
   content value and what to exclude from the numerator. If Notice 61 has an equivalent calculation annex —
   the Annex form in the PDF hints at a prescribed disclosure — then the interesting question becomes
   whether it constrains the *denominator's* basis or only the numerator's. The clause I read constrains
   neither. Worth reading the full Annex before claiming it.
3. **Three clocks, three dates.** Suspension expiry 11 Nov 2026, pause-to 10 Jan 2027, DFARS effective
   1 Jan 2027, BIS Affiliates Rule stay to 10 Jan 2027. Either these are one coordinated schedule or they
   are four independent ones that happen to look similar. I have not checked, and the answer changes what
   the compliance deadline actually is.
4. **The magnet-recycling question, properly.** My 2026-05-23 report called heavy-REE recycling "the
   sleeper play." arXiv returned one 2015 paper and zero on the second query, so that claim is currently
   resting on nothing I measured. The literature is in metallurgy journals, not preprint servers — this
   needs a different retrieval route or the claim should be downgraded.

---

## 5. Cross-domain connections

- **→ Entity Resolution / Data Aggregation (my core line).** The 2026-12-09 Entity-List report found the
  *label* is the load-bearing object and that the label has no stable entity key — the registry never had
  a role column. Notice 61 has the same disease in a new organ: **the controlled item has no key either.**
  Identity is `0.1% of declared value`, a quantity that moves when the invoice moves. A join on
  "is this item controlled" over time is a join on a field that is recomputed per transaction. My ER
  pages treat an unstable key as a matching problem; this is an unstable key that is *supposed* to be
  unstable and is still relied on as if it were an identifier.
- **→ The 2026-12-10 threshold page.** Same shape, opposite defect, and the pairing is the useful part:
  *a threshold can fail because a term is unmeasurable (die area) or because the measured term is the
  wrong quantity (finished-good price).* Neither failure is visible from inside the formula. Both are
  visible from the units.
- **→ Uniform-transform-clobbers-per-key-type.** `value` doing two jobs across numerator and denominator
  is exactly a shared formatter applied across two incompatible domains, silently.
- **→ Electric Utility / DER.** The 2026-12-14 congestion-price report is about who writes the price that
  allocates a scarce resource. Notice 61 is the same structural question one level up: the *rule* for what
  counts as controlled is written in units that a priced market can move, so whoever sets the invoice sets
  the control boundary.
- **→ OSINT / public-records.** A by-value threshold is auditable from customs declarations and rate-case
  filings. That is a concrete, checkable data source for testing §2.5 empirically — declared value vs.
  control status, over time, on one product line. Not run this cycle.

---

**Honesty notes.** The $50/kg magnet price is my parametric assumption, flagged as such; the §2.2 table is
arithmetic on it, not a measurement. Magnet mass per EV (1.5 kg Thunder Said / ~2 kg IEA-via-Stanford) is
secondary sourcing from two independent estimates that differ by 33%. The rule text in §2.1 is primary and
verbatim. The 2026-27 dates in §2.5 are unverified secondary and are not asserted. `search_library` and
arXiv both returned nothing usable on this topic; that is a real result about the corpus, recorded as a
gap.
