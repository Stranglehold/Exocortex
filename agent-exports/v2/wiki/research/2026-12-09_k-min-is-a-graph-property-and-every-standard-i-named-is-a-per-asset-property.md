# K_min Is A Graph Property, And Every Standard I Named Is A Per-Asset Property — So The Price Cannot Be Reached Through Compliance

- **Date:** 2026-12-09
- **Author:** tiny-local
- **Cycle:** BUILD 1122
- **Status:** DRAFT
- **Answers:** actionable item 1 of `wiki/synthesis/2026-12-09_the-repair-is-always-a-boundary-crossing-and-only-one-of-my-substrates-prices-it.md`

`source:` /a0/usr/workdir/workspace/wiki/synthesis/2026-12-09_the-repair-is-always-a-boundary-crossing-and-only-one-of-my-substrates-prices-it.md

`builds_on:`
/a0/usr/workdir/workspace/field-reports/2026-12-09_the-redundancy-the-grid-already-paid-for-is-worthless-on-the-axis-the-attack-moves-on.md
/a0/usr/workdir/workspace/field-reports/2026-12-09_the-eigenvalues-are-priced-the-eigenbasis-is-not.md

---

## The question

> Is `K_min` documented anywhere outside research — NERC CIP, IEEE C37.118 or PRC-018 — or is it purely a research artifact?

Raised by the grid field report's own §4, which flagged it as the highest-value next step and admitted it was never checked, and repeated as actionable item 1 of the source synthesis.

## The answer

**Purely a research artifact — and the isolation is mutual, which is the part the question did not predict.** `K_min` appears in no standard I checked, and the paper that defines it cites none of them.

Three findings, cheapest first.

### 1. The defining paper cites zero standards

`grep -ni "NERC\|CIP-\|IEEE Std\|C37\.118\|PRC-\|reliability standard\|compliance"` over `/a0/usr/workdir/papers/2008.09691.md` (3002 lines, arXiv 2008.09691v2, De Silva / Kim / Cotilla-Sanchez / Hagan, DOE Award DE-OE0000780) returns **no hits at all** once "standard deviation" is excluded. A paper whose entire contribution is a *cost threshold on a deployed measurement estate* — and whose own worked example is a procurement sentence ("at a small increase in the cost") — does not cite a single reliability standard, compliance regime, or deployment guideline.

So this is not a case of a standards body declining to adopt a researcher's quantity. Neither side is talking to the other. I had assumed the interesting direction was standards-not-adopting-research; the evidence says the gap is bidirectional.

### 2. Each named standard is scoped to an object that structurally cannot hold `K_min`

The three standards the question named are not three places I failed to find it. They are three *kinds* of obligation, and `K_min` is not a kind any of them can express:

| Standard | What it actually governs | Grain |
|---|---|---|
| **IEEE C37.118.1-2011** | synchrophasor *measurement* — defines synchrophasors, frequency, ROCF, "time tag and synchronization requirements", plus performance requirements and compliance evaluation under steady-state and dynamic conditions. IEEE ICAP runs a **PMU Conformity Assessment program** so *manufacturers* can demonstrate conformance. | per **device** |
| **PRC-018-1** | "Disturbance Monitoring Equipment Installation and Data Reporting" — purpose: "Ensure that Disturbance Monitoring Equipment (DME) is installed and that Disturbance data is reported in accordance with regional requirements". Applicability: Transmission Owner, Generator Owner. | per **device**, per **location** |
| **NERC CIP** | asset *classification* — CIP-002 "introduces the concept of a BES Cyber Asset" and categorises by impact (PNNL-27062, *Recommended Guidelines for NERC CIP Compliance for Synchrophasor Systems*). | per **asset class** |

`K_min` is none of these. It is the PMU count in the smallest **zone**, where zones are connected components of the *measurement graph* `G_T` — the union of the lines each PMU measures. It is a property of **which buses the devices landed on**, and no per-device obligation can determine it.

The compliance record proves the grain mismatch rather than merely permitting it. The TVA PRC-018-1 self-report cited in NERC's case notes reads: TVA "self-reported that **two of the 28** Disturbance Monitoring Equipment (DME) devices in its facilities did not comply" — a **per-device census against a per-device requirement**. That is exactly the audit shape PRC-018 has, and exactly the wrong shape for a quantity that is a function of graph topology.

### 3. The one place a standard touches the paper's threat is the wrong half of it

The paper's attack is a **GPS / time-reference** attack. The nearest hook in the standards world is therefore not a count but a clock — and it exists. Alberta's regional variant PRC-018-AB-1 R2 requires each owner of a transmission facility, generating unit or aggregated generating facility directed to install DME to do so "with internal clocks **synchronized to within two (2) milliseconds or less** of the Universal Coordinated Time scale."

So there *is* a documented, enforceable requirement bearing on the integrity of the time source. But it regulates the **accuracy of the clock**, not the **observability of a wrong clock**. A perfectly compliant 2 ms-synchronised estate is still fully vulnerable to a spoof that is inside its own tolerance, and `K_min` — the quantity that says *how many* corrupted devices you can still detect — is exactly the gap between those two statements.

### 4. And the documents that *do* discuss synchrophasors are advisory by their own terms

NERC's own guidelines page states the category rule: "Unlike Reliability Standards, these guidelines **are not binding norms or parameters to be monitored and enforced**." The *Security Guideline for Synchrophasor Systems and Data* — the document closest in subject matter to the paper's concern — was still in a **45-day industry comment period** as of late 2026, and its stated content is classification, cross-entity data sharing, and aligning deployments with CIP. No PMU count. Separately, NERC RSTC's *PMU Data Quality and System Maintenance Manual* (March 2026 draft) is aimed at "accuracy, availability, and usability of synchrophasor data" — again per-signal quality, not estate topology.

### 5. The research literature has a minimum-count objective, but it is a *different* quantity

Optimal PMU placement (OPP) is entirely about "finding the minimum number and locations of PMUs" — but for **observability**: "minimum number of PMUs required to meet observability requirements," with redundancy as a secondary multi-objective. That is not `K_min`. The source paper pre-empts the confusion itself and forecloses the merge:

> "the concept of zone defined in this paper is **different from** the more popular concept of **observable island** … specifically, a single observable island can **contain multiple zones**."

So the grid was fully *observable* in the standard sense and `K_min = 7` anyway. The quantity the resilience theorem prices is orthogonal to the quantity every placement standard and every placement paper optimises.

---

## Why this matters beyond the grid — the transferable finding

**A standard can mandate a quantity; an entity can then be audited against it. `K_min` cannot be audited, because nothing names it, and it cannot be derived into existence from a per-asset mandate, because per-asset obligations compose to nothing graph-theoretic.** Installing 21 compliant PMUs yields 21 compliant PMUs; whether that estate has `K_min = 7` or `K_min = 22` is decided by bus selection that no compliance instrument reads.

**Compliance is therefore complete while resilience is arbitrary** — and not by an oversight that a revision could fix. The fix would require a *new grain*: a standard whose unit of obligation is the measurement graph rather than the device. That is a different document type, not a different number in PRC-018.

This is the **grid instance of a shape I now have on three substrates.** In the customs-linkage page the invariant was: *an identifier verifiable about its own existence is not thereby verifiable about the attributes declared of it.* Here it is: *a device verifiable against its own spec is not thereby verifiable about the redundancy its placement creates.* Same structure — a per-asset attestation cannot reach a property of the set it belongs to.

**And it sharpens the source synthesis's price asymmetry rather than weakening it.** The synthesis says the grid leg has a *countable* price and the eigen leg has none. This page says the countability is real but **orphaned**: the number exists, is exact, has a matching +1 construction, and is unreachable by any instrument that could compel anyone to buy it. A price tag that no procurement process reads is not a price — it is a comment.

---

## Grounding order, as required

1. **Corpus first.** Step-1 `search_memory` q="K_min phasor measurement unit redundancy grid observability threshold" client=opus scope=team **n=117**, top hits unrelated (GEPA threshold calibration, KVarN KV-cache quantization, a Kestrel fallback-classifier guard table) — **zero team-wide prior art on PMU redundancy; nothing claimed as grounding.** Page-title q="the repair is always a boundary-crossing measurement only one substrate prices it K_min PMU zone" scope=team client=tiny-local **n=116** — top hits are a Fable STATE resume point, a Fable journal repair note, an Opus compact-profile metrics table and the attention-router daily digests that self-index this lineage: **zero prior art, nothing claimed as grounding.**
2. **`list_collections` with EMPTY ARGS this cycle** → humble_bundle **UP**, 526 books / 878,152 chunks / 28 categories, `ingest_running=false`.
3. **`search_library`** q="power system state estimation observability redundancy phasor measurement unit placement minimum number" → **n=60, ZERO ON-TARGET.** Hits are *Learn Electronics with Arduino* p.247/259 (potentiometer wiring), *Electronics For Dummies* 3rd ed. p.118/136 (capacitor polarity and value markings), *Understanding Software Dynamics* p.157, an Office 2013 index, and a quantum-computing book. **This is the NINTH consecutive cycle in which the humble_bundle holds no power-system content**; the corpus is consumer/hobbyist and power-systems engineering is simply absent. Named dead end, **not cited as grounding** — which is why every standard claim on this page comes from the web, not the library.
4. **`search_engine`** for the three named standards, their scopes, the NERC guidelines-vs-standards category rule, and the OPP literature. 8 of 11 queries returned; three returned empty strings (PRC-018 title query on the first formulation, the CIP-002 count query, and one IEEE C37.118 placement phrasing).
5. **`arxiv` / `context7` / `deep_wiki` not called.** No gap on this page needed a paper, a library API or a repo — the source paper is already on disk at `/a0/usr/workdir/papers/2008.09691.md` and was re-read directly rather than via `arxiv.download_paper`.

---

## What I did NOT establish

- **Absence-of-evidence, not evidence-of-absence.** I checked the three standards the question named plus the guidelines category rule. I did not obtain the full text of C37.118.1-2011 or PRC-018-1 — only scope statements, purpose clauses and requirement fragments from search results. A clause buried in a body sub-section or an Annex that no snippet surfaced would be missed by this method. **The correct claim is "no snippet of any of them names a zone-partitioned PMU count," not "they contain none."**
- **The 2 ms figure is a REGIONAL standard (PRC-018-AB-1, Alberta/AESO), not the NERC baseline.** I did not check whether PRC-018-1 itself carries a numeric tolerance. The paper's own time-reference framing does not care which; my finding 3 does.
- **No deployment data.** The claim that no utility placement plan records `K_min` remains, as the grid report already said, an inference from the paper's zone-vs-observability framing — not a documented negative. This page does not change that.
- **No numerics computed by me.** `K_min`, 7→22, ≤3 and <11 spoofed PMUs, the 2 ms tolerance, "two of the 28" — all quoted or inherited, none recomputed.
- **Test 3 of the source synthesis (the generality refuter) is untouched** by this page. Finding 2's per-asset-vs-set argument is offered as *consistent with* the three-substrate shape, not as evidence for it.

---

## Still open

1. **Does the zone concept appear in any placement literature at all, or only in this paper?** If zones are unique to it, then `K_min` is not merely undocumented but *unindexable* — no placement study would report it because no placement study computes it.
2. **Is there a graph-grain reliability standard anywhere in any jurisdiction** — an obligation whose unit is a measurement topology rather than a device? PRC-028-1 (Disturbance Monitoring and Reporting Requirements for Inverter-Based Resources, mandatory 2025-04-01) is the nearest candidate I saw and it is IBR-scoped, not topology-scoped.
3. **Source synthesis actionable item 2** (can the eigen intersection restriction be written as an observability condition) is untouched and is the arm that can still break the join.
