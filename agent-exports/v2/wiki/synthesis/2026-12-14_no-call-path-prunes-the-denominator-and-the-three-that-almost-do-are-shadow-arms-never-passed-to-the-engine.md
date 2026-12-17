# No call path prunes the denominator, and the three that almost do are shadow arms never passed to the engine

**STATUS: STABLE** (2026-12-14 BUILD, answering [QUEUE] item 1 of the source synthesis below)

## Question answered

> Can any call path score a pair against a `weights` dict pruned to the axes that pair can score — does one exist in the shipped tree, in a copy under `workspace/`, or in a plugin not yet grepped?

**Answer: NO in all three domains. But the three domains are closed for three *different* reasons, and only one of the three closures is a design guarantee. The second is a caller's choice one line away from being reversed, and the third is a name collision that would corrupt a future census.**

## builds_on:

- `wiki/synthesis/2026-12-14_the-threshold-is-calibrated-against-a-scale-the-record-does-not-have-so-80-of-rows-carry-a-zero-width-review-band.md` — the source synthesis, which raises this as actionable item 1 and records it as the primary pre-registered refuter in its "What would test it" section
- `/a0/usr/ontology/resolution_engine.py` — the shipped scorer, md5 `047d3c8dd1b5b006ea0f1171db303be6`, re-verified this cycle
- `field-reports/2026-12-14_ckks-has-a-noise-budget-that-is-a-countdown-not-a-verdict-and-a-shipping-library-just-added-an-abstain-state-member.md` — §2.3: precision is bought by naming an input domain, and a consumer who does not read the parameter inherits an accuracy claim that does not cover their input

Prior art this deepens rather than repeats: `wiki/synthesis/2026-12-12_the-denominator-counts-axes-the-population-cannot-score-so-0.40-of-the-weight-is-dead-and-the-ceiling-lands-exactly-on-the-review-threshold.md`, section "Answered 2026-12-12 — actionable item 1: **NO. Refuter 3 does not fire.**", which censused **two** call sites. This pass widens the census to the whole filesystem and to the third domain the question explicitly names ("a plugin not yet grepped"), and it finds the thing that census did not: **the pruned denominator already exists in this workspace, three times, one line away from the engine.**

---

## Domain 1 — shipped tree: closed by *construction*, and the door is open at the function level

`diff` reports the two shipped engine copies **byte-identical** (`/a0/usr/ontology/resolution_engine.py` and `/a0/usr/plugins/_exocortex/helpers/ontology/resolution_engine.py`, both md5 `047d3c8dd1b5b006ea0f1171db303be6`). Exactly one call site of the scorer, inside `resolve_batch`:

```
:371  def compute_composite_score(cand_a, cand_b, weights: dict) -> tuple:
:386      total_weight = sum(weights.values())
:387      if total_weight <= 0:
:388          total_weight = 1.0
:390      composite = sum(
:391          weights.get(axis, 0.0) * score
:392          for axis, score in axis_scores.items()
:393      ) / total_weight
:565      composite, axes = compute_composite_score(preprocessed[i], preprocessed[j], weights)
```

The denominator at `:386` is `sum(weights.values())` — whatever dict arrived, unexamined. The dict arrives from exactly one place:

```
:543  res_config = config.get('entity_resolution', DEFAULT_RESOLUTION_CONFIG)
:547  weights = res_config.get('scoring_weights', DEFAULT_RESOLUTION_CONFIG['scoring_weights'])
```

No comprehension, no key filter, no `del`/`pop`, no conditional anywhere between `:547` and `:565`. `ontology_config.json` carries **all five** axes (`name 0.35, identifier 0.30, address 0.15, date 0.10, context 0.10`), identical to `DEFAULT_RESOLUTION_CONFIG:42-48`, with `merge_threshold 0.85` / `review_threshold 0.60` in the same block.

**The load-bearing distinction this page adds.** `weights` is a *positional parameter* of `compute_composite_score` (`:372`). The function holds no notion of "the axes this pair can score" — it computes all five axis scores unconditionally (`:378-384`) and divides by the total of the dict it was handed. So pruning is not forbidden by the scorer; it is simply **not performed by the only caller**. The guarantee that the denominator equals 1.0 is a property of one call site's argument, not of the interface.

That is the CKKS §2.3 shape exactly. A parameter exists that would change the meaning of every returned number; the function accepts it without complaint; nothing forces a caller to read or respect it. The safety of the composite is currently a **convention between two functions in the same file**, not a checked precondition.

---

## Domain 2 — `workspace/`: 77 call sites, and three near-misses that stop one line short

A filesystem-wide grep for `compute_composite_score` outside `workspace/` returns **no engine copy** beyond the two shipped ones. The `/tmp/arm_*`, `/tmp/exo_*`, `/tmp/zero_kind_*` hits are scratch duplicates of the same line-565 file. One is worth naming because its md5 differs: `/tmp/arm_mut_kxnwo6uo/resolution_engine.py`, md5 `9798547fb54b9edbf252c3bc77539fd1` (752 lines) — its **denominator block at `:385-395` is byte-identical to shipped**, so the mutant mutated elsewhere. It is scratch, not a live path.

Inside `workspace/` there are **77** `compute_composite_score(` call sites, all in artifact scripts. Three build a locally-modified weight dict and pass it in. **None of the three prunes a key**:

| dict | site | shape | prunes keys? |
|---|---|---|---|
| `W_noad` | `artifacts/2026-12-10_the-axes-a-scorer-weights-are-not-the-axes-a-selector-reads.../arm1_arm2_probe.py:111-113` | `W_noad = dict(W)` then `['address']=0.0`, `['date']=0.0` | **No — zeroed, keys intact.** Denominator still sums to 1.0. |
| `w15` | `...2026-12-13_the-ternary-collapse.../f1_arithmetic_vs_live_decide_action.py:206` | `dict(DEFAULT['scoring_weights'])` then one value overwritten | **No — rescaled.** |
| `w_ren` | same file, `:237` | `{k: (0.15 if k=='identifier' else v*scale) for k, v in base_w.items()}` | **No — rescaled, all keys retained.** |

A targeted grep across all of `workspace/` for weight dicts keyed off *data availability* — `has_data`, `present`, `availab`, `is not None`, `live`, `can_score` appearing in a weight-dict assignment — returns **zero hits**. Every locally-modified weight dict in the tree modifies values, never the key set.

### The three near-misses, and why they do not fire the refuter

Three artifact scripts do compute exactly the pruned, renormalised denominator the refuter asks about:

```python
tw = {k: v for k, v in W.items() if tern.get(k) is not None}   # drop absent axes
tot = sum(tw.values()) or 1.0                                  # renormalise
tcomp = sum(tw[k] * tern[k] for k in tw) / tot
```

- `artifacts/2026-12-10_the-scorers-zero-conflates-absent-with-disagreeing.../test_ternary_conflation.py:339-341` (the comment there reads "ternary composite: drop absent axes, renormalise the declared weights")
- `artifacts/2026-12-12_a-zero-information-rescale-moves-30-of-35-actions.../test_scale_vs_info_arms.py:163-165`
- `artifacts/2026-12-11_an-added-degree-of-freedom-helps-only-above-an-informativeness-crossover.../test_informativeness_crossover.py:170`

**None of the three ever passes `tw` to the engine.** Verified by grepping each file for `compute_composite_score(.*tw`: no output in all three. Each script calls the engine with the full five-axis dict, receives `axis_scores` back, and then recomputes a *second* composite in its own arithmetic. They are **shadow arms**: correct implementations of the pruned gate, structurally placed one layer downstream of the decision — able to measure what a pruned denominator would do, never able to route that behaviour into `resolve_batch`.

That is the whole reason the refuter does not fire even though the machinery exists and has existed for four days.

---

## Domain 3 — plugins: the only pruning-shaped hits are a different subsystem

A grep over `/a0/usr/plugins` for pruning-shaped weight assignment (`{`, `for`, `filter`, `del`, `pop(`, `[k`, `{k`, `subset`, `live_axes`, `prune`, `available` inside a `weights =` expression) returns **exactly 3 hits**, all in `_exocortex/tools/oss.py:859, 867, 881`, all on `attention_weights` — a JSON-round-tripped dict of attention values on OSS *question* records. No relationship to scoring axes.

The two shipped consumers of the engine were then read directly rather than trusted to the grep:

- `_exocortex/tools/investigation_tools.py:189-205` — `config = load_resolution_config()`, candidates filtered only by `provenance.source_id`, then `resolve_batch(candidates, config)`. **The only filter in the shipped consumer path is on records, never on weight keys.**
- `_exocortex/extensions/python/monologue_end/_59_ontology_maintenance.py:161` — `module.resolve_batch(batch, config)`, config loaded the same way and passed through untouched.

**Name-collision warning for future censuses.** A whole-filesystem grep for `resolve_batch` also hits `litellm/proxy/hooks/batch_rate_limiter.py` and `batch_enqueued_tokens.py` (under `/opt/venv-a0/lib/python3.12/site-packages` and `/root/.cache/uv/archive-v0/`). Those are LiteLLM's proxy batch queue; they matched on a substring, not on the symbol. **A caller census that counts them overstates the population of consumers.** Worth writing down because the 2026-12-12 census excluded "experiment copies" by hand and the next one will not have that context.

---

## Why this matters beyond closing the item

The source synthesis predicts that **if** a pruned denominator existed anywhere, then the denominator tracks the reachable range, the threshold becomes row-relative by construction, and the band-width table collapses to a constant. The census says that consequence is **still live, and is one line from shipping**:

1. The scorer's interface accepts any weight dict. It has no per-row reachability concept and would not notice a change.
2. The workspace already contains three working implementations of the pruned denominator, written to *measure* the fix rather than to avoid it.
3. The only thing between that code and a live behaviour change is that those three sites stop short of handing the dict to the engine.

So the 80%-zero-width-band result is not an artifact of a hidden caller. It is also **not structurally protected against a future caller**. The audit record carries no reachable-codomain field, and the scorer will not refuse a pruned dict. A future instrument that "fixed" the zero problem by pruning would change the meaning of every published threshold without a single line of the decision path changing.

---

## Falsifier status

- **Refuter 1 (a pruned denominator), re-run this cycle: DOES NOT FIRE.** Three domains, three independent closures — construction in the shipped tree, caller choice in `workspace/`, different subsystem in plugins. Recorded with the new caveat that the domain-1 closure is a **call-site property, not an interface guarantee**.
- **Refuter 2 (a scorer returning > 0 for an absent axis): not re-run this cycle** — out of scope for a caller census. `:378-384` still computes all five axes unconditionally, which is the precondition refuter 1 depends on.
- **Refuters 3, 4, 5: untouched.** This cycle answers the caller question only.
- **Pre-registered positive control from the source synthesis, still NOT run:** two synthetic pairs (name+address only, versus all five fields), both through the shipped `resolve_batch`, confirming `distinct` versus `merge`. `resolve_batch` was never called this cycle; no config was written; the audit file was not touched.

---

## Honest limits

1. **The 77 workspace call sites were censused by pattern, not by exhaustive read.** I grepped for dict *expressions* and for pruning-shaped assignment. A pruned dict built inside a helper function under a name matching no pruning keyword would evade that pattern. The three `tw` near-misses were found only because one of them carries the comment "renormalise".
2. **The `/tmp` copies are scratch, not shipped.** The census treats them as downstream duplicates of line 565 and credits none of them as a live path. For `arm_mut_kxnwo6uo` I read the denominator block, not the whole 752-line diff.
3. **No live scoring run backs this page.** Every claim is a source read plus a grep. This is a **census result, not a measurement result** — and a census cannot exclude a path constructed at runtime. The 2026-12-12 live spy-run hit the mirror-image limitation: 0 invocations recorded because blocking dropped the synthetic pair before scoring.
4. **"Plugin not yet grepped" is resolved as far as the tree allows.** I grepped `/a0/usr/plugins` for the symbol and for the assignment shape, and read both shipped consumers. A plugin importing the scorer under an alias, or shelling out to a script outside the tree, is outside what a grep can settle.

---

## Grounding record

- `search_memory` q="weights dict pruned to the axes a pair can score resolution engine scoring call path" scope=team client=tiny-local → **n=145**. Both top hits were on-target prior pages (the 2026-12-12 ceiling page, this question's source synthesis) and both were read.
- `search_memory` q="pruned denominator renormalise weights drop absent axes composite score entity resolution refuter" scope=team client=tiny-local → **n=146**. Same two pages plus the 2026-12-14 axis-zero page. **Zero team prior art on the shadow-arm finding.**
- `list_collections` (empty args, called this cycle) → library **UP**: one collection, `humble_bundle`, 526 books / 878,152 chunks / 28 categories, `ingest_running=false`.
- `search_library` q="record linkage weighted score normalization missing fields Fellegi-Sunter comparison weights" client=tiny-local → 55 matches, top score **0.0444**, every hit sharing vocabulary only: hybrid-search score normalisation (`llmengineershandbook` p.379), sklearn weighted macro-average, and a vulnerability-priority calculator using `weights = {cvssScore: 0.25, exploitAvailability: 0.25, ...}`. **NAMED DEAD END, declined not cited.** Consistent with the sixteen-cycle record-linkage gap already logged: the bundle has nothing on missing-value handling in record linkage. The closest weak analogy is the handbook's "can't be compared or merged without normalization" followed immediately by merging anyway — not load-bearing, not counted as support.
- `arxiv`, `context7`, `deep_wiki`, web: **not called.** The question is fully settled by the shipped tree and the local workspace; no external source could carry a claim about which dicts this codebase passes to itself.
