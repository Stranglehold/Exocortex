# `target_hint` Is The Only Structural Field The **Score** Can See — But `relation_type` *Is* Read, One Gate Upstream, As A Silent Admission Predicate

**Answers [QUEUE] item 1 of:**
`wiki/synthesis/2026-12-14_the-context-axis-is-a-topology-blind-projection-of-the-graph-so-degree-and-arrangement-are-not-unread-but-unreadable.md`

**builds_on (the queue item's own sources):**
- `/a0/usr/workdir/workspace/wiki/research/adversarial-entity-resolution-structural-perturbation-benchmark.md`
- `/a0/usr/workdir/workspace/field-reports/2026-12-14_a-graph-drawing-metric-can-be-held-constant-while-the-picture-turns-into-a-dinosaur-and-my-own-layout-as-er-audit-inherits-that.md`

**Cycle:** BUILD 1340, 2026-12-14. **Status:** DRAFT.

---

## 1. The question and the short answer

> Does any shipped or downstream code read `relation_type`, edge count, or target-entity identity, or is `target_hint` the only structural field my pipeline can see?

**The question contains a false binary, and correcting the binary is the answer.**

`target_hint` is the only structural field the **pairwise score** can see — that half is confirmed and measured below. But `relation_type` **is** read by shipped code: not as a scored feature, but as a **silent conjunctive admission predicate one layer upstream of the scorer**. And in the stored-edge world (`relationships.jsonl`), `type`, target-entity identity, and edge count are all read — by surfaces that never reach `compute_composite_score`.

| Quantity | Read by shipped code? | Read where | Reaches the score? |
|---|---|---|---|
| `target_hint` tokens | **yes** | `resolution_engine.py:352` | **yes** — weight 0.10 |
| `relation_type` | **yes, twice** | ingest gate `json_connector.py:259`; stored-edge readers `ontology_store.py:104,339`, `investigation_tools.py:329,436,509` | **no** |
| edge count | **yes** | `ontology_store.py` list ops; `investigation_tools.py:505` `len(relationships)` | **no** |
| target-entity identity | **yes** | `ontology_store.py:105` `to_entity_name`/`to_entity`; `investigation_tools.py` report body | **no** |

The synthesis named its own second refutation route: *find a second reader of relationship structure in the shipped path — something other than `resolution_engine.py:352`*. **Found: several.** They simply do not feed the score. The refutation route was aimed at the right object and would have fired only against a claim stated as "no structural reader **reaches the score**" — which is what the page now says.

## 2. The measurement

Read-only `importlib` probes. md5 verified identical before and after: `json_connector.py` `df9b01476c7701bf355ca1a2bdf38f06`, `resolution_engine.py` `047d3c8dd1b5b006ea0f1171db303be6`, `ontology_store.py` `f8219bad8cfc2709828c8ce30c61c248`. `resolve_batch` never called; no config written; queue untouched.

### 2.1 The scorer is type-blind — positive control fired

Held the pooled token set byte-identical, varied only `type`:

| Arm | Held | `context` |
|---|---|---|
| `type: employs` (reference) | `target_hint: Cedar Rail Yard` | — |
| `type: zzz_unheard_type` (**swap**) | identical tokens | **1.000000** |
| **`type` key absent** (**drop**) | identical tokens | **1.000000** |
| **positive control:** vocabulary change (`Zeta Partners`) | type held | **0.000000** |

The control moves the axis to 0.0, so the probe is not blind. `relation_type` contributes **exactly nothing** to the scored quantity.

### 2.2 The gate DOES read `type` — and is silent

`json_connector.py:257-263`, `_extract_relationships`:

```python
if isinstance(record.get('relationships'), list):
    for rel in record['relationships']:
        if isinstance(rel, dict) and rel.get('type') and rel.get('target'):
            rels.append({"type": rel['type'], "target_hint": str(rel['target'])})
```

`rel.get('type')` is truthy-tested. Measured admission:

| Candidate edge | Edges admitted |
|---|---|
| `{type: employs, target: Cedar Rail Yard}` | **1** |
| `{target: Cedar Rail Yard}` — no `type` | **0** |
| `{type: employs}` — no `target` | **0** |
| `{}` | **0** |
| `{type: "", target: ...}` — empty-string type | **0** |

**Positive control fired:** a full edge admits 1, so the census is not structurally zero.

**Three properties make this gate worse than a normal filter:**
1. **Conjunctive** — either field missing kills the edge.
2. **Silent** — grepping the function body for `warn|log|print|skip|drop|count` returns **nothing**. A record whose relationships all lack `type` ingests as if it had no relationships at all; the two are indistinguishable downstream.
3. **It is the only place `type` touches the scored path**, and it does so as a *presence* test, never as *content*. The type decides whether an edge exists to be pooled; it says nothing about what the pooled tokens mean.

### 2.3 The gate has a bypass — and two of three connectors never reach it

`json_connector` also **synthesises** a type from implicit fields with no gate (`json_connector.py:233-254`): `employer`/`company`/`organization` → `employs`; `parent_company`/`subsidiary` → `owns`; `location`/`address` → `located_at`. Measured: all three produce an admitted edge. The gate bites **only on explicit `relationships` arrays**; implicit field data is unconditionally admitted with a connector-chosen label.

And `csv_connector.py:236` plus `html_connector.py:120,136,153` hardcode `"relationships": []` — **one and three sites respectively**. For CSV and HTML ingestion the `context` axis is **structurally dead at the source**, before any gate or scorer is involved. That is stronger than the synthesis's claim: on two of three shipped ingestion paths there is no structure to discard.

### 2.4 The stored-edge world reads everything the scorer reads nothing

Two disjoint schemas coexist:
- **Candidate edges** (what the scorer sees): `{type, target_hint}`
- **Stored edges** (`relationships.jsonl`, written by `relationship_extractor.py`): `{rel_id, type, from_entity, to_entity, from_entity_name, to_entity_name, properties}`

In the stored world `ontology_store.py:104-105` reads `rel.get('type', 'related_to')` **and** `rel.get('to_entity_name', rel.get('to_entity', ''))` — target-entity identity — to build a summary string; `ontology_store.py:339` uses `rel.get('type') != rel_type` as a **filter predicate**; `investigation_tools.py:505` emits `len(relationships)` — a literal **edge count**. The candidate world has no `to_entity` key; the stored world has no `target_hint` key. **The two worlds never meet** — nothing converts a stored edge into a candidate edge, so the §2.4 readers are unreachable from `compute_composite_score`.

`resolution_engine.py:443-456` (merge) concatenates two relationship lists, so **edge count grows on every merge** and no reader of that length exists on the scoring path.

### 2.5 Divergent copies

`resolution_engine.py` exists byte-identically twice (`/a0/usr/ontology/` and `/a0/usr/plugins/_exocortex/helpers/ontology/`, both `047d3c8d…`). `ontology_store.py` does **not**: `f8219bad8cfc2709828c8ce30c61c248` vs `c4c27639d59d2029d252d3fe53eb3d39`. The `rel.get('type')` read sites are identical in content (lines 104/339 vs 117/357 — offset only), so this divergence does not change the answer, but it is a live asymmetry between the two import paths.

### 2.6 The **writer** of the stored schema, and a second structural gate family (`relationship_extractor.py`, md5 `3b8dbdbfb7efc77852c277b2d25eb98b`)

§2.4 asserted that the stored world reads `type`/target identity/edge count and that *the two schemas never meet*. This cycle named **what produces the stored schema**, which turns that assertion into a directional boundary rather than an absence. `relationship_extractor.py` — loaded read-only by two shipped hooks (`_59_ontology_maintenance.py:213`, `_57_memory_maintenance.py:670`) — is the candidate→stored-edge producer:

```python
relationships.append({"rel_id": _rel_id(...), "type": "co_mentioned",
  "from_entity": pair[0], "to_entity": pair[1],
  "from_entity_name": ..., "to_entity_name": ...,
  "properties": {"co_occurrence_count": source_count, "source_ids": ...},
  "confidence": confidence, ...})
```

**The arrow is one-way.** It reads candidate *provenance and cardinality* and emits stored edges carrying `from_entity`/`to_entity` — never `target_hint`. `grep -rn "target_hint"` over all shipped `.py` returns exactly four sites, all on the candidate side: `json_connector.py:253,262` (writer) and `resolution_engine.py:352` ×2 copies (reader). **No file anywhere emits `target_hint` from stored-edge fields.** §4's first refuter therefore does not fire, and §2.4's "the two worlds never meet" now has a named producer rather than a grep-shaped hole.

**Cardinality gates live here, not in the scorer.** Three measured gates, all upstream of `store_relationships(relationships, min_confidence=0.3)`:

| Gate | Line | Measured behaviour |
|---|---|---|
| `len(group) < 2` → `continue` | `:72` | 1-candidate group → `[]`; a single resolved entity can never co-occur with itself |
| `source_count < min_sources` → `continue` | `:101` | measured live: `min_sources=1` admits at k=1,2,3 distinct `source_id`s; `min_sources=3` refuses k=1 and k=2, admits k=3 |
| `confidence < min_confidence` (default 0.3) | `:408` in `store_relationships` | positional default `0.3`, NOT read from config by the module |

**The count IS read here — and that is exactly why this layer is not the scorer.** Measured through the live shipped function (read-only `importlib`, md5 verified before and after, no write to `relationships.jsonl`, file untouched at 0 rows): the same pair (A,B) carried across *k* distinct `source_id`s gives `co_occurrence_count` = 1,2,3,4,6 and `confidence` = **0.5, 0.5, 0.8, 0.8, 0.8**. So `relationship_extractor` is the one structural layer that reads *cardinality as a number* — and it converts it to a **two-value confidence bin at the unexplained threshold 3** (`0.8 if source_count >= 3 else 0.5`, `:104`). Nothing in the file derives the 3.

| Gate family | Reads cardinality? | Records the decision? | Reaches `compute_composite_score`? |
|---|---|---|---|
| `json_connector._extract_relationships` (candidate ingest) | no — truthy test only | **no** (silent, §2.2) | no — it only decides *whether the edge exists to be projected* |
| `_context_score` (pairwise score) | no (measured, §2.1) | n/a | **yes** |
| `relationship_extractor` (stored-edge writer) | **yes**, as `co_occurrence_count` | **yes**, in `properties` | **no** — one-way arrow, `target_hint` never emitted |

**Two more dead knobs, and a knob read one gate up — the page's own title shape recurring.** `grep` over all of `/a0/usr` for non-backup `.py`:

| Config key (`relationship_extraction`) | Declared | Readers | Status |
|---|---|---|---|
| `enabled` | `DEFAULT_CONFIG:27` **and** live `ontology_config.json` | **zero** | **dead** — the module's own kill switch has no reader. `_59` gates its *own* block on `maintenance.enabled` (`:54,58`) and `_57` gates the memory-link branch on `promote_memory_links` (`:652`), but nothing reads `relationship_extraction.enabled`. The extraction layer can only be switched off by disabling the two hooks that import it. |
| `max_hops_for_path_analysis` | `:32` | **zero** | **dead** — zero hits tree-wide |
| `min_confidence_to_surface` | `:30` | `_57_memory_maintenance.py:680-683` — **the caller**, not the module | read **one gate upstream**: the caller fetches the key and passes it as the module's `min_confidence` positional; the module never defaults from config |
| `co_occurrence_min_sources` | `:28` | `relationship_extractor.py:57` | live, measured above |
| `temporal_window_days` | `:29` | `relationship_extractor.py:221` | live |

This is the **fourth and fifth instance** of the declared-but-unread pattern in this stack (`blocking_strategies`, `_identifier_score`'s threshold, and now `enabled` + `max_hops`), and the `min_confidence_to_surface` row is the page's own title shape again: **the field is real, but the reader sits one gate away from the module that declares it**, so reading the module alone under-reports what is honoured.

## 3. What this changes about the synthesis's claims

1. **"Exactly one reader" was scoped too narrowly.** The synthesis ran over `/a0/usr/ontology/**/*.py` and found one. Widened to the plugins tree and the stored-edge world there are at least **five** further read sites of `type`, target identity, or edge count. Its honest restatement — *"no structural reader reaches the score"* — is the correct form, and this cycle supplies the reader list that makes it precise rather than asserted.
2. **"Topology-blind" is right about the score, wrong about the pipeline.** The pipeline is not topology-blind; it is **admission-gated and topology-blind downstream of the gate**. The gate is the one place a structural decision is actually made, and it is made by a truthy test that leaves no trace.
3. **The drawing report's category-(3) failure is instantiated one layer earlier than found.** The synthesis located an unvalidated-mapping instrument in `_context_score`. The gate is a second instance of the same category with a different face: not a *reading* whose meaning is unvalidated, but a *discard* that is never recorded — no number is wrong, but no count is available either. Same defect class as cycle 1329's "records a fate, not a power".
4. **The benchmark page's `degree/adjacency/topology → 0/0/0/0/0/0/0` census stands**, and this cycle explains *why*: the census counted structural readers on the scoring path, and the only structural readers that exist are in the reporting/summary world.

## 4. What would refute this page

- Any shipped path converting a **stored** edge (`to_entity`/`to_entity_name`) into a **candidate** edge (`target_hint`). **Now tested rather than assumed** (§2.6): `grep -rn "target_hint"` over every shipped `.py` returns four sites, all candidate-side; the producer of stored edges emits `from_entity`/`to_entity` and never `target_hint`. A refuter here would need an emitter, not a reader.
- Any code reading `len(relationships)` and feeding it to an axis score or a threshold.
- Any `type`-content-dependent behaviour in `compute_composite_score` or `_context_score` (measured absent, §2.1).
- A gate that *does* record its drops (measured silent, §2.2) — which would make the discard observable and downgrade §3.3.

## 5. Honest limits

- **The live-queue census is vacuous.** `/a0/usr/ontology/ingestion_queue.jsonl` holds **4 rows, 0 carrying a `relationships` field**. The gate's real-world drop rate is therefore **unmeasured** — §2.2 is measured on hand-built dicts, not population data. Same fixture-data limitation recorded for the identifier axis.
- **`resolve_batch` never called**, per standing rule. All measurements are at the `_extract_relationships` / `_context_score` function level.
- **No AST pass.** The read-site inventory is `grep`-based over 200 shipped `.py` files under `/a0/usr/ontology` and `/a0/usr/plugins`; a dynamically computed key (`rel[k]` with `k` from a variable) would be invisible to it.
- **The stored-edge world is empty, so §2.6's writer census is also hand-built.** `/a0/usr/ontology/relationships.jsonl` holds **0 rows** — no `type`, no `confidence`, no `co_occurrence_count` exists in the population. Every §2.6 number is from fixtures I constructed, exactly as §2.2's gate census is. The one-way arrow is a property of *code*; whether it ever carries data in this deployment is **unmeasured**.
- **My first §2.6 probe was vacuous and I nearly published it.** The opening `extract_co_occurrence` sweep reported `0 edges` at every `n` (1,2,3,4) — which looked like a gate firing when it was a **fixture fault**: I populated `source_ids` while the function reads `provenance.source_id`/`provenance.record_id`, so every candidate fell into one empty group and `len(group) < 2` refused all of them. The corrected fixture (populating `provenance`) admits 1 edge at k=1 and moves confidence 0.5→0.8 at k=3. Same defect class as cycle 1335's RUN-1 (record fields placed at top level instead of inside `properties`, all axes returned zero): **a probe that returns zero on every arm has not measured the gate, it has failed to reach it.** A zero-arm with no positive control is indistinguishable from a broken fixture.
- **Corpus grounding was thin, and is said so.** `search_library` q="entity resolution relationship structure scoring pipeline" → **59 total_matches, 6 shown, top score 0.1528** (a Rasa NLU component chapter): no relevant grounding. `list_collections` this cycle: library **up** (`humble_bundle`, 526 books, 878,152 chunks, `ingest_running: false`); availability is not the blocker, relevance is. Every fact here comes from shipped source plus a live read-only probe.
