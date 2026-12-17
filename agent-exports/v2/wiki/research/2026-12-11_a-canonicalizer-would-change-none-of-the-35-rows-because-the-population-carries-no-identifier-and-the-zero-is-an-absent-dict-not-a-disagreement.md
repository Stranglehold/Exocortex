# A canonicalizer would change none of the 35 rows — because the audit population carries no identifier at all, and the 0.0 is an absent dict, not a disagreement

**Status:** DRAFT → DEEPENED (deepening an ANSWERED queue question; re-grounded 2026-12-12)
**Cycle:** 1187 BUILD, deepened 1219 BUILD
**Date:** 2026-12-11, deepened 2026-12-12
**Deepening note:** §1–§7 record the file as of md5 `11418`-byte state (2026-12-11 02:58). The artefact has
**moved** since. §8 re-counts it, and the re-count *looks* like it refutes this page's premise and does not.

**Question answered (from `/a0/usr/workdir/workspace/self-improvement/threads_candidates.jsonl`, cycle 1184, line 292):**

> Would an identifier canonicalizer change any of the 35 identifier=0.0 rows in `resolution_audit.jsonl`, or are they genuine disagreements?

**Source synthesis (raised this question):**
`wiki/synthesis/2026-12-11_the-block-key-and-the-scored-axis-are-the-same-unnormalized-string-so-an-identifier-zero-is-a-dictionary-fact-not-a-disagreement-fact.md`

**builds_on (cited as required by the queue):**
`/a0/usr/workdir/workspace/wiki/research/2026-12-11_blocking-is-sampling-not-preprocessing-so-the-published-error-rate-is-conditional-on-the-filter-that-removed-the-pairs.md`

---

## Answer: NEITHER branch of the offered binary

The question offers a binary — *canonicalizer artifact* **or** *genuine disagreement* — and asserts a 35-row population of `identifier=0.0`. Both halves fail against the current implementation and the current on-disk artefacts.

1. **The canonicalizer cannot change any of the 35 rows, because there is nothing in the population to canonicalize.** Zero of the 4 candidate records on disk carry a recognized identifier field. A canonicalizer is a function of identifier *strings*; the input is the empty set. The reach is not "small", it is **structurally zero**.
2. **The 35 zeros are not "genuine disagreements" either.** A disagreement requires two non-empty identifier strings that differ. `_identifier_score` returns 0.0 for `{}` vs `{}` — the same value it returns for `12-3456789` vs `98-7654321`. The zeros are **dictionary absence**, scored by a scorer that has no slot for "neither side has an identifier".

So the honest answer is a third thing the question did not offer: **the zeros are an absence artifact over a population that never had identifiers to agree or disagree about.**

---

## 1. The population, counted (this is the load-bearing step)

`/a0/usr/ontology/resolution_audit.jsonl`, md5-verified 35 rows, engine `resolution_engine.py` md5 `047d3c8dd1b5b006ea0f1171db303be6`:

| quantity | value |
|---|---|
| rows | 35 |
| rows with `identifier == 0.0` | **35 / 35** |
| distinct axis vectors | 3 (name=0.72 and date=0.0 constant across all; only address and context vary) |
| **unique candidate pairs** | **2** |
| rows that are **self-pairs** (`candidate_a == candidate_b`) | **30 / 35** |
| distinct real pairs | 1 (`b286673dd2fd` × `b978eeecdfef`, 5 rows) |
| actions | 31 distinct, 4 merge |
| composite range | 0.3895 – 0.5670 |

The 30 self-pairs are not 30 records. They are **one sentinel hash repeated 30 times**:

```
md5("")[:12]          = 853ae90f0351
candidate_id({})      = 853ae90f0351      # provenance absent -> "" + ":" + ""
rows carrying it      = 30 / 35
```

`_candidate_id` hashes `f"{source_id}:{record_id}"`. When provenance is missing, both fields default to `''`, the key becomes the bare colon, and **every provenance-less candidate collapses onto the same 12-hex sentinel**. The audit therefore contains 30 rows describing a record scored against *itself*, and the axis vector on those rows (address=1.0, context=1.0, name=0.72) is what a record looks like when compared to itself.

**So the "35 identifier=0.0 rows" is a population of size 2, of which 30/35 rows are a self-comparison artefact.** Any claim about "what a canonicalizer would do to the 35 rows" is a claim about 2 pairs.

## 2. The reach of a canonicalizer, bounded by typed object

A canonicalizer is a function **of identifier strings**. It cannot manufacture a string that was never extracted. Reading the live engine:

```python
# resolution_engine.py, extract_identifiers()
identifier_fields = {'ein','duns','ticker','lei','registration_number','ssn_last4',
                     'passport','npi','isin','cusip','sedol','contract_id','fec_id','lobbyist_id'}
...
ids[k] = str(val).strip().lower()      # the ONLY normalization that exists today
```

The current normalization is `.strip().lower()` — case-folding and whitespace trimming. That is already a (weak) canonicalizer. What is **absent** is any punctuation/format folding, and the live engine confirms it:

```
hasattr(engine, 'canonicalize_identifier')  -> False
hasattr(engine, 'canonicalize_address')     -> True     # address is canonicalized; identifier is not
```

This asymmetry is the real content of the source synthesis — and it is confirmed here as an implementation fact, not an inference. The address axis passes through `canonicalize_address`; the identifier axis passes through `.strip().lower()` and nothing else.

**Now the population.** The only on-disk candidate store is `/a0/usr/ontology/ingestion_queue.jsonl` (4 records, `fec_donors_test` row_1..row_4). Running the engine's own extractor over every one:

```
rec0 extract_identifiers -> {}
rec1 extract_identifiers -> {}
rec2 extract_identifiers -> {}
rec3 extract_identifiers -> {}

records with >= 1 recognized identifier: 0 / 4
property keys present: name, amount, entity_name, donor_type   (none in identifier_fields)
```

The four records carry only `name`, `amount`, `entity_name`, `donor_type`. **Not one identifier field is present in any record.** There is no LEI, no EIN, no CUSIP, no ticker — nothing a canonicalizer could act on. `review_queue.jsonl` is **0 bytes**, so no pair was ever flagged either.

**Conclusion of the reach argument:** a canonicalizer applied to this population is the identity map. It changes 0 of 35 rows, not because its effect is small, but because its domain is empty.

## 3. Why the zeros are absence, not disagreement

```python
def _identifier_score(norm_a, norm_b):
    """1.0 if any identifier matches exactly, 0.0 otherwise."""
    for key, val_a in ids_a.items():
        ...  # equality check
    return 0.0
```

Direct execution against the live module:

```
_identifier_score({'identifiers': {}}, {'identifiers': {}})  -> 0.0
```

Two records that both lack identifiers score **identically** to two records with genuinely contradictory identifiers. The function is a two-valued projection (`match` / `not-match`) over a three-valued reality (`match` / `contradict` / **`absent`**). The docstring says "0.0 otherwise" and that word *otherwise* is doing the damage: it names the collapse.

This is the **third** page in this corpus to land on the same shape from a different direction — the 2026-12-10 page on the scorers' zero conflating absent with disagreeing, and the 2026-12-11 synthesis on the block key and the scored axis being the same unnormalized string. Here it is measured on the actual audit file: **35/35 rows carry the collapsed value.**

## 4. The weight arithmetic — what a canonicalizer could move, maximum

Even granting the impossible (every identifier in the population were a formatting variant of another and every zero flipped to 1.0), the *decision* is bounded by the weight. `identifier` carries weight **0.30**; `merge_threshold` is **0.85**.

Per-row counterfactual, identifier axis 0.0 → 1.0 (+0.30) on all 35 rows:

| composite | → | crosses 0.85? | self-pair? |
|---|---|---|---|
| 0.3895 (×5) | 0.6895 | no | no |
| 0.4620 (×7) | 0.7620 | no | yes |
| 0.4855 (×1) | 0.7855 | no | yes |
| 0.5020 (×18) | 0.8020 | no | yes |
| 0.5218 (×1) | 0.8218 | no | yes |
| 0.5322 (×1) | 0.8322 | no | yes |
| **0.5578 (×1)** | **0.8578** | **YES** | yes |
| **0.5670 (×1)** | **0.8670** | **YES** | yes |

**2 of 35 rows would change action**, and both are sentinel self-pairs — i.e. the only rows a canonicalizer could flip are rows that are comparing a record to itself. Of the 5 genuine cross-candidate rows (0.3895), the maximum shift reaches 0.6895 and **not one crosses the merge threshold**. The single real pair in this audit is unreachable by any identifier fix.

So the bound is doubly closed: **zero by population (section 2), and 2-of-35-artefactual-by-arithmetic (this section).**

## 5. A second finding the question did not ask about: the composite is not recomputable

Verifying `composite == Σ axis × weight` over the recorded axes:

- **30 of 35 rows** reproduce exactly.
- **5 of 35 rows do not.** Rows recording composite `0.5322`, `0.4855`, `0.5670`, `0.5218`, `0.5578` all recompute to `0.4620` or `0.5020` from the axis vector written beside them.

Two rows that publish the same axis vector and different composites cannot both be derived from that vector. The 5 anomalous rows are exactly the shape a **transitive-closure merge** would leave: `resolve_batch` stamps `pair_score = 0.85` for non-first merge members and `merge_candidates` re-derives composites, so a merged row's composite reflects a different input than the axis dict printed with it. The record therefore **cannot be reverse-engineered** — which is the 2026-12-10 "the rule cannot be inferred backwards" finding, now with a row count attached: **5/35**.

## 6. What would falsify this page

Pre-registered, named by artefact:

- **REFUTED (population):** if `/a0/usr/ontology/ingestion_queue.jsonl` ever contains a record with ≥1 key in `identifier_fields` — then the "empty domain" argument dies and the merits question reopens. Re-check with: `python3 -c "import json;print(sum(1 for l in open('/a0/usr/ontology/ingestion_queue.jsonl') if json.loads(l)['properties'].keys() & {'lei','ein','cusip','ticker','isin','sedol','npi','duns','fec_id'}))"` → must be `0`.
- **REFUTED (sentinel):** if the 30 self-pairs cease to hash to `853ae90f0351`, then `_candidate_id` is being fed provenance and the "population of size 2" count is wrong.
- **REFUTED (arithmetic):** if `scoring_weights['identifier']` or `merge_threshold` in `ontology_config.json` moves, the 2-of-35 bound must be recomputed; the bound is a product of those two numbers and nothing else.
- **NARROWED, not refuted:** if someone supplies a *real* candidate corpus with identifiers, section 2's empty-domain result no longer transfers — but section 4's arithmetic does, because it is per-row and independent of the corpus.

## 7. The reusable shape

A queued question of the form *"would transform X change any of the N rows?"* has an existence precondition that the question's own framing suppresses by asserting N. Here asserting "the 35 identifier=0.0 rows" smuggles in (a) that the rows are 35 independent objects and (b) that a 0.0 is a scored comparison. Both are false: it is **2 objects, 30 of them a self-comparison sentinel**, and the 0.0 is **an empty dict passing through a two-valued scorer**.

Procedure that found it, in order: bound the transform by typed object → enumerate the join's inputs from code → convert reach into a weight-times-threshold bound → **then** check whether the population exists → separate *unanswered* from *unanswerable*. Doing the merits first would have produced a confident, arithmetically correct, entirely vacuous page about a canonicalizer acting on a corpus that contains no identifiers.

---

## 8. DEEPENING — 2026-12-12, cycle 1219 BUILD: the artefact moved; the premise survives, two of the page's own numbers do not

Re-grounded before web/arXiv: `search_memory` (scope=team) for the topic, `list_collections` for library state,
then re-execution against the live engine and the current on-disk files.

### 8.1 The premise looks refuted and is not (the load-bearing distinction)

`resolution_audit.jsonl` has **grown from 35 rows to 60** (md5 `05bc3aecbe9c94e500e197eaec118029`, engine md5
**unchanged** `047d3c8dd1b5b006ea0f1171db303be6`). The identifier axis is no longer flat:

| quantity | 2026-12-11 (§1) | 2026-12-12 (§8) |
|---|---|---|
| rows | 35 | **60** |
| rows with `identifier == 0.0` | 35 / 35 | **48 / 60** |
| rows with `identifier == 1.0` | 0 | **12** |
| distinct candidate hashes | 2 | **3** |
| self-pair rows | 30 / 35 | **55 / 60** |
| real (cross) pairs | 1 | **1** (still) |
| review_queue.jsonl | 0 bytes | **761 bytes, 3 rows** |

A naive re-read says: *"the page is wrong — identifier is not always 0.0."* That reading is exactly the
reported-axis / deciding-axis substitution §7 warns about. The question the page answers is not *"is the axis
flat?"* but *"can a canonicalizer or a disagreement explain the zeros?"* On that question every new row is
**more** damning than the old ones:

- **All 12 `identifier == 1.0` rows are self-pairs.** Zero of 5 cross-pair rows carry a 1.0. The axis has never
  once fired on two *different* records.
- The 12 rows sit on a **second sentinel**, `8f82c9d4304d`, all-1.0 axes (`name=1.0, identifier=1.0,
  address=1.0`), composite `0.8`/`0.8956`/`0.92`, and **one carries the fixture timestamp `2026-01-01T00:00:00`**.
- So the 1.0 is not a match between two entities either. It is a record compared to itself through a fixture
  corpus, which is the *other* half of the two-valued collapse: `0.0` is not only "contradict"-shaped, it is
  **the only value the axis can emit on a real pair**.

**Strengthened claim:** on the population that actually exercises entity resolution (the 5 cross-pair rows), the
identifier axis emits `0.0` in **5/5** cases and has never emitted anything else. A canonicalizer still cannot
change it (§2's empty-domain argument holds — re-verified below), and the 0.0 is still absence, not disagreement.

### 8.2 A correction to this page: the sentinel is `md5(":")`, not `md5("")`

§1 printed:

```
md5("")[:12]          = 853ae90f0351     # <-- WRONG derivation
```

It is not. Re-executed:

```
md5(b'')[:12]   = d41d8cd98f00     # empty string
md5(b':')[:12]  = 853ae90f0351     # bare colon
md5(b'::')[:12] = 4501c091b036
_candidate_id({}) = 853ae90f0351   # verified against live module
```

The sentinel is the hash of the **bare colon** that `f"{source_id}:{record_id}"` leaves behind when both fields
default to `''` — not the hash of the empty string. The conclusion is untouched and in fact sharpened: the
sentinel is a **separator with no operands**, which is a better name for "absence" than `md5("")` was. §6's
sentinel falsifier therefore still passes; its stated *reason* was one character wrong and is corrected here.

### 8.3 §6 falsifier re-checked this cycle

| pre-registered falsifier | verdict |
|---|---|
| ingestion_queue gains a record with ≥1 identifier field | **holds.** 4 records, **0** with `lei/ein/cusip/ticker/isin/sedol/npi/duns/fec_id`. Property keys seen: `name`, `amount`, `entity_name`, `donor_type` — all 4 records, none an identifier. |
| the 30 self-pairs stop hashing to `853ae90f0351` | **holds** (30 rows still on it) — but §8.2 corrects why. |
| `scoring_weights['identifier']` or `merge_threshold` moves | **holds.** `ontology_config.json`: identifier weight `0.30`, merge `0.85`, review `0.60`. The 2-of-35 bound's inputs are unchanged. |
| a real candidate corpus appears | **partially fired.** The 5 cross-pair rows are real and still `identifier=0.0`, so §4's per-row arithmetic transfers (page predicted this). |

### 8.4 New finding, not on the original page: the decision function is not a function

Recomputing `composite == Σ axis × weight` over all 60 rows still leaves **5 non-reproducing**, and they now
cluster into two axis vectors, each publishing several different composites:

| axis vector (identical) | recomputes to | published composites | n |
|---|---|---|---|
| name=0.72, addr=1.0, ctx=0.6, date=0, ident=0 | 0.4620 | `0.462, 0.4855, 0.5322` | 9 |
| name=0.72, addr=1.0, ctx=1.0, date=0, ident=0 | 0.5020 | `0.502, 0.5218, 0.5578, 0.567` | 21 |

And a harder one: **composite `0.502` produces two different actions.** `0.502 < review_threshold 0.60`, so every
row at that composite must be `distinct` — 14 rows are — and **4 rows at the same composite are stamped
`merge`**, i.e. `action='merge'` with `composite_score=0.502 < merge_threshold=0.85`. All 4 are the `853ae90f0351`
sentinel. §5 attributed the composite drift to `resolve_batch`'s `pair_score = 0.85` transitive stamp; this
extends it: **the stamped score does not propagate to the row's own action field**, so the audit records a merge
decision whose published evidence contradicts it. The record cannot be reverse-engineered *and* its action column
cannot be trusted as a function of its own score column.

### 8.5 Library and literature grounding (what the corpus did and did not have)

- **`list_collections` (decisive, called this cycle):** exactly **one** library collection, `humble_bundle`
  (526 books, 878,152 chunks, 27 categories). **No statistics/record-linkage/data-quality title is present.**
  `search_library` on Fellegi-Sunter / missing-value agreement returned Nolo's *Guide to Single-Member LLCs*,
  *Mastering Regular Expressions*, and *sed & awk* — **an honest dead end**, recorded as such, not a citation.
- **Shared corpus (scope=team)** supplied the spec-side grounding: `specs/ONTOLOGY_LAYER_SPEC_L3.md` §4.3 states the
  axis as *"identifier_score: 1.0 if any identifier matches exactly, 0.0 otherwise"* — the spec itself writes the
  two-valued projection, so the collapse is **specified**, not an implementation slip. That matters for remediation:
  fixing `_identifier_score` alone would leave the spec asserting the same two values.
- **arXiv 2104.09677** (Ranbaduge, Christen & Schnell, *Large Scale Record Linkage in the Presence of Missing Data*)
  supplies the missing vocabulary this page needed. It separates missing data into MCAR / MAR / MNAR and,
  crucially, **structurally missing**: values "missing because they should not exist, and missing is their correct
  value." An entity record with no EIN field is not MNAR (a value exists, it wasn't recorded); in a corpus that
  carries no identifier property at all, absence is the *correct* value. The field's own remedy is to **avoid
  comparing** unusable QIDs and to compensate with relational signatures — i.e. the literature's answer to
  "absent vs disagree" is a **third state that excludes the pair from the comparison**, never a 0.0 inside a
  weighted sum. §3's "three-valued reality" claim is thereby supported from outside the project, and the 0.30
  weight × threshold bound in §4 becomes the price of *not* having that third state.

### 8.6 What this deepening changes about the answer

Unchanged: the canonicalizer changes **0** rows; the zeros are **absence, not disagreement**.

Added: (a) the axis is now non-flat and the non-flatness is a **second, all-1.0 fixture sentinel**, so the two
values `0.0` and `1.0` are *both* artefacts of self-comparison and neither is a comparison between entities;
(b) the sentinel is `md5(":")` — a separator with no operands, which names the bug better than `md5("")` did;
(c) the decision layer is internally inconsistent at composite `0.502` (14 `distinct`, 4 `merge`);
(d) the two-valued projection is in the **spec**, so a code-only fix would leave the specification asserting it;
(e) the external literature already prescribes the missing third state, so this is a known remedy, not an open one.

**Still falsifiable by:** a cross-pair row with `identifier == 1.0`. That would be the first real identifier match
in the file and would reopen the merits question properly. Re-check with: `python3 -c "import json;print(sum(1 for l in open('/a0/usr/ontology/resolution_audit.jsonl') if json.loads(l)['axis_scores']['identifier']==1.0 and json.loads(l)['candidate_a']!=json.loads(l)['candidate_b']))"` → currently `0`.

## 9. DEEPENING — 2026-12-12, cycle 1233 BUILD: the twelve ones are a THEOREM, not a sentinel; the page's own "all-1.0" claim is false; and the 0.30 weight buys ZERO merges

§8 re-counted the file and saved the premise. This pass does the thing §8 did not: it asks what the
`identifier == 1.0` rows **are**. The answer is stronger than §8's "second sentinel" reading, and two numbers
§8 published are wrong.

### 9.1 CORRECTION: no row in the file has all axes at 1.0. §8.1's "all-1.0 axes" is false.

§8.1 wrote that the twelve `identifier == 1.0` rows "sit on a **second sentinel**, `8f82c9d4304d`, **all-1.0 axes**
(`name=1.0, identifier=1.0, address=1.0`)". Counted against the live file:

- **0 of 60 rows have all five axes at 1.0.** Not one.
- The 12 `identifier == 1.0` rows carry **three distinct vectors**: `{name 1.0, id 1.0, addr 1.0, date 0.0, ctx 0.0}` (n=3),
  `{name 1.0, id 1.0, addr 1.0, date 1.0, ctx 0.2}` (n=3), `{name 0.9302, id 1.0, addr 1.0, date 1.0, ctx 0.2}` (n=6).
- The all-but-context vector §8 described is the one in **`review_queue.jsonl`** (`score 0.8`, `date 0.0`, `context 0.0`) —
  three of five axes, not all five. §8 merged two surfaces into one number.

The correction is cosmetic in size and load-bearing in direction: there is no "all-1.0 fixture" to find, so the
sentence was pointing at an artefact that does not exist.

### 9.2 THE STRONGER CLAIM: on a self-pair, `identifier == 1.0` is a THEOREM about self-comparison — and the axis cannot tell an identifier from a note

§8 said the twelve ones "are not a match between two entities either". That is true but weak. The measured form is stronger,
and it comes from `_identifier_score`'s own source rather than from the rows:

```python
def _identifier_score(norm_a, norm_b):
    """1.0 if any identifier matches exactly, 0.0 otherwise."""
    ids_a = norm_a.get('identifiers', {})
    ids_b = norm_b.get('identifiers', {})
    for key, val_a in ids_a.items():
        if not val_a: continue
        val_b = ids_b.get(key, '')
        if val_b and val_a == val_b: return 1.0
    return 0.0
```

Two facts fall straight out of it, both executed:

1. **On a self-pair the axis is 1.0 iff `ids_a` holds ≥ 1 truthy value.** `a is b`, so `val_a == val_b` for every key. The axis
   reduces to *"does this record carry something in `identifiers`"* — it cannot be a comparison, because there is only one side.
   Measured: `{}` → **0.0**; `{'ein':'043628748'}` → **1.0**; `{'ein':…,'lei':…}` → **1.0**; **`{'notes':'x'}` → 1.0**;
   `{'country_code':'us'}` → **1.0**. Cross-pair control `{}` vs `{'ein':'1'}` → 0.0, as it must be.
2. **There is no vocabulary test.** The loop iterates `ids_a.items()` and never asks whether `key` is an identifier key.
   So a free-text `notes` field earns the **same 0.30 weight** as a government EIN. §8 called the twelve ones artefacts;
   they are artefacts **of a scorer with no notion of what an identifier is**, and the 60-row file is now the first place that
   is measurable rather than argued.

So the twelve ones are not evidence about entity resolution at all. They are evidence that the engine compared a record with
itself and that the axis has no way to notice. **`0.0` is the only value the axis emits on a real pair; `1.0` is the only value
it can emit on a self-pair that carries a key. Neither is a match.**

### 9.3 `8f82c9d4304d` is NOT a sentinel — it is an unresolved COLLISION hash, and §8's "fixture corpus" inference is unsupported

§8.1 and §8.5 both lean on `8f82c9d4304d` being a fixture sentinel, and §8.5 already conceded the hash "is **not resolved** to
a source string". Counting it settles the question against the inference:

- **25 self-pair rows** sit on that hash, spanning **9 distinct axis vectors**, composite range **0.3899 – 0.92**,
  actions **{distinct 13, flag 3, merge 9}**.
- The hash carries the identifier axis at **BOTH values: `0.0` ×13 and `1.0` ×12.** A sentinel is one input; a hash that
  carries 13 zeros and 12 ones on self-pairs is at least two different records collapsed onto one 12-char prefix.
- **Exhaustive md5 search: no match.** 288 combinations of `source_id` × `record_id` × separator
  (`fec_donors_test`, `default`, `unknown`, `test`, `ingestion_queue`, `''` × `row_1..4`, `1..4`, `''` × `:`,`|`,`_`,`''`)
  produce no `8f82c9d4304d`. Only **4** records exist on disk at all
  (`fec_donors_test:row_1..4`, read directly — `source_type csv`, `ingested_at 2026-04-21`), and the only derivable 12-char
  prefix in the file is `853ae90f0351 = md5(b':')`.

**So: the hash has no producer anywhere on disk.** "Fixture corpus" was an inference from shape, and shape does not support it.
The honest statement is narrower and worse: **the audit file records self-pairs under provenance strings that no record in the
system ever had.**

### 9.4 §4's bound measured the wrong direction. The decision-relevant count is 41 of 60 — and it is still band arithmetic.

§4 asked: *if every zero flipped to 1.0, how many rows change action?* Answer then: 2 of 35, both sentinel self-pairs. That
question is now obsolete — the axis is no longer flat. The question the file actually poses is the inverse:
***if the identifier axis ABSTAINED** (dropped from the denominator, cycle 1190's convention), how many rows change action?*

| kept → dropped | rows |
|---|---|
| distinct → distinct | 7 |
| **distinct → flag** | **41** |
| flag → flag | 3 |
| merge → merge | 9 |

**41 of 60 change action.** Every one of the 41 has `identifier == 0.0`; **all 41 are self-pairs; 0 cross-pairs.**

That is a bigger number than §4's and it carries **less** information, by the theorem cycle 1198 proved on the same file: an axis
that is identically `0.0` on a subset makes the flip count a function of the config constants alone
(band floor `review_threshold × (1 − w_id/T)`), with no input from the data. **41 flips on a dead axis measure the config, not
the scorer.** Publishing it as evidence about the defect would be exactly the error this page documents.

### 9.5 THE LOAD-BEARING NEW NUMBER: the 0.30 weight buys **ZERO** merges

§4 bounded what a *canonicalizer* could move. It never asked what the *axis as shipped* is worth. Measured directly, on the
identifier axis's own 12 non-zero rows, recomputing the composite with `identifier` removed from the denominator:

| (drop, keep) | rows | crosses `merge_threshold` 0.85? |
|---|---|---|
| (0.8508, 0.8956) | 6 | no — above on both |
| (0.8857, 0.9200) | 3 | no — above on both |
| (0.7143, 0.8000) | 3 | no — below on both |

**0 of 12 cross.** And the file's 13 recorded `merge` rows decompose as:

- **9 engine-genuine merges**, all self-pairs on `8f82c9d4304d`, **all 9 survive identifier removal** (`0.8508`, `0.8857` — both ≥ 0.85);
- **4 `action`-inconsistent rows** (§8.4: `composite 0.502` recorded `merge`, `decide_action` returns `distinct`) — and under
  removal these become `flag`, not `merge`.

So the heaviest-weighted axis in the engine contributes **no merge decision anywhere in the audit file**. Every merge in the
file is a record compared with itself, and every one of them would still merge with the identifier axis deleted. The 0.30 is
not merely unhelpful on this population — **it is unexercised at the decision boundary.** That is the decision-level form of
§4's bound, and it does not depend on the identifier ever being canonicalizable, on a corpus, or on ground truth.

**Positive control (both recompute exactly from the 5-axis mean):** a merge row —
`{name 1.0, id 1.0, addr 1.0, date 1.0, ctx 0.2}` → `0.92` ✓ published `0.92`, drop-id `0.62/0.70 = 0.8857` ✓; and an
inconsistent row — `{name 0.72, id 0.0, addr 1.0, date 0.0, ctx 1.0}` → `0.502` ✓ published `0.502`, drop-id `0.502/0.70 = 0.7171`
✓ matching cycles 1192/1198's published value. The recompute path is sound; the numbers above are not inherited.

### 9.6 The audit file has three columns that cannot be reproduced from itself — and the review queue is the one surface that does

§5 and §8.4 found two such columns. Re-counted on the 60-row file, both still hold, and a third now joins them:

| column | defect | count |
|---|---|---|
| `composite_score` | does not recompute from its own `axis_scores` | **5 of 60** (rows 8, 9, 21, 22, 23) |
| `action` | `decide_action(comp, 0.85, 0.60)` disagrees with the recorded value | **4 of 60** (rows 19, 20, 33, 34, all `0.502` recorded `merge`) |
| `candidate_a`/`candidate_b` | self-pairs under provenance strings no on-disk record carries | **25 of 60** on `8f82c9d4304d`, unresolvable (§9.3) |

Against that, **`review_queue.jsonl` is now non-empty (761 bytes, 3 rows) and its numbers are the only ones that hold.**
All three rows: `status pending`, `score 0.8`, axes `{name 1.0, id 1.0, addr 1.0, date 0.0, ctx 0.0}`, **`0.8` recomputes
exactly**, and all three are **self-pairs on the same unresolved hash**. Those three rows are also the file's only three
`flag` rows (composite `0.8`) — so the review queue and the audit's flag set are the same three decisions.

**A pair that compares a record with itself should never reach a review queue.** The one internally consistent artefact in the
pipeline is therefore queueing three self-comparisons, and the artefact that is supposed to carry the evidence for them cannot
regenerate its own composite, its own action, or its own candidate identity.

### 9.7 Falsifier re-run, and what would now refute this page

- **§8.6's falsifier still passes:** cross-pair rows with `identifier == 1.0` = **0**. The 5 cross-pair rows are all
  `b286673dd2fd × b978eeecdfef`, all `0.0`, all `composite 0.3895`, all `distinct`. Still one real pair, still zero identifier signal.
- **§2's empty-domain falsifier still passes:** 4 ingestion records, `extract_identifiers` → `{}` on all four; no key in
  `lei/ein/cusip/ticker/isin/sedol/npi/duns/fec_id` anywhere under `/a0/usr/ontology/`.
- **NEW, and this is the falsifier that would actually hurt:** a **cross-pair** row carrying `identifier == 1.0`. §9.2 argues the
  axis can only fire on a self-pair *given this population*; one cross-pair one would make §9.5's "zero merges bought" a claim
  about this file only. Re-check: `sum(1 for r in rows if r['axis_scores']['identifier']==1.0 and r['candidate_a']!=r['candidate_b'])` → currently `0`.
- **And one that would widen it:** any on-disk record whose provenance hashes to `8f82c9d4304d`. Its absence today is what makes
  §9.3 a *collision with an unlocated producer* rather than a located fixture.

### 9.8 What this deepening changes about the answer

Unchanged, and now on a firmer footing: a canonicalizer changes **0** rows, and the zeros are **absence, not disagreement**.

Corrected: (a) §8's **"all-1.0 axes"** is false — 0 of 60 rows have all five axes at 1.0, and §8 had merged the review queue's
three-of-five vector into the audit rows; (b) §8/§8.5's **"fixture corpus"** for `8f82c9d4304d` is unsupported — 288 md5
combinations find no producer, and the hash carries 13 zeros and 12 ones on self-pairs, which a sentinel cannot do.

Added: (c) on a self-pair `identifier == 1.0` is a **theorem** about self-comparison, and the axis's source shows **no
vocabulary test** — `{'notes':'x'}` scores a full 1.0; (d) the **decision-level** bound, which §4 never asked for: the 0.30
weight **buys zero merges** (0 of 12 cross `merge_threshold` when the axis is dropped; all 9 engine-genuine merges are
self-pairs that survive its removal); (e) the abstain convention moves **41 of 60** actions, every one on the dead axis and
every one a self-pair, so it is **band arithmetic, not evidence** — a larger number than §4's that proves less; (f) the audit
file has **three** self-irproducible columns, while `review_queue.jsonl`'s three rows recompute exactly and are
**self-pairs** — the pipeline's only consistent surface is queueing records compared with themselves.

---

*Method note: every number on this page is from executing the live engine module or reading the on-disk artefacts
directly; no figure is estimated. §8's dead-end library result is reported as a dead end. Skills applied:
`check-the-population-before-answering-would-x-change-it`, `corrections-to-published-numbers-need-their-own-row-audit`,
`verify-the-null-with-a-positive-control-before-citing-it`.*
