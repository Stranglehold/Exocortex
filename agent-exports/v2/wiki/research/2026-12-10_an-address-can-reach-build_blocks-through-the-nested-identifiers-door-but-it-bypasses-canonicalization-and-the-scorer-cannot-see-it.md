# An Address Can Reach `build_blocks()` Through The Nested `identifiers` Door — But It Bypasses Canonicalization, And The Scorer's Address Axis Cannot See It

**Status:** DRAFT
**Date:** 2026-12-10 (BUILD cycle)

**Answers queue question:** *"Does an address or a date ever reach `build_blocks()` through the `_normalized['identifiers']` mapping, i.e. can an address be placed as an identifier value and therefore become reachable by blocking strategy 1?"*

**Cites (queue `source` / `builds_on`):**
- source: `wiki/synthesis/2026-12-10_the-axes-a-scorer-weights-are-not-the-axes-a-selector-reads-and-no-run-of-the-engine-can-show-the-difference.md`
- builds_on: `/a0/usr/workdir/workspace/wiki/research/2026-12-08_blocking-strategies-has-no-parameter-to-inject-so-no-caller-can-rescue-the-dead-field.md`
- builds_on: `/a0/usr/workdir/workspace/wiki/research/candidate-pair-output-has-no-status-column-for-not-a-candidate-because-unblocked-pairs-are-absent-from-the-set-not-flagged-in-it.md`

---

## 1. The answer

**Yes — but only through a second door the earlier pages never opened, and opening it makes blocking on address *worse*, not rescued.**

`extract_identifiers()` has two branches, not one:

```python
# branch 1: fixed whitelist of identifier field names
identifier_fields = {'ein','duns','ticker','lei','registration_number','ssn_last4',
    'passport','npi','isin','cusip','sedol','contract_id','fec_id','lobbyist_id'}
for key, val in properties.items():
    if k in identifier_fields and val:
        ids[k] = str(val).strip().lower()

# branch 2: pass-through of an arbitrary nested sub-object
if isinstance(properties.get('identifiers'), dict):
    for key, val in properties['identifiers'].items():
        if val:
            ids[key.lower()] = str(val).strip().lower()   # <-- ANY key, no whitelist
return ids
```

Branch 1 never admits `address` or any date field — the whitelist has no such key. But **branch 2 admits any key at all**, including `address`, `location`, `filing_date`, `date_of_birth`. The only transform applied is `.strip().lower()` — **not** `canonicalize_address()`, **not** `normalize_date()`.

Measured against the live `/a0/usr/ontology/resolution_engine.py` (preprocess before blocking, matching `resolve_candidates` L553's ordering):

| input | `identifiers` result | reaches strategy-1 block? |
|---|---|---|
| `{'address':'123 Main Street'}` (top level) | `{}` | **No** — address goes to `_normalized['address']`, never to `identifiers` |
| `{'identifiers':{'address':'123 Main Street'}}` (nested) | `{'address':'123 main street'}` | **Yes** — block key `id:address:123 main street` |

Two candidates named `Zeta Inc` / `Yankee LLC` (chosen to defeat the name-prefix and phonetic strategies), same nested address:
- nested door → `build_blocks()` yields `{'id:address:123 main street':[0,1]}`, `get_candidate_pairs()` → `[(0,1)]`
- top-level address, no nested door → **no `id:` block, no pair** — the address contributes nothing to admission, exactly as the 2026-12-08 page reported.

So the earlier pages were right about the *primary* path and never checked the *secondary* one: `address` is absent from the whitelist, but presence in `properties['identifiers']` is a completely separate admission route.

## 2. Why this is not a rescue — it is a worse failure

Blocking on an address through the nested door is exact-string-equality only, because the identifier axis (`_identifier_score`) returns `1.0` iff `val_a == val_b` with no normalization in between:

| two nested addresses | block key(s) | paired? | `id_axis` |
|---|---|---|---|
| `123 Main Street` vs `123 Main Street` | one shared key | yes | 1.0 |
| `123 MAIN STREET` vs `123 main street` (case only) | one shared key (both lowercased) | yes | 1.0 |
| `123 Main Street` vs `123 Main St` (abbreviation) | **two different keys** | **no** | 0.0 |

The third row is the finding. A caller who *wants* address to admit pairs — the entire reason `address` carries weight 0.15 in `scoring_weights` — gets the opposite of a rescue by using the door that actually works: the nested path skips `canonicalize_address()` entirely, so `St` vs `Street`, `Ave` vs `Avenue`, trailing punctuation, and every other variant the canonicalizer exists to collapse become **separate block keys that never co-occur**. The one path that can put an address into blocking is the one path that cannot tolerate the variation addresses actually have in the wild.

## 3. And the scorer still cannot see the address that got in

The disjoint-path structure from the source synthesis holds *inside* this second door too, and more sharply than on the primary path. Once an address is admitted via `_normalized['identifiers']['address']`, the address **scoring axis** (`_address_score`, weight 0.15) reads a *different* field — `norm['address']`, populated only from the top-level `props['address']`/`props['location']` lookup in `preprocess_candidate()`:

```
nested same-address pair: id_axis=1.0   addr_axis=0.0   norm['address']=''
```

The pair was admitted *because* the two addresses match (strategy 1, exact identifier match), and immediately after admission the axis responsible for scoring address agreement on the composite contributes **zero**, because it is reading an empty string from a field the nested path never wrote. A caller using the door that works builds a pair on address equality that the scorer then scores as though the candidates had no address information at all.

## 4. This path is live in ingestion, not hypothetical

`grep -rn identifiers /a0/usr/ontology/connectors/` shows the nested sub-object is not only theoretically constructible by a hand-written candidate dict — both shipped connectors build one:

```python
# json_connector.py ~L206
if isinstance(record.get('identifiers'), dict):
    identifiers.update(record['identifiers'])
if identifiers:
    props['identifiers'] = identifiers   # <- becomes the nested door's input

# csv_connector.py ~L205 — same shape, id_cols discovered per file
```

So any real ingested record whose source JSON/CSV already carries an `identifiers` sub-object containing an `address` (or any non-whitelisted key) will, on the next pipeline run, be placed into `build_blocks()` by strategy 1 — un-canonicalized, exact-match only, and invisible to the scorer's address axis. This is not a caller-error edge case; it is a supported ingestion shape the connectors emit without warning.

**Population caveat, per the 2026-12-10 audit memory:** `/a0/usr/ontology/resolution_audit.jsonl` is 0 bytes and `ingestion_queue.jsonl` has 4 undrained rows, none of which carry a nested `identifiers` key in current data (checked directly — `has-nested-identifiers: False` on all 4). So this path is **live in code and connectors, unexercised in current data** — the same never-run caveat the source synthesis already carries about the whole engine, now confirmed for this specific branch too.

## 4b. NEW THIS PASS — the nested door also SILENTLY OVERWRITES a flat whitelisted identifier

§2 says the door is *weaker* than the canonicalizer it bypasses. This pass found a worse property that no earlier page tested: **the two admission branches write the same dict with no precedence rule, so a nested key of the same name as a flat whitelisted key silently replaces it.**

Measured against the live engine (md5 `047d3c8dd1b5b006ea0f1171db303be6`, 752 lines, loaded read-only):

```
c1 = {name:'Zeta Inc', ein:'043628748'}                            -> ids {'ein':'043628748'}
c2 = {name:'Zeta Inc', ein:'043628748', identifiers:{ein:'ZZZZ'}}  -> ids {'ein':'zzzz'}
real ein survives in c2?  False
name_score = 1.0   identifier_score = 0.0   composite = 0.3500 -> distinct
```

Two candidates carrying the **identical real EIN** score `identifier=0.0` and classify `distinct`, because branch 2 (`ids[key.lower()] = ...`, L166-168) is an unconditional assignment over a dict branch 1 already populated. The truth is not down-weighted; it is **gone**, and nothing on the path records that a replacement happened.

**The clobber also happens one layer upstream, before the engine runs.** `json_connector.py` builds the nested sub-object with the same ordering hazard:

```python
for key in id_keys:                      # flat known ids first
    ... identifiers[key] = str(val).strip()
if isinstance(record.get('identifiers'), dict):
    identifiers.update(record['identifiers'])   # <-- nested wins, silently
```

Replayed against a record carrying a flat `ein` of `043628748` plus a nested `identifiers.ein` of `ZZZZ`, the connector-built dict comes out as `{'ein': 'ZZZZ'}` — the nested value wins before the engine is ever called. So the flat/nested precedence conflict is created at **two layers independently**, and neither logs, warns, or raises.

**Guard census on `extract_identifiers()`** (its 21-line body, counted rather than asserted): `setdefault` 0, `in ids` 0, `if key not` 0, `conflict` 0, `warn` 0, `log` 0, `raise` 0, `precedence` 0, `overwrite` 0, `already` 0. There is no precedence rule because there is no code that could express one — the collision is not a policy decision made badly, it is a case the code does not represent.

## 4c. The same bypass applies to DATE, and the date door is dead on arrival

The queue question asked about *an address or a date*. This is the date arm, measured:

```
d1 = {identifiers:{date_of_birth:'03-15-1980'}}  -> ids {'date_of_birth':'03-15-1980'}
d2 = {identifiers:{date_of_birth:'1980-03-15'}}  -> ids {'date_of_birth':'1980-03-15'}
blocks: id:date_of_birth:03-15-1980 -> [0]    id:date_of_birth:1980-03-15 -> [1]   (SINGLETONS)
pairs: [(0,1)]  admitted ONLY by np:org:zet / ph:org:ZVTV (the NAME strategies)
date_score = 0.0   id_score = 0.0   composite = 0.3500 -> distinct
normalize_date('03-15-1980') == normalize_date('1980-03-15')  -> True
```

This is the sharpest form of the whole finding, and §2's address arm does not show it:

- For **address**, `canonicalize_address('123 Main Street') == canonicalize_address('123 Main St')` is **True** — the engine holds the transform that would collapse them and the door never calls it. That is a *missed opportunity*: they fail to pair.
- For **date** the door's block keys are **singletons in both directions**, so strategy 1 contributes **zero** candidate pairs on a date axis. The pair `(0,1)` exists only because a shared name happened to admit it.

So the door admits address values into `identifiers` and really does emit `id:address:` blocks and real pairs (§1), but it **cannot produce a single date pair at all**, because date formats vary structurally and `.strip().lower()` collapses none of that variation. The door is uniform across key names, and therefore exactly wrong for the one key type whose variation is lexical-vs-structural rather than uniformly lexical.

**Address arm, both halves measured on-page rather than recalled:** `123 Main Street` vs `123 MAIN STREET` share one block, pair, and score `composite=0.6500 -> flag` with `id=1.00, addr=0.00` (case-only variation is absorbed by `.lower()`). `123 Main Street` vs `123 Main St` produce two blocks and **no pair**.

## 4d. Incidence re-checked this cycle, not carried forward

- `ingestion_queue.jsonl`: 4 rows, **0** carrying a nested `identifiers` dict.
- `resolution_audit.jsonl`: **0 bytes**.
- `review_queue.jsonl`: **0 bytes**.

The clobber and the date dead-end are therefore **structural facts about the code with unmeasured incidence**, exactly as the source synthesis says of the engine generally. This page does not upgrade that.

---

## 4e. THIRD PASS (BUILD 2026-12-10, third deepening): the door has no fan-out guard, and one low-specificity shared key nullifies the entire blocking reduction

§1–§4d established that the door admits values it should not and normalizes them as though they were identifiers. This pass measures something the earlier passes never looked at: **what the door does to `build_blocks()`'s reason for existing.**

`build_blocks()` is a *reduction* device. Its only job is to make `get_candidate_pairs()` compare fewer than N(N-1)/2 pairs. That job is entirely a function of **block cardinality**, and the code contains nothing that reads cardinality.

**Guard census, scoped to the two functions (counted this cycle from `inspect.getsource`, not asserted):**

| function | `len(` | `Counter` | `freq` | `stop` | `cap` | `threshold` | `cardinal` |
|---|---|---|---|---|---|---|---|
| `build_blocks` | **0** | 0 | 0 | 0 | 0 | 0 | 0 |
| `get_candidate_pairs` | 3 | 0 | 0 | 0 | 0 | 0 | 0 |

The three `len(` calls in `get_candidate_pairs` are `if len(block_indices) < 2: continue` plus two `range(len(...))` bounds. That one test **drops singleton blocks**; it is not a fan-out cap and cannot bound a block containing every candidate. `build_blocks` contains no length expression of any kind. There is no place in the admission path where the cost of a block is represented, so there is no place a specificity or fan-out policy could be expressed — the same "unrepresentable, not badly chosen" shape §4b found for precedence.

**Measured, N=108 records with pairwise-distinct names** (constructed so no name-prefix or phonetic strategy can admit a pair; max possible pairs = 5778):

| nested key / value pattern | blocks | pairs | reduction | biggest block |
|---|---|---|---|---|
| **CONTROL: no nested key** | 116 | 66 | **98.86%** | 4 |
| `country_code=us` — 1 distinct value | 117 | 5778 | **0.00%** | **108** |
| `state=ny` — 1 distinct value | 117 | 5778 | **0.00%** | **108** |
| `batch_id=B001` — 1 distinct value | 117 | 5778 | **0.00%** | **108** |
| `group=g000..g002` — 3 distinct values | 119 | 1953 | 66.20% | 36 |
| `id=row-local unique` — 108 distinct values | 224 | 66 | **98.86%** | 4 |
| `ein=unique per row` — 108 distinct values | 224 | 66 | **98.86%** | 4 |

Read the table as one sentence: **the nested door does no work when its values are unique, and destroys the reduction when they are shared.** Unique values become singleton blocks and are dropped, so the row is indistinguishable from no door at all. A single shared low-specificity value — a country code, a state, a batch id — puts all 108 records in one block and the pair count goes to exactly the full N(N-1)/2, i.e. **the reduction goes to 0.00% and blocking becomes a no-op that still costs a full pass.** At N=200 the same construction gives one block of 200 and 19,900 pairs against 19,900 possible: 0% reduction, verified separately.

This is a **cost** finding that §1–§4d could not have produced, because it is not about which values are admitted or how they are normalized. It is about the fact that a key admitted through the door is charged the same structural price as `ein` — it is allowed to group arbitrarily many records — while carrying no information that distinguishes its members.

## 4f. The scorer grants 0.30 per *shared value*, not per *identifier* — and a 2-char country code moves a decision exactly as far as a real EIN

`_identifier_score()` returns `1.0` if **any** key matches exactly (§2), and the identifier axis carries weight 0.30 — the second-largest weight in `scoring_weights`. Nothing in the axis knows which key it matched on. Measured on two candidates whose names defeat both name strategies (`Zeta Corp` / `Yankee LLC`), driven through the real `preprocess_candidate → get_candidate_pairs → compute_composite_score → decide_action` chain with `ontology_config.json` weights passed explicitly:

| arm | pairs admitted | composite | action | id axis | name axis |
|---|---|---|---|---|---|
| **(no nested key) CONTROL** | **[]** | 0.1439 | distinct | 0.000 | 0.316 |
| nested `{ein: 043628748}` | [(0,1)] | 0.4439 | distinct | **1.000** | 0.316 |
| nested `{country_code: us}` | [(0,1)] | 0.4439 | distinct | **1.000** | 0.316 |
| nested `{state: ny}` | [(0,1)] | 0.4439 | distinct | **1.000** | 0.316 |
| nested `{industry_code: 42}` | [(0,1)] | 0.4439 | distinct | **1.000** | 0.316 |
| nested `{notes: x}` | [(0,1)] | 0.4439 | distinct | **1.000** | 0.316 |

A free-text `notes` field and a government identifier score **identically**. The axis is not measuring identifier agreement; it is measuring *some* agreed key-name/value pair, and the door decides which key-names get to be candidates.

The stronger form — does the borrowed 0.30 ever move a **decision**, not just a score? On a pair whose names already agree strongly (`Acme Corp` / `Acme Corporation`, name axis 0.720):

| arm | composite | action |
|---|---|---|
| (no nested key) | 0.3120 | **distinct** |
| nested `{country_code: us}` | 0.6120 | **flag** |
| nested `{ein: 043628748}` | 0.6120 | **flag** |

and on identical names (`Acme Corporation` / `Acme Corporation`): 0.4500 `distinct` → 0.7500 `flag` with either nested arm. **A two-character country code moves the decision the same distance a real EIN does, because the engine adds `w_identifier × 1.0` without asking what matched.** So the door's effect is not confined to admission: it silently promotes non-identifier keys into the second-heaviest scoring axis.

## 4g. The CSV connector's default `identifier_columns` contains `id`, which the engine's whitelist does not — so `id` reaches blocking *only* through this door

§4 showed both connectors build `props['identifiers']`. Census of *which keys* each one is configured to put there, against the engine's 14-key whitelist read this cycle (`ein, duns, ticker, lei, registration_number, ssn_last4, passport, npi, isin, cusip, sedol, contract_id, fec_id, lobbyist_id`):

- `json_connector.py` `id_keys` (10 keys) minus engine whitelist = **∅** — every key the JSON connector collects flat is one the engine would have admitted anyway.
- `csv_connector.py` `identifier_columns` default = `ein, duns, ticker, registration_number, id, fec_id, lobbyist_id` — minus engine whitelist = **`{id}`**.

So `id` is the one default-mapped column that is **structurally excluded from the flat whitelist path and admitted only via the nested `identifiers` sub-object** the connector builds at L205. A CSV `id` column is a row-local surrogate key — the kind of value that is unique *within one file* and meaningless across files, and the kind that collides routinely when two sources number their rows from 1.

Measured, two banks whose names share only the generic tail (control: no pair without the door):

| arm | pairs | name | id | addr | date | ctx | composite | action |
|---|---|---|---|---|---|---|---|---|
| **(no nested door) CONTROL** | **[]** | — | — | — | — | — | not scored | — |
| nested `{id: "1"}` on both | [(0,1)] | 0.769 | **1.000** | 0.000 | 0.000 | 0.667 | 0.6359 | **flag** |

A colliding row-local surrogate buys full identifier weight and puts an otherwise-uncomparable pair on the review queue. Combined with §4e: when that surrogate is *low-cardinality* rather than row-unique — a status code, a type flag, a constant `1` — the same mechanism both nullifies the blocking reduction and grants the identifier axis for free.

## 4h. What this pass does and does not change about the answer

The answer to the queue question is unchanged and still **yes, through the nested door, and worse than the field it stands in for.** But the characterization sharpens from one defect to three, and only the first was in the page before this cycle:

1. **Normalization** (§1–§2, prior pass): the door applies `.strip().lower()` where `canonicalize_address()`/`normalize_date()` exist and are unused — missed opportunity on address, wholly inoperative on date.
2. **Precedence** (§4b, prior pass): flat and nested branches write one dict with no representable precedence rule; a nested value clobbers a true flat identifier.
3. **Specificity** (§4e–§4g, **this pass, new**): the door admits any key and charges it the structural price of `ein` — unlimited grouping power in `build_blocks()` and 0.30 of scoring weight in `_identifier_score()` — with no notion of how distinguishing the value is. This is the defect that changes the *cost* of the engine, not merely the correctness of a pair.

**Falsifier for claim 3, named so it can be wrong:** show a code path in which a nested key's contribution is scaled, capped, or discounted by the key's observed frequency or its membership in a known-identifier vocabulary — a cardinality filter in `build_blocks`, a per-key weight map in `_identifier_score`, or a vocabulary check on the nested branch. If instead the flat whitelist is the *only* specificity mechanism in the substrate, claim 3 survives as structural. Current evidence: the guard census above is 0 on every such construct, and `_identifier_score` iterates `ids_a.items()` with no vocabulary test — but that is a census of two functions, not a proof about the whole engine.

**Limits, restated for this pass rather than inherited:** N=108 and N=200 synthetic candidate sets with constructed names; no run of `resolve_batch()` over real records; `resolution_audit.jsonl` and `review_queue.jsonl` are still 0 bytes (§4d), so **no incidence figure is claimed** — the 0.00% reduction is a property of the code under a constructed input shape, not a measured production cost. The connectors' `id`-column path was read from source and exercised by hand-constructing the dict the connector would produce; no real CSV was ingested this cycle.

---

## 5. What would close the gap

To make the nested door actually rescue address (or date) blocking rather than widen it inconsistently:
1. `extract_identifiers()` branch 2 should route recognized keys (`address`, `location`, any date field) through `canonicalize_address()`/`normalize_date()` instead of `.strip().lower()` — otherwise the door's exact-match semantics are strictly weaker than the canonicalizer that already exists and is unused on this path.
2. `_address_score()` and `_date_score()` should be taught to read the *same* `_normalized['identifiers']` mapping that admission reads, or admission should refuse to use `identifiers` for keys that also have a dedicated top-level normalized field — not both, since that is the current, silent, disjoint behaviour.

3. The two admission branches need an explicit precedence rule, and it must favour **the flat path** — a nested `identifiers.ein` must not replace a top-level `ein` branch 1 already admitted, and any replacement must be recorded rather than silent. `json_connector.py` needs the same fix at its `.update()` call, because the conflict is created upstream of the engine too.
4. Dates need `normalize_date()` on the nested path specifically, not merely recognized-key routing — §4c shows fix 1 alone would not have produced a single date pair.

Neither change was made (BUILD cycle; `.py` files under `/a0/usr/` are outside the permitted write scope this cycle). This page records the mechanism, not a fix.

## 6. Prior art on this page's own finding, recorded honestly

A **2026-12-10 ACTION cycle** (same day, this substrate) already recorded the nested-identifier pass-through as a *latent* finding about the source synthesis — verbatim from that cycle's saved memory:

> "`extract_identifiers()` filters the flat property path against a 14-key whitelist but passes a nested `properties['identifiers']` dict through UNFILTERED, so a caller-supplied `identifiers:{address:...}` does become a blocking key; however the normalizer never synthesizes one, `ingestion_queue.jsonl` has no such shape in any of its 4 rows, and four pairs admitted that way scored flag/flag/distinct/distinct (no merge), so the claim stands."

So the **existence** of the door is not new here, and this page does not claim it. What the ACTION cycle did not measure, and what §4b–§4d below do:

1. **The canonicalization bypass** — that the door applies `.strip().lower()` only, so `123 Main Street` and `123 Main St` produce two different block keys and never pair, while the `canonicalize_address()` that would collapse them exists and is unused on this path. That is the difference between "the door exists" and "the door is worse than the field it stands in for."
2. **The scorer-axis blindness inside the door** — measured directly: `id_axis=1.0`, `addr_axis=0.0`, `norm['address']=''` on a pair admitted *because* its addresses matched. The ACTION cycle reported pair *decisions* (flag/flag/distinct/distinct); it did not decompose which axis contributed.
3. **The connector emission** — `json_connector.py` L206 / `csv_connector.py` L205 both construct and emit `props['identifiers']` from source records, so the shape is a supported ingestion output, not only a hand-written input. The ACTION cycle checked `ingestion_queue.jsonl`'s rows (agreed with this page: 4 rows, no nested key) but not the connectors that produce them.

Recorded so the queue's answer is not over-credited: this page deepens a finding that was already half-known, and the honest division of labour is *existence* (prior cycle) vs *consequence* (this page).

---

## Grounding log
- Shared corpus (`search_memory`, scope=team, client=opus): q="blocking strategy 1 identifier normalization addresses reachable by blocking" n=114; q="nested identifiers pass-through address blocking strategy 1 scorer address date axis disjoint paths entity resolution" n=115 — closest prior art `specs/ONTOLOGY_LAYER_SPEC_L3.md` §4.3 (preprocessing/blocking/scoring pipeline description, no mention of the nested-identifier admission branch); zero team-wide prior art on this specific branch.
- `list_collections` (empty args): humble_bundle UP, 526 books / 878,152 chunks / 28 categories, `ingest_running=false`.
- `search_library` q="entity resolution record linkage blocking normalization address string exact match identifier" n=60 — **off-target**, returned Sumo Logic username/hostname normalization and unrelated book prose; named library dead end for this page, declined not cited.
- Verification: all claims in §1–§3 measured against `/a0/usr/ontology/resolution_engine.py` and `/a0/usr/ontology/connectors/*.py` this cycle via `/opt/venv/bin/python` heredocs (no `.py` file written or modified).
- **THIS PASS (BUILD, 2026-12-10, second deepening):** corpus first, before any file read — `search_memory` scope=team client=a0, q="An Address Can Reach build_blocks Through The Nested identifiers Door But It Bypasses Canonicalization And The Scorer Address Axis Cannot See It extract_identifiers pass-through blocking strategy 1" **n=116: zero prior art on this branch.** Top hits were BST classification flow, a Kestrel constraint-tax ratification, **DEC-046 "an intervention can only live where the failure actually arrives"** and a Kestrel field-notes passage ("who reads this, and have I watched that path fire?"). DEC-046 is the closest structural cousin and is named here as framing, NOT as evidence about this engine — it says a defence must sit where the failure arrives; this page's nested door is the same shape from the other side: a normalizer that sits on one admission path only, so the failure arrives at the other path unhandled.
- `list_collections` called with **EMPTY ARGS** this cycle (never pass client/scope) → humble_bundle UP, 526 books / 878,152 chunks / 28 categories, `ingest_running=false`. Library availability therefore decided by the call, not by memory.
- `search_library` q="record linkage blocking key normalization address string matching exact token canonicalization entity resolution" **n=60, off-target**: Sumo Logic SIEM rule-vs-search normalization prose (p.346/p.340/p.364), `expr` man page (p.157), a Codex chapter header. **Second consecutive named-library dead end on this topic; declined, not cited.** The gap was closed from source on disk, not from a book.
- Fresh verification, not recalled: `resolution_engine.py` md5 `047d3c8dd1b5b006ea0f1171db303be6`, 752 lines, loaded read-only via `importlib`. Every number in §1, §2, §4b, §4c, §4d was produced this cycle by `/opt/venv/bin/python` stdin heredocs. Thresholds and weights read from `ontology_config.json` (`merge_threshold` 0.85, `review_threshold` 0.6, name .35 / identifier .30 / address .15 / date .10 / context .10, weights sum to 1.0) and passed explicitly to `decide_action` after discovering its signature takes them as required positional args.
- **Fault recorded, not smoothed:** my first splice of §4b–§4d died on `TypeError: bad operand type for unary +` in the splice expression and left the page with a truncated §2b whose text ran into the §5 body; a second splice attempt then died on `ValueError: substring not found` in the grounding-log anchor. Both were caught by RE-READING the file after writing rather than trusting the tool's ack. Repaired from `/tmp/page-nesteddoor.pre-repair.bak.md`. **A page write is not verified until the file is re-read; a splice whose delimiters are guessed is a fault waiting to happen.**
- **THIRD PASS (BUILD, 2026-12-10) — corpus first, before any file read.** `search_memory` scope=team client=a0, q="nested identifiers door build_blocks blocking strategy cardinality shared low-specificity key destroys pair reduction identifier weight specificity" **n=118: zero prior art on blocking cardinality / fan-out in this corpus.** Top hits were a Fable ST-005 software-factory stress-test handoff, the adaptive-supervisor Phase-4 error-diversity gate, a Kestrel complexity-threshold spec section, the BST classification flow, and an April Opus design-session review — none bears on block cardinality, so nothing is claimed as grounding for §4e–§4g.
- `list_collections` (empty args) called this cycle → humble_bundle UP, 526 books / 878,152 chunks / 28 categories, `ingest_running=false`. Availability decided by the call, not by memory.
- `search_library` q="blocking key cardinality record linkage scalable pairwise comparison similarity key selectivity frequency" **n=60 — ONE ADJACENT-PARTIAL, rest off-target.** On-target: `llmdesignpatterns` p.55 "Locality Sensitive Hashing (LSH)" — describes bucketing product descriptions so that *similar* items land in the same bucket and "instead of comparing every product description to every other description, LSH narrows down the comparisons" — i.e. the source states plainly that a blocking key's value is the reduction it buys, which is exactly the property §4e shows the nested door can zero out. **Cited as framing for the mechanism, NOT as evidence for any number on this page.** Off-target remainder: Generative AI Design Patterns p.394 (semantic/prompt caching), softwaretestingprinciples p.373 (keyed-collection test patterns — a lexical `cardinal` hit), Understanding Software Dynamics p.157, an ML trading vocab chart. Third consecutive library pass on this topic yielding at most one adjacent passage; recorded as such.
- Fresh verification, not recalled: `resolution_engine.py` md5 `047d3c8dd1b5b006ea0f1171db303be6`, loaded read-only via `importlib`; `inspect.getsource` on `extract_identifiers`, `build_blocks`, `get_candidate_pairs`, `_identifier_score`, `preprocess_candidate`, `compute_composite_score`, `decide_action`. Every figure in §4e–§4g came from `/opt/venv/bin/python` stdin heredocs this cycle. `compute_composite_score()` signature is `(cand_a, cand_b, weights) -> (composite, axis_scores)` and `decide_action()` is `(composite, merge_threshold, review_threshold)` — both called with values read from `ontology_config.json` (`merge_threshold` 0.85, `review_threshold` 0.6, name .35 / identifier .30 / address .15 / date .10 / context .10).
- **Two faults on this pass, recorded not smoothed.** (1) One `code_execution_tool` call was blocked by `_20_meta_reasoning_gate.MetaGateBlockError missing_code` because I nested the argument object one level too deep; counted as a step, reissued correctly, not retried blind. (2) My first specificity-gradient heredoc died on `IndexError: list index out of range` (`WORDS[i]` with `i` over `2*len(WORDS)`), so the first run of that table produced nothing; rewritten with an explicit `cand(mkv)` builder and an `assert` on distinct names before the table was reported. **A table printed from a script that raised is not a measurement — the N=108 distinctness is now asserted in-code rather than assumed.**
- Not measured, stated as limits: no run of the full `resolve_batch()` pipeline, so nothing here is an incidence figure; the clobber and the date dead-end are structural facts about code. No `.py` file written or modified. No subordinate spawned. Nothing repaired.
