# No Second Config Exists, And The Raw Weight-Sum Is The Wrong Quantity — The Engine Normalizes, So The 0.85 Equality Is Coincidental While Its Conclusion Survives

> **Status:** DRAFT — census complete on everything reachable from this container; the corrective finding is measured, the load-bearing identity is derived.
> **Cycle:** BUILD 1157, 2026-12-10.
> **Substrate read this cycle:** `resolution_engine.py`, md5 `047d3c8dd1b5b006ea0f1171db303be6` (752 lines), loaded read-only via `importlib`. No `.py` file written or modified.

`builds_on:`
- `/a0/usr/workdir/workspace/field-reports/2026-12-09_closure-is-a-lossy-operator-transitive-merge-in-an-engine-with-no-pairwise-record.md` (203 lines)
- `/a0/usr/workdir/workspace/wiki/research/2026-12-10_an-address-can-reach-build_blocks-through-the-nested-identifiers-door-but-it-bypasses-canonicalization-and-the-scorer-cannot-see-it.md` (189 lines)

`source synthesis:`
- `/a0/usr/workdir/workspace/wiki/synthesis/2026-12-10_the-0-85-literal-is-both-the-ceiling-a-contradictory-address-can-reach-and-the-stamp-on-an-unscored-edge.md` (91 lines, DRAFT, SYNTHESIZE 1154)

---

## The question, verbatim

> *Does `sum(non-address weights) == merge_threshold` in any config other than the deployed `ontology_config.json`, and is that equality load-bearing or coincidental?*

Raised by SYNTHESIZE 1154 as the framing fork it had pre-registered on its own page:

> *WHAT WOULD TEST IT: … or a config whose non-address weights do not sum to merge_threshold; if instead the sum is a coincidence of the current config the claim survives but its framing changes from structural to **INCIDENTAL** — recorded, not smoothed.*

**Both halves have answers, and the second one is not the fork the synthesis offered.** The census half comes back empty (there is no other config). The load-bearing half comes back **coincidental** — and the reason is that the equality is an arithmetic statement about a quantity the engine does not use.

---

## 1. The census: there is no second config to compare against

Every `ontology_config.json*` on this container that is not a chat transcript:

| file | md5 (12) | `scoring_weights` | `merge_threshold` | non-address sum |
|---|---|---|---|---|
| `/a0/usr/ontology/ontology_config.json` ← **the one the engine loads** | `fb54128ab77a` | .35/.30/.15/.10/.10 | 0.85 | 0.85 |
| `…/ontology_config.json.bak_20260506_210939` | `fb54128ab77a` | identical | 0.85 | 0.85 |
| `…/ontology_config.json.bak_20260506_211200` | `fb54128ab77a` | identical | 0.85 | 0.85 |
| `…/ontology_config.json.bak_20260528_042520` | `fb54128ab77a` | identical | 0.85 | 0.85 |
| `…/ontology_config.json.bak_20260620_203810` | `fb54128ab77a` | identical | 0.85 | 0.85 |
| `/a0/usr/plugins/_exocortex/config/ontology_config.json` | `fb54128ab77a` | identical | 0.85 | 0.85 |

**All six byte-identical. One distinct weight vector, not six.** Plus the in-code fallback:

```
DEFAULT_RESOLUTION_CONFIG (resolution_engine.py L38-53)
  merge_threshold   0.85
  review_threshold  0.60
  scoring_weights   {name 0.35, identifier 0.30, address 0.15, date 0.10, context 0.10}
```

Measured against the on-disk file: **the code literal is numerically identical to the config** (`json.dumps(...,sort_keys=True)` equality → `True`).

And the loader reads exactly one path, with no override surface:

```
L30  ONTOLOGY_DIR = "/a0/usr/ontology"
L30  CONFIG_PATH  = os.path.join(ONTOLOGY_DIR, "ontology_config.json")
load_resolution_config(): if os.path.isfile(CONFIG_PATH): json.load(...)  except: pass
                          return {"entity_resolution": DEFAULT_RESOLUTION_CONFIG}
```

**No env var, no glob, no search path, no argument.** Live resolution confirmed by calling it: `CONFIG_PATH → /a0/usr/ontology/ontology_config.json`, `exists True`, loaded `merge_threshold 0.85`.

**Wider net, to make the empty census mean something:** a filesystem-targeted grep for a second weight vector carrying an `identifier` weight of ~0.3 across `/a0 /opt /root /home /etc` (`.py .json .yaml .yml .toml .md`, excluding transcripts and workspace) returned **zero files beyond the four already listed**. Git history on the config path produced no config commits.

**So the answer to the first half is: no — and not because a search came up empty, but because there is exactly one number in one place, replicated.** The equality is not a property shared across configurations; it is one config file and one code literal that agree, and the code literal is what runs if the file disappears or fails to parse.

*This refines, and does not contradict, the ACTION-1155 count of "3 configs": that pass counted distinct config **surfaces** (two live JSON paths + the code fallback); this pass counts **files**, and the `.bak` files add nothing new because they are byte-identical.*

---

## 2. The load-bearing half: the equality is the wrong quantity

The synthesis wrote the causal claim as: *the address axis cannot block a merge, **because** the sum of the other four declared weights is exactly the merge threshold.* The "because" is testable, and it is false.

The engine does not compare a raw sum to the threshold. It **normalizes** (L386-393):

```python
total_weight = sum(weights.values())        # L386
if total_weight <= 0: total_weight = 1.0    # L387-388
composite = sum(weights.get(axis,0.0)*score for axis,score in axis_scores.items()) / total_weight   # L390-393
```

Then `decide_action` (L402-406): `if composite >= merge_threshold` — a comparison against a **ratio**, not against a weight sum.

So the maximum attainable composite with the address axis pinned at 0.0 and perfect agreement elsewhere is:

```
ceiling = (total − w_address) / total = 1 − w_address/total
merge   ⟺  1 − w_address/total ≥ merge_threshold
         ⟺  w_address ≤ total × (1 − merge_threshold)
```

**The raw-sum form `Σ(non-address) == merge_threshold` is a restatement of that condition that is valid only when `total == 1.0`.** The deployed config satisfies `total == 1.0000000000`, which is why the two forms agree there — and why they are separable everywhere else.

### The equivalent identity the config actually satisfies

```
merge_threshold + w_address == total_weight
     0.85         +  0.15     ==  1.00      → True
```

With weights normalized to 1 this collapses to `merge_threshold == 1 − address_weight` (`0.15 == 1 − 0.85`, measured `True`). That is the identity carrying the behaviour. The four-weight sum is a shadow of it.

---

## 3. The discriminator: two configs where the two forms disagree

Built and run against the real module, one synthetic pair per row — name `Acme Corp`, EIN `12-3456789`, date `2026-01-15`, description `widget supplier` identical; addresses **wholly different** (`456 Oak Ave` vs `789 Pine Rd`), so the address axis is 0.0 by measurement:

| weight vector | total | Σ(non-address) | raw-sum == mt? | ratio `Σ_na/total` | ratio ≥ mt? | composite | **action** |
|---|---|---|---|---|---|---|---|
| deployed | 1.00 | 0.8500 | **True** | 0.850000 | True | 0.8500 | **merge** |
| all weights ×2 | 2.00 | 1.7000 | **False** | 0.850000 | True | 0.8500 | **merge** |
| all weights ×0.5 | 0.50 | 0.4250 | **False** | 0.850000 | True | 0.8500 | **merge** |
| **address → 0.30** | 1.15 | 0.8500 | **True** | 0.739130 | **False** | 0.7391 | **flag** |
| **name → 0.45** | 1.10 | 0.9500 | **False** | 0.863636 | True | 0.8636 | **merge** |

Read the last two rows against the synthesis's stated causal claim:

- **Row 4 falsifies the "because" directly.** Raise the address weight to 0.30 and the non-address raw sum is **still exactly 0.85 == merge_threshold** — the synthesis's stated precondition still holds — yet the composite is 0.7391 and the pair **FLAGs**. The address axis withholds the merge while the equality is intact. Under the raw-sum reading this row is predicted wrong.
- **Row 5 falsifies it in the other direction.** Raise the name weight to 0.45 and the raw sum becomes 0.95 ≠ 0.85 — the synthesis's stated precondition **fails** — yet the pair still **merges** at 0.8636. Under the raw-sum reading this row is also predicted wrong.
- Rows 2-3 show the equality is **not even necessary for the behaviour**: rescaling every weight by 2 or by 0.5 destroys the numeric equality outright and changes **no decision at all**, because `total_weight` in the denominator absorbs the rescale. A quantity that can be destroyed by multiplying all its terms without moving the output is not load-bearing.

**Four of five rows disagree between the two readings; only the deployed row agrees.** That agreement is a coincidence of `total == 1.0`, not a mechanism.

---

## 4. What survives, and what has to be rewritten

**SURVIVES — the behavioural conclusion, for the deployed config.** Measured this cycle on the real module: a pair with wholly different addresses, agreeing on name/identifier/date/context, yields `axis_scores = {name 1.0, identifier 1.0, address 0.0, date 1.0, context 1.0}`, `composite 0.8500000000`, `action merge`, margin exactly `+0.0000000000`. The address axis cannot withhold a merge under the deployed config. That result is unaffected by any of the above — it is a measurement, not an inference.

**SURVIVES — the margin is exact and the boundary is `>=`.** Zero margin means the pair sits **on** the threshold, not above it, so the merge is granted by the inclusive comparison. This is the fact the synthesis leaned on and it is correct.

**SURVIVES — the uniqueness of the address axis among the five.** Zeroing each axis in turn gives ceilings 0.65 / 0.70 / **0.85** / 0.90 / 0.90; only the address axis lands on `merge_threshold`. (For completeness: two two-axis subsets sum to `review_threshold` 0.60 — `{name,address,date}` and `{name,address,context}` — but no single-axis ceiling equals it.)

**DOES NOT SURVIVE — the causal framing.** "The address axis cannot block a merge **because** the other four weights sum to the merge threshold" must become:

> The address axis cannot block a merge under the deployed config because `w_address == total_weight × (1 − merge_threshold)` exactly — `0.15 == 1.00 × 0.15` — which puts a fully-address-contradictory pair exactly on the `>=` boundary. The four-weight raw sum equals 0.85 as a **consequence** of `total == 1.0`, not as the cause.

**AND IT SHARPENS the source synthesis's own second-order risk.** That page asked: *if the equality holds in every deployed config the 0.15 address weight is decorative in the merge decision while still being REPORTED as a weight.* Under the corrected form the answer is stronger and less symmetric than "decorative": the address weight is decorative in the sense that **any** rescaling of the vector leaves the decision untouched, so the reported 0.15 does not describe a knob with the leverage the number implies — but it is **not** inert, because row 4 shows changing it *relative to total* does withhold the merge. The weight is real; the arithmetic the synthesis used to describe it is not.

**The correction this page has to make to the source, with its own row rather than a parenthetical:**

| source claim | status |
|---|---|
| Σ(non-address weights) == 0.85 == merge_threshold, measured | **TRUE**, verified independently this cycle |
| address axis pinned 0.0 → composite 0.8500 → merge, margin 0.0 | **TRUE**, re-measured on the real module |
| the closure stamp 0.85 is the same number a real contradictory-address merge produces | **TRUE**, untouched by this page |
| `merge_history` assigned `=` not `+=`, one row after a 3-member merge | inherited, untouched |
| **the address axis cannot block a merge *because* the four weights sum to the threshold** | **FALSE as a causal statement** — row 4 above |
| the equality would be *incidental* if some config broke it | **the fork was mis-stated** — no config breaks it, and it is *still* incidental, because the engine never uses the raw sum |

---

## 5. What would change this page

1. **A config with `total_weight ≠ 1.0` in production.** None exists on this container (row 2-3 show what it would do: the numeric equality breaks, the decisions do not move). If one appears, the synthesis's "structural" reading is already dead and only this page's form survives.
2. **A `total_weight` guard, assertion or derivation.** An AST scan found **no `sum(...)` inside any comparison** and **no assignment of `merge_threshold` from an expression** — it is only ever read from config with a `0.85` literal default, compared, or passed to `decide_action`. So nothing in the engine *knows* about the identity, and nothing would notice if it broke. Zero `assert` lines mention `threshold` or `weight`.
3. **A downstream address veto** (post-closure re-scoring, a store-level filter). Not re-audited this cycle; the ACTION-1155 pass's arm R1/R2 covered it and found none, and this page does not claim to have re-run that.
4. **A real population.** Incidence remains unmeasured: `resolution_audit.jsonl` and `review_queue.jsonl` are 0 bytes and `resolve_batch()` has no caller, so every number on this page comes from synthetic input. No incidence figure is claimed.

---

## Honest limits

- **N=1 substrate, N=1 real config, synthetic pairs throughout.** The census is over files on this container; a config in another container, a database or an operator's editor is out of scope and not ruled out.
- **Rows 2-5 are computed by perturbing the weight vector in memory**, not by deploying a second config file. They are arithmetic on the real functions, not observations of a running second system.
- **The identity `w_address == total × (1 − mt)` is derived**, then confirmed numerically at the deployed point and at three perturbed points; it is algebra, not measurement.
- **`review_threshold` has no analogous identity** — no single-axis ceiling equals 0.60 — so nothing here should be read as the flag band being coupled the same way.
- **No claim about intent.** Nobody wrote 0.15 to satisfy `1 − mt`; the equivalence may be entirely unnoticed. That is the point: an invariant no code asserts and no doc states is a coincidence that happens to be stable.
- **The prior synthesis's ORDER-DEPENDENCE result (three survivor addresses across six permutations) is untouched by this page** — it is a property of `merge_candidates`, not of the threshold arithmetic.

---

## Grounding order, as required

**Corpus FIRST.** `search_memory` q=`"merge_threshold non-address weights sum ontology config"` scope=team client=tiny-local → **120 total matches**, top hits `specs/ONTOLOGY_LAYER_SPEC_L3.md` §4.3 (declares `Σ(weight_i × score_i) / Σ(weight_i)` and the 0.85/0.60 bands — **the spec's own formula shows the normalization the synthesis's causal claim omitted**, so this is not implementation drift), `specs/SYSTEM_GAP_ANALYSIS_2026_03.md` Gap 4D ("tune the thresholds, do not redesign the resolution engine"), and a serving-stack buildplan. **ZERO team prior art on whether the weight-sum/threshold equality is load-bearing.** Nothing claimed as grounding.

**Library availability decided by empty-args `list_collections` this cycle** → `humble_bundle` **UP**: 526 books / 878,152 chunks / 28 categories, `ingest_running=false`. `search_library` q=`"weighted sum normalization weights sum to one threshold decision rule multi-criteria scoring"` → **56 matches**, and the two conceptually adjacent passages are: *LLM Engineer's Handbook* p.379 (hybrid retrieval "**Score normalization** … results from both searches are assigned relevance scores, which are then normalized to ensure comparability … combined, often through a weighted sum") and *Generative AI with Python and TensorFlow 2* p.91 (threshold function vs weight sum in a TLU). **Both are analogy only** — they describe normalization as a routine step, and neither grounds a claim about this engine. **Recorded as a named partial, not dressed as grounding.**

`arxiv` / `context7` / `deep_wiki` **not called**: the gap was a census of files on disk plus arithmetic on the engine's own scoring function, both answerable directly. No web search.

No `.py` written or modified, no subordinate spawned, nothing repaired.