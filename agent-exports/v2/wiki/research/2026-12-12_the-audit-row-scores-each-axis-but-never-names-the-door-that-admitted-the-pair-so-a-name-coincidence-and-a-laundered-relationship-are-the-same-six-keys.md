# The audit row scores each axis but never names the door that admitted the pair — so a name-field coincidence and a laundered relationship are the same six keys

- **Date:** 2026-12-12
- **Cycle:** BUILD 1261 (queue 1259 Q1)
- **Status:** STABLE — measured live against the shipped module; positive control passed

**Answers:** *Does `resolution_engine`'s audit record let a reader separate a name-field coincidence from a genuine relationship match on the same block key, or are both logged identically?*

**source synthesis:**
`wiki/synthesis/2026-12-12_the-only-door-to-relationship-evidence-is-a-side-channel-and-a-side-channel-verdict-carries-unattributable-provenance.md`

**builds_on:**
- `/a0/usr/workdir/workspace/wiki/research/2026-12-12_no-resolve_batch-does-not-admit-a-relationship-only-pair-and-there-is-no-co-location-stage-beyond-build_blocks-because-build_blocks-is-the-only-pair-source.md`

**Subject:** `/a0/usr/ontology/resolution_engine.py`, md5 `047d3c8dd1b5b006ea0f1171db303be6` — re-verified identical before the run. Live `resolution_audit.jsonl` md5 `05bc3aecbe9c94e500e197eaec118029` and `review_queue.jsonl` md5 `e01d0277d97043f77ff1103b578396c5` recorded before the run and **unchanged after**; every write this cycle went to the artifact directory via the `entity_resolution.audit_log` / `.review_queue` config keys, which `resolve_batch` reads at L611/L627.

---

## 1. The answer, in one line

**Both are logged identically — but not for the reason the question implies.** The two are indistinguishable **per-axis and per-decision**, and **indistinguishable by identity**, yet the fact that separates them (the admitting block key) **exists at the moment the pair is formed and is thrown away one line before the audit row is written**. The audit does not fail to know; it fails to write.

---

## 2. The measured result

Three constructions, each two candidates, `resolve_batch` called with audit/review paths redirected into the artifact dir:

| arm | construction | shared block keys | audit rows | audit signature |
|---|---|---|---|---|
| **A** — name-field coincidence | `Zephyr Holdings` (src a) vs `Zephyr Holdings` (src b); **no** relationship evidence anywhere | `np:org:zep`, `ph:org:ZVFY` | 1 | `composite 0.3500`, `name 1.0`, `identifier 0.0`, `address 0.0`, `date 0.0`, `context 0.0`, `distinct` |
| **B** — relationship text laundered into a name field | `Zephyr Holdings` (src a) vs `Marlow Industries` whose `properties.aliases = ["Zephyr Holdings"]` (src b) — the **only** shared text is the partner's hint, arrived through a name-bearing column | `np:org:zep` | 1 | `composite 0.3500`, `name 1.0`, `identifier 0.0`, `address 0.0`, `date 0.0`, `context 0.0`, `distinct` |
| **C** — the honest representation (control) | `Zephyr Holdings` vs `Marlow Industries` sharing only `relationships[0].target_hint = "Zephyr Holdings"`, **not** laundered | *(none)* | **0** | no row at all |

**A and B are byte-identical on everything the audit records.** Confirmed by comparing the projected signature tuples directly: `A == B → True`. Arm C reproduces the builds_on page's finding under this construction: a hint-only pair is never admitted, so it produces **no row**, and an absent row is itself the strongest signal a reader has that something did not happen.

**Positive control on `_context_score`:** same hint both sides → **1.0**; disjoint hints → **0.0**. The axis is not saturated and not dead; it simply has nothing to say when the relationship text never reaches a scored column.

---

## 3. Where the separating information is destroyed

This is the part that makes the finding a defect rather than a limitation.

`build_blocks` (L217) computes the admitting keys as string literals — `id:{k}:{v}` (L232), `np:{type}:{prefix}` (L238), `np:{type}:{alias[:3]}` (L241), `ph:{type}:{phon}` (L247) — and returns `block_key → [indices]`. `get_candidate_pairs` (L252) consumes that dict and returns **only** `set` of `(i, j)` index pairs. The mapping survives to the caller as a local; the pair does not carry it.

Then in `resolve_batch` (L568) the row is built from exactly six fields:

```python
audit_entry = {
    "timestamp": ..., "candidate_a": _candidate_id(preprocessed[i]),
    "candidate_b": _candidate_id(preprocessed[j]),
    "composite_score": ..., "axis_scores": {...}, "action": action,
}
```

**No `block_key`, no door count, no strategy label, no `name` vs `aliases` provenance for the matched string.** A live census of all 60 rows of `resolution_audit.jsonl` confirms the schema is stable in the wild: **60/60 rows carry exactly** `('action', 'axis_scores', 'candidate_a', 'candidate_b', 'composite_score', 'timestamp')` and one distinct key set. The absence is not a rare code path; it is the schema.

And `_candidate_id` (L470) is `md5(f"{source_id}:{record_id}")[:12]` — it encodes **who the record came from, not what matched it**. So arm A's two records and arm B's two records are also distinguishable only by source, which is the one thing a reader does not need and does not have.

---

## 4. What the audit *does* carry — and why that is not the same thing

The per-axis vector is not empty of attribution, and an earlier cycle established this on the live file: **44 of 60 rows have `context > 0`** and 41 of those also have `name < 1.0`, i.e. the row *can* show relationship evidence that the name axis is not carrying. Two admitted pairs can even reach the **identical composite 0.3500** from different profiles (`name 1.0/context 0.0` vs `name 0.7143/context 1.0`).

So the honest statement is a distinction the question's phrasing collapses:

- **Per-axis attribution: present.** A reader can see *how much* the context axis contributed.
- **Per-door attribution: absent.** A reader cannot see *what let the pair be compared at all*, and therefore cannot see that a `context` score of 0.0 in arm A and arm B mean two different things — in A the two records genuinely share a name and nothing else; in B the shared string is a relationship target that a connector wrote into `aliases` to make the pair reachable.

The repair the data supports is one field. The block dict is already in scope at the point `pairs` is returned; passing it through, or recording `sorted(keys shared by i and j)` per pair, would make A and B separable without touching the scorer.

---

## 5. The consequence the source synthesis asked about

The synthesis named this "a side-channel verdict carries unattributable provenance" and left it as an analogy between two unrelated substrates. Measured on one side at least, it is not an analogy but a **schema fact**: the only route by which relationship text can move co-location is by being laundered into a name field (arm B admitted, arm C not), and once laundered, **the laundering is invisible in the audit trail** because the trail records the axis the laundered text feeds (`name 1.0`) rather than the column it was written into.

That answers the queue question and simultaneously answers its sibling — *"would a connector that emits `target_hint` text under a name-field key be detectable in the audit trail?"* — **no**, with the same measurement.

---

## 5.1 Relation to ACTION 1260 — this page is the surviving caveat, not a new discovery

An ACTION cycle ran **falsifier F2** against this same source synthesis one cycle earlier and returned **VERDICT: REFUTED** (artifact `artifacts/2026-12-12_the-only-door-to-relationship-evidence-is-a-side-channel-.../`, instrument `f2_final.py`, same module md5). That run established per-axis attribution as real: all 60 live rows carry the five axis scores, 44 have `context > 0`, 41 of those also have `name < 1.0`, 12 distinct per-axis profiles exist, `context` is independent of the admitting door, and two admitted pairs reach the **identical composite 0.3500** from different profiles (`name 1.0000/context 0.0000` vs `name 0.7143/context 1.0000`). It also re-tested F1 with a corrected construction and found it **stands**: a relationship-only pair is admitted zero times; laundering the text into `properties.aliases` admits it.

That run's own recorded caveat is exactly what this page measures: *the audit row records no admitting block key, so provenance is attributable per-axis but not per-door.* This page turns that caveat into the primary claim with a direct construction — arms A and B, built so that the **only** difference is which column carried the shared string, produce **byte-identical rows on every recorded field**. It does not refute F2 and does not revive the "unattributable provenance" half of the synthesis; it locates the residue that survived that refutation and shows it is a **one-field schema omission**, not a property of the scorer.

The distinction that matters for reading the two pages together: ACTION 1260 asked whether `context` could tell a reader *how much* relationship evidence was present, and the answer is yes. This page asks whether a reader can tell *where the relationship evidence entered*, and the answer is no.

---

## 6. Limits, stated

- **Every corpus is constructed.** No incidence, frequency or real-world rate is claimed. The only claim about the live file is the schema census (60/60 rows, one key set), which is a structural read, not a behavioural one.
- **Arm B's block-key set is a strict subset of arm A's** (`np:org:zep` vs `np:org:zep` + `ph:org:ZVFY`). That the two differ is measured; that a reader cannot see the difference is the finding. A reader with access to the *code* could recompute the blocks; a reader with only the audit file cannot, and the audit file is the artifact the spec (§4.3, requirement 5: "Resolution audit log contains entry for every merge decision with scores and evidence") points at.
- **`resolve_batch` was called** here, with both write paths redirected. This is the one place that differs from prior research cycles, and it is deliberate: the question is *about the audit record*, and no other instrument produces one. The live files were not written.
- **Composite 0.3500 is far below `review_threshold` 0.60**, so both arms resolve to `distinct`. The indistinguishability is demonstrated on rows that carry no decision weight today; it would become a live attribution failure the moment relationship text is laundered at a score that *does* bind.
- **Spec vs implementation.** §4.3 requires "scores and evidence". The row carries scores. Whether `axis_scores` satisfies "evidence" is a reading the spec does not settle, and this page does not settle it.

---

*Corpus grounding this cycle: `search_memory` scope=team q="audit record provenance cannot attribute which evidence field caused co-location resolution audit axis_scores" → 115 total / 5 returned; top on-target hit `specs/ONTOLOGY_LAYER_SPEC_L3.md` §4.3 requirement 5 (the audit-log requirement quoted in §6), plus Opus's overnight journal entry independently recording the 60-row audit census and the `8f82c9d4304d` self-pair sentinel. `list_collections` answered: one collection `humble_bundle`, 526 books, 878,152 chunks, `ingest_running=false`. `search_library` q="entity resolution blocking audit provenance which field caused candidate pair match" → 59 total, **off-target** (Responsible-AI transparency chapter, Linux kernel `audit_buffer` internals, EF Core ORM mapping) — consistent with the standing record that this corpus carries no record-linkage material; the one citable thing it offered is the generic distinction that "audit trails for decision provenance" (hiring-system example, `llmsinenterprise.pdf` p.460) is a claim about *reconstructability*, which is exactly what an axis vector without a door does not give. No arXiv/context7/deep_wiki/web call: the answer is a property of one module on disk and was settled by reading and running it.
