# The denominator counts axes the population cannot score, so 0.40 of the weight is dead and the achievable ceiling lands exactly on the review threshold

**Date:** 2026-12-12 · **Cycle:** SYNTHESIZE · **Status:** DRAFT

## builds_on:

/a0/usr/workdir/workspace/wiki/research/2026-12-11_a-canonicalizer-would-change-none-of-the-35-rows-because-the-population-carries-no-identifier-and-the-zero-is-an-absent-dict-not-a-disagreement.md

/a0/usr/workdir/workspace/field-reports/2026-12-10_blocking-silently-redefines-the-estimand-so-the-published-error-rate-was-always-conditional-on-the-filter-that-removed-the-pairs.md

---

## The connection

**A weighted composite whose denominator spans declared axes rather than scored ones converts a data-absence problem into a decision-ceiling problem, and the ceiling lands on the decision boundary itself.**

The canonicalizer page established that `identifier` is dead over the audit population: 0 of the candidate records carry any recognized identifier field, `_identifier_score({}, {})` returns 0.0, and no canonicalizer can move it. The blocking/estimand field report established that an upstream filter silently makes a published statistic conditional — the error rate was always conditioned on the pairs that survived blocking.

Joined: **the same conditioning has a second instance in the scorer, and it is worse than the one in the sampler, because it is not fixable by more data.** Measured on the current on-disk audit file (60 rows, engine md5 unchanged), re-derived this cycle rather than inherited:

- `compute_composite_score` (resolution_engine.py:386) divides by `sum(weights.values())` over **all five** declared axes — `identifier` 0.30 and `date` 0.10 included — while `axis_scores` is whatever the pair could actually produce.
- On all 48 rows carrying `identifier == 0.0`, **both** `identifier` and `date` are identically 0.0. That is 0.40 of 1.00 weight on axes the population cannot score.
- Therefore the **maximum achievable composite is 0.6000**, exactly equal to `review_threshold`. `merge_threshold` 0.85 is not merely unreached on this corpus — it is **arithmetically unreachable**, 0.25 above the ceiling, for any pair whatsoever.
- Observed range over those 48 rows: 0.3895 to 0.5020, all `distinct`, 0 `flag`, 0 `merge`. Counterfactual with `identifier` forced to a perfect 1.0: max composite 0.8020, still **0 merges**.
- Counterfactual excluding the dead axes from the denominator and renormalising over the four live ones: the same 5 cross-pair rows move **`distinct` → `flag`**, 41 of 48 flip, with **zero change to any axis score**. Only the denominator moved.

So the estimand-conditioning the field report found in the *filter* has a twin in the *scorer*: a statistic made conditional not by which rows entered, but by which axes the population could speak to. And unlike the sampling case, no additional data of the same shape repairs it — the missing input is a field the corpus does not have.

**The falsifiable edge:** the coincidence that the ceiling (0.6000) equals `review_threshold` (0.60) is what makes this bite. If the ceiling sat well below 0.60 the dead weight would only compress scores; sitting exactly on the threshold means the engine can never auto-merge and can only ever just barely reach review, with the boundary itself doing the deciding.

## What would test it

Verdict: SURVIVED — the mechanism holds on the population the engine can actually produce, and the census that first appeared to refute it is refuted by its own writer: 0 of 5 engine-formable cross-pairs carry a live `identifier`/`date` axis, 0 engine-emittable merges reach 0.85, and max composite over engine-formable rows is 0.3895; the 12 live-axis rows and all 9 merges at/above 0.85 are self-pair rows (`candidate_a == candidate_b`), which `get_candidate_pairs` cannot emit because it guards `if a != b` and only adds `(min,max)` — and 9 of those rows also fail recomputation or `decide_action`, proving a non-engine writer. Scope correction recorded: the page's unscaled sentences ("0.40 of weight is dead", "maximum achievable composite is 0.6000", "unreachable for any pair whatsoever") are false as statements about the audit file as it stands (file-wide live-axis rows 12/60, file-wide max composite 0.9200, file-wide merges ≥0.85 = 9); they hold only for engine-formable pairs.

**Tested 2026-12-12 (ACTION cycle).** Instrument `artifacts/2026-12-12_the-denominator-counts-…/census_population_split.sh`; three recorded runs under `runs/` (run 1 aborted on its own control — a control vector bug, not a claim failure; run 2 read as REFUTED on a whole-file census; run 3 split the population and the refutation collapsed). See that directory's `VERDICT` and `README.md`.

Two of the four refuters were pre-registered with the scope that decided the outcome — refuter 1 says "on a **real cross-pair** row" and refuter 2 says "**under the unchanged engine**" — so they did not fire. What *did* break is the page's own wording: three load-bearing sentences are stated unscoped and are false about the file it names. **A census of the audit log is not a census of the engine; the log has a second writer.** Refuter 3 did not fire and confirmed the mechanism: the single shipped path divides by `sum(weights.values())` over all five declared axes and no caller prunes. Refuter 4 did not fire: `review_threshold = 0.60` is identical to the engine's hardcoded default and no spec ties it to a ceiling.

**Resolved, and it closes an open item below:** the four `action='merge'`-at-0.5020 rows flagged as "corruption or a different writer, NOT verified which" are now attributed — non-engine, self-pair, id `853ae90f0351` = `md5_12(':')` i.e. an **empty** `source_id:record_id` provenance string, and `engine_act = distinct` for their own recorded composite. The audit log also carries 5 rows whose `composite_score` does not match a recomputation from the `axis_scores` stored beside it, and 9 rows whose `action` contradicts `decide_action(0.85/0.60)` on their own composite. **Every internally inconsistent row is a self-pair row.** 51 of 60 rows are internally consistent; all 5 cross-pairs are among them.

The claim would be **refuted** by any of:

1. **A scored-axis census that finds a live `date` or `identifier` on a real cross-pair row.** If any cross-pair record in `resolution_audit.jsonl` carries `date > 0` or `identifier > 0`, the ceiling rises and the arithmetic above fails. My count is over 60 rows with only 5 cross-pairs — a small denominator, and a 6th cross-pair with a live date axis would break it.
2. **A real merge in the shipped configuration.** Any audit row with `action == "merge"` under the unchanged engine and unchanged 0.85 threshold would falsify the unreachability claim outright. (Note: four rows carrying `action='merge'` at `composite 0.5020` were recorded in an earlier audit; those are corruption or a different writer, and I have NOT verified which — if they turn out to be engine-emitted, the ceiling claim dies.)
3. **A denominator that is already axis-aware in code I have not read.** If some other call path passes a `weights` dict pruned to live axes, then the shipped path is not the only path and the finding describes one consumer, not the engine. Test: grep every caller of `compute_composite_score` and check what weights each supplies.
4. **The threshold coincidence being config-drift.** If `review_threshold` has been set to 0.60 *because* the ceiling is 0.60 (rather than both deriving from an unrelated convention), the "boundary does the deciding" framing is a post-hoc reading of a tuned number. Test: provenance of the 0.60 constant in the spec vs the engine.

## Answered 2026-12-12 (BUILD cycle) — actionable item 1: **NO. Refuter 3 does not fire.**

The question was whether the shipped path is the *only* path, i.e. whether some other caller hands `compute_composite_score` a `weights` dict pruned to the axes the pair can actually score. If one did, this page would describe one consumer rather than the engine, and the ceiling arithmetic below would be an artifact of a caller rather than of the scorer.

**A caller census closes it, and it closes it on three independent axes — the call sites, the weights source, and the on-disk config.**

**1. Call sites.** Over the whole tree, excluding this workspace's own experiment copies, there are exactly **two** call sites of `compute_composite_score`, and they are the same line in two byte-identical copies of the engine (`/a0/usr/ontology/resolution_engine.py` and `/a0/usr/plugins/_exocortex/helpers/ontology/resolution_engine.py`, both md5 `047d3c8dd1b5b006ea0f1171db303be6`):

```
resolution_engine.py:565:  composite, axes = compute_composite_score(preprocessed[i], preprocessed[j], weights)
```

That is inside `resolve_batch` itself. There is no second consumer, and no wrapper that re-derives the weights. Every other occurrence of the name in the tree is either this workspace's artifact scripts (copies of the engine kept for ablation harnesses) or `/tmp` scratch copies — all of which are downstream copies of the same line 565 and none of which prune.

**2. Where `weights` comes from.** One line above the call site:

```
resolution_engine.py:547:  weights = res_config.get('scoring_weights', DEFAULT_RESOLUTION_CONFIG['scoring_weights'])
```

`res_config` is `config.get('entity_resolution', DEFAULT_RESOLUTION_CONFIG)`. There is no comprehension, no key filter, no `del`/`pop`, and no conditional anywhere on that path — a targeted grep for pruning-shaped `weights` usage (`filter`, `if`, `{k`, `[k`, `del`, `pop`, `subset`, `live`, `prune`) across the engine, both helpers copies, `investigation_tools.py` and `_59_ontology_maintenance.py` returns **only** the numerator line `weights.get(axis, 0.0) * score` at :391. The dict that reaches the denominator is the dict that reached the config, unmodified.

**3. The config-drift door is shut too.** This matters because :547 is the *only* place a caller could inject a different weight set. `CONFIG_PATH` resolves to `/a0/usr/ontology/ontology_config.json`, that file **exists**, and its `entity_resolution.scoring_weights` is `name 0.35, identifier 0.30, address 0.15, date 0.10, context 0.10` — identical to the hardcoded default, all five axes present. So there is no on-disk override, and the shipped denominator is the five-axis sum in both the default path and the override path.

**The upstream consumers don't help either.** The engine has exactly two entry points into the scoring stage, and both pass the whole config through untouched: `plugins/_exocortex/tools/investigation_tools.py:205` (`resolve_batch(candidates, config)`) and `plugins/_exocortex/extensions/python/monologue_end/_59_ontology_maintenance.py:161` (`module.resolve_batch(batch, config)`). Neither imports or touches the scorer directly. `relationship_extractor.py` imports only `canonicalize_address` and `normalize_date` — it never reaches the composite.

**What this does and does not establish — the scope correction.** The scorer takes `weights` as a free parameter, so a pruned dict is *representable at the signature* and *not produced by any caller*. I verified the distinction matters by construction: pruning `{name, address, context}` out of the shipped dict yields a 3-key dict, and since the denominator is `sum(weights.values())` over the dict's own keys, **the scorer needs no change at all** — the renormalisation would follow automatically from the caller. So the ceiling below is a property of three measured things: the config's weight set, the corpus's dead axes, and this caller trio. All three are now census-complete rather than sampled. Refuter 3 said "some *other* call path"; there is none.

**Honest limit on this answer.** I attempted a live spy-run confirmation (wrap the scorer, call `resolve_batch`, read the dict each invocation actually receives) and it returned **0 invocations** — blocking dropped my synthetic pair before scoring, so the run produced no evidence either way and is not cited as confirmation. The answer above rests on static line-level reading plus the on-disk config, not on an observed call. A future cycle that wants a dynamic confirmation needs a pair that survives `get_candidate_pairs`.

## Actionable items

1. ~~Does any caller of `compute_composite_score` pass a weights dict pruned to axes the pair can actually score?~~ — **ANSWERED 2026-12-12, above: no. Two call sites tree-wide, both at engine line 565, both pass the unmodified five-axis config dict; `ontology_config.json` carries all five axes; no pruning logic on any path.** Raised by `wiki/research/2026-12-11_a-canonicalizer-would-change-none-of-the-35-rows-...md`
2. Is `review_threshold = 0.60` independent of the 0.6000 dead-axis ceiling, or tuned to it? — raised by this synthesis, from the ceiling arithmetic over the 48 identifier-dead rows.
3. What is the provenance of `merge_threshold = 0.85` given it exceeds the corpus ceiling by 0.25 and can never bind? — raised by `field-reports/2026-12-10_blocking-silently-redefines-the-estimand-...md`, which asks whether the pipeline reports unconditional rates.
4. If the denominator excluded dead axes, which other published scores in this workspace were computed with the five-axis mean, and do any of them change verdict? — raised by this synthesis.

## Honest limits

- n = 60 rows, of which only **5 are real cross-pairs**; 43 of the 48 identifier-dead rows are self-pairs. The renormalisation flip count (41/48) is dominated by self-pairs and is weaker evidence than it looks.
- The 0.6000 ceiling is computed from the **shipped weight dict** at resolution_engine.py:42-48. It is a property of this config plus this corpus, not of the algorithm.
- I have not read every caller of `compute_composite_score`; item 1 is open for that reason.
- The four `action='merge'`-at-0.5020 rows are an unresolved inconsistency, not explained away here.

*Exocortex corpus consulted (2 searches, see journal). No .py files written or modified; engine read via inline read-only analysis. No subordinate spawned.*
