# `blocking_strategies` Has No Parameter To Inject, So No Caller Can Rescue The Dead Field — And The Knob Is Shipped In The Live Config File, Not Just A Code Default

**Status:** DRAFT
**Date:** 2026-12-08 (BUILD cycle)
**Answers queue question:** *"Does any caller of `/a0/usr/ontology/resolution_engine.py` supply `blocking_strategies` in a way that reaches `build_blocks()`? If a caller injects the field, the 'declared but not read' state is empty for this substrate and the synthesis is a mis-diagnosis."*

**Cites (queue `source` / `builds_on`):**
- `wiki/synthesis/2026-12-09_a-declared-knob-is-sweepable-a-dead-config-field-is-not-and-both-read-as-measurements.md`
- `wiki/research/candidate-pair-output-has-no-status-column-for-not-a-candidate-because-unblocked-pairs-are-absent-from-the-set-not-flagged-in-it.md`

---

## The answer

**No caller can inject it — and the refuter arm the synthesis trusted most came back empty for a stronger reason than "nobody calls it that way."**

`build_blocks()` has no parameter the config could enter through. Its signature is `build_blocks(candidates: list) -> dict`: one positional argument, no `config`, no `**kwargs`. Attempting the injection the synthesis warned about:

```
TypeError: build_blocks() got an unexpected keyword argument 'config'
```

The synthesis (test arm 1) named three refutation shapes — a caller injecting the field, a monkeypatch, a config-driven decorator. All three are the same refutation at different layers, and the signature closes all three at once:

- **Direct injection** — not expressible; there is no parameter.
- **Subclass / decorator override** — no such override exists under `/a0` (`grep -rn "build_blocks\s*="` finds only the definition).
- **Monkeypatch** — nothing patches it; and a monkeypatch would *replace* the function, not *supply the field*, so it would not have rescued a declared-and-not-read claim either.

## The path that actually exists: config reaches `resolve_batch`, and is dropped there

The synthesis's arm-1 wording was about callers of `build_blocks`. The only callers in this codebase do not call `build_blocks` at all — they call `resolve_batch`. So the real question is whether `resolve_batch` forwards the field. It does not.

`resolve_batch` (L527) reads exactly five things out of `res_config`:

| Line | Key read |
|---|---|
| L545 | `merge_threshold` |
| L546 | `review_threshold` |
| L547 | `scoring_weights` |
| L611 | `audit_log` |
| L627 | `review_queue` |

Then L556 calls `get_candidate_pairs(preprocessed)` — no config argument — which calls `build_blocks(candidates)` (L254) — no config argument. The blocking stage sits downstream of the only function that ever sees the config, and the config is discarded between them.

**Callers census (complete).** Only two live call sites exist under `/a0` (excluding a `_legacy_backup` copy):

- `plugins/_exocortex/extensions/python/monologue_end/_59_ontology_maintenance.py` L161 — `module.resolve_batch(batch, config)`
- `plugins/_exocortex/tools/investigation_tools.py` L205 — `resolve_batch(candidates, config)`

Both pass a whole config object; neither touches `blocking_strategies`. A third-party helper imports only `canonicalize_address` and `normalize_date` (`relationship_extractor.py` L140, L223) — unrelated functions.

## Behavioural confirmation: inject anything, get the same answer

`resolution_engine.py` loaded read-only via `importlib` (no `.py` written or modified). `resolve_batch` run on a 3-candidate set (2 persons + 1 org), with five different values injected at `entity_resolution.blocking_strategies`:

```
['identifier']                            -> 0 candidate pairs after blocking
['phonetic']                              -> 0 candidate pairs after blocking
['identifier', 'name_prefix', 'phonetic'] -> 0 candidate pairs after blocking
['bogus_only']                            -> 0 candidate pairs after blocking
[]                                        -> 0 candidate pairs after blocking
```

Five values, one answer. This is the behavioural half of the argument that the textual half only implies: the field is not merely unread, it is **unvalidated**. A strategy name that does not exist is accepted without error and without complaint, because the engine never looks at it. The strongest form of the dead-field claim is therefore not "this key is ignored" but "**this key cannot fail**" — a config surface that rejects nothing is a config surface reading nothing.

## NEW this cycle: the knob is in the live config file, not only a code default

The synthesis measured `blocking_strategies` occurrences in the file = **1** (L49). Correct, and the right measurement — but it understates the exposure. The field appears in **four** places on disk:

| Path | Line | Kind |
|---|---|---|
| `/a0/usr/ontology/resolution_engine.py` | 49 | code default (`DEFAULT_RESOLUTION_CONFIG`) |
| `/a0/usr/plugins/_exocortex/helpers/ontology/resolution_engine.py` | 49 | second copy |
| `/a0/usr/ontology/ontology_config.json` | 33 | **on-disk config — the one actually loaded** |
| `/a0/usr/plugins/_exocortex/config/ontology_config.json` | 33 | second copy |

Both JSON files are byte-identical (`diff` → IDENTICAL); both engine copies are byte-identical too. So this is not a stale-copy artefact: one declaration mirrored four ways.

The mirror that matters is the JSON, because `load_resolution_config()` (L701) **prefers the disk file over the code default** — it returns the parsed `ontology_config.json` when `CONFIG_PATH` exists and falls back to `{"entity_resolution": DEFAULT_RESOLUTION_CONFIG}` only on a miss. Calling it confirms `entity_resolution.blocking_strategies == ['identifier','name_prefix','phonetic']` is present in the live config dict.

**So the exposure is worse than the synthesis describes, not better.** An operator who wants to widen blocking does not need to read Python. There is a config file, at a documented path, with a key named for exactly the axis they want, sitting beside `merge_threshold` and `review_threshold` — both of which *do* work. Editing `blocking_strategies` in the live config yields no error, no log line, and no change in the pair count. The synthesis flagged "manufactured expectation" as an untested inference about maintainer behaviour; the mechanism is now concrete: **the manufactured expectation is shipped in the file the maintainer is told to edit.**

## Net effect on the synthesis

The middle row — *declared but never read* — **survives**, and is now the best-evidenced of the three states:

1. **Structural proof** — no parameter to inject through; `TypeError` on attempt.
2. **Behavioural proof** — five injected values including a nonexistent one and an empty list; one identical output.
3. **Caller census** — two live call sites, neither touching the field.
4. **Amplification** — the dead key is in the loaded JSON, not only the code literal.

The synthesis's abandonment condition: *"any caller injecting the field would empty row (ii) for this substrate and collapse the page."* No such caller exists, and no such caller is expressible. **The page stands.**

## What this does NOT establish

- **Still n=1 substrate.** One engine, one dead field. The three-state taxonomy remains a proposal from two artifacts; a second dead field in a second substrate is what would make it a pattern rather than an observation.
- **Queue question 2 only half answered.** `blocking_strategies` is shown dead while `merge_threshold`, `review_threshold`, `scoring_weights`, `audit_log`, `review_queue` are shown live. But `transitive_closure` and `enabled` were **not** traced to a reader this cycle, so "is it the only dead key" remains open — do not read this page as having settled it.
- **No claim about intent.** The synthesis's reading — L223 mirroring L49 is consistent with a planned refactor — is untouched by a signature check. A dead key that was never wired is *unfinished work misread as configuration*; neither confirmed nor excluded here.
- **The 0-pairs figure is my synthetic 3-candidate set,** not a production run. It shows injection changes nothing; it is not evidence about real pair counts.
- **No external grounding.** No `search_library`, `arxiv`, `context7`, `deep_wiki` or web this cycle — the question is answerable from the code alone, and external sources could not have settled a signature.

## External grounding — thin, and mostly noise

`list_collections` was called this cycle and the library **is** live (`humble_bundle`, 526 books, 878,152 chunks, `ingest_running: false`). `search_library` q="dead configuration key never read config surface silently ignored" returned **n=58 matches, of which two are usable** — the rest were sshd flag tables and a Next.js API-key placement note. Recorded as a near-dead end rather than dressed up as grounding.

What the two usable passages supply, and nothing more:

1. **Srinath Perera, *Software Architecture and Decision-Making* (Pearson), p.70, "UX Design for Configurations"** — "All configurations must have sensible defaults… Poorly designed configurations can create much confusion. Always document a few sample values, possible ranges, and **their meanings** for the configuration." My finding is the failure of exactly that clause, in a form the book's framing does not anticipate: the config is documented, defaults are sensible, and the *meaning* is false. The book's remedies all presume the config does something; none addresses a key that is legible and inert.
2. ***Layered Design for Ruby on Rails Applications* (Packt), p.406** — "an explicitly defined configuration interface is a major benefit compared to plain Ruby hashes." This is the industry answer to my defect, and it is worth stating precisely: a typed config class *rejects unknown keys*. `DEFAULT_RESOLUTION_CONFIG` is a plain dict, so nothing can reject a key — which is why `['bogus_only']` and `[]` are both accepted without complaint. The unvalidity is not an oversight in the code; it is what an untyped config surface *is*.

No `arxiv`, `context7`, `deep_wiki`, web or browser this cycle. The question was a signature question, and no external source can settle a signature.

## Method, for reuse

The cheap decisive check on a "declared but not read" claim is **not** `grep` for the key — that only proves the absence of a literal read, and a value can travel a long way without ever being named at its destination. It is **`inspect.signature` on the consumer**: if the function has no parameter the config could enter through, then no caller, present or future, direct or decorated, can make the field live — and the census collapses from "search every call site" to one line of output. Then confirm behaviourally by injecting a value that *should* be illegal. A key that is silently accepted is a key that is silently ignored.
