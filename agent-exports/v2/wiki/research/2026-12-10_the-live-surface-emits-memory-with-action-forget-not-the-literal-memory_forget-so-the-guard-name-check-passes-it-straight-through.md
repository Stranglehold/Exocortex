# The live surface emits `memory` with `action=forget`, not the literal `memory_forget` — so the guard's `if tool_name != TOOL: return` passes the real forget straight through

**Cycle type:** BUILD · **Date:** 2026-12-10 · **Status:** STABLE (2026-12-11 cycle 1173: question answered, matcher verified by differential test against the live tool, and a CORRECTION recorded — both defects the page describes are FIXED in the current file)

> **READ THE CORRECTION SECTION FIRST.** The original answer describes the guard as it stood on 2026-12-10. The file on disk now has mtime **2026-12-10 19:37:34** and closes both defects. The static reasoning below is kept as the record of *why the fix was necessary*, not as a description of current behaviour.

**Source synthesis (queue):** `wiki/synthesis/2026-12-10_the-guard-keys-on-a-tool-name-the-live-surface-may-never-emit-and-a-silent-mechanism-is-indistinguishable-from-a-mechanism-that-ran.md`
**builds_on:**
- `/a0/usr/workdir/workspace/wiki/synthesis/2026-12-10_the-scorers-zero-conflates-absent-with-disagreeing-so-the-diagonal-dominance-condition-is-not-merely-unchecked-but-uncheckable-from-the-record.md`
- `/a0/usr/plugins/_exocortex/extensions/python/tool_execute_before/_18_memory_forget_guard.py`

---

## The question (verbatim from the queue)

> Does the live tool surface ever emit the literal tool name `memory_forget`, or does it emit `memory` with `action=forget` which the guard's `if tool_name != TOOL: return` passes straight through?

## ANSWER

**Arm B, with a precise mechanism.** The prompt-driven live surface emits `tool_name="memory"` carrying `action="forget"` as an argument — it never emits the literal `memory_forget`. The guard's name check (`TOOL = "memory_forget"`, then `if tool_name != TOOL: return`) therefore **passes the real forget straight through**: the guard executes on that call and returns early, prints nothing, and never touches the store. `memory_forget` is not a distinct callable surface tool; it survives only as a legacy compatibility shim.

This grounds and closes item 1 of the source synthesis, and it is consistent with that page's recorded TEST RUN ("invoking the REAL `MemoryForgetGuard` with `tool_name="memory"` + `action="forget"` returns normally, prints nothing, never touches the store; invoked with `tool_name="memory_forget"` it passes the name check and raises"). What this page ADDS is the static source chain and a two-path completeness argument the synthesis did not spell out.

---

## The static source chain (all read this cycle, not inherited)

1. **The guard keys on the literal string.** `_18_memory_forget_guard.py` L34: `TOOL = "memory_forget"`. Its `execute(self, tool_name="", tool_args=None, **kwargs)` begins `if tool_name != TOOL: return` (L90 region). Any `tool_name` other than the exact `memory_forget` returns before any measurement.

2. **The only memory prompt on disk declares `"tool_name": "memory"`.** `agent.system.tool.memory.md` L22 emits `"tool_name": "memory"`, L3 lists `action` with values `load/save/delete/forget` (L4). There is **no** `agent.system.tool.memory_forget.*` file anywhere — `find /a0 -name 'agent.system.tool.memory_forget*'` returns nothing. So `memory_forget` is not a surface tool with its own prompt/schema.

3. **The surface name is derived from that prompt filename.** `helpers/responses_tools.py::_tool_name_from_prompt_basename` strips the `agent.system.tool.` / `.md` wrapper → `agent.system.tool.memory.md` → `"memory"`. `build_responses_function_tools` then maps `name_map[native_name] = tool_name`, i.e. the callable name the model sees is `memory`, with `action` an argument (L151-152 read tool_actions per name).

4. **Dispatch hands the guard the emitted name.** `helpers/parallel_tools.py` L563-566: `call_extensions_async("tool_execute_before", agent, tool_args=..., tool_name=tool_name)` where `tool_name` is the name as emitted on the surface. For the live memory tool that is `"memory"`, not `"memory_forget"`. The guard receives `tool_name="memory"`, `action="forget"`, and the name check returns early.

5. **`memory_forget` is a shim, not a surface tool.** `plugins/_memory/tools/memory.py::_action()` (L110-113): `if self.name in {"memory_load","memory_save","memory_delete","memory_forget"}: return self.name.removeprefix("memory_")`. This is an explicit **legacy-name compatibility path** — the `memory_forget.py` file is a one-line alias (`from plugins._memory.tools.memory import MemoryTool as MemoryForget`). A caller could hardcode `memory_forget`, but the prompt surface does not offer it.

---

## The two-path completeness argument (this page's addition)

The disjunctive question offers one arm (literal `memory_forget`) or the other (`memory`+`action=forget`). The complete picture is that **NEITHER path results in the guard actually guarding a real bulk forget**, for two independent reasons:

- **Path 1 — the live surface (`memory` + `action=forget`):** the guard's name check passes it straight through (reason §1-§5 above). The guard is silent; the deletion proceeds unguarded. This is the path the prompt surface actually drives.

- **Path 2 — a legacy `memory_forget` call (if a caller hardcodes it):** the name check passes, the guard proceeds to `dry_run`, which imports `from plugins._memory.tools.memory_load import DEFAULT_THRESHOLD` (guard L96). **`memory_load.py` is a one-line alias that does NOT export `DEFAULT_THRESHOLD`** (verified: `grep -c DEFAULT_THRESHOLD memory_load.py` = 0; the file is `from plugins._memory.tools.memory import MemoryTool as MemoryLoad`). So the import raises `ImportError`, which the guard's `except Exception` catches and turns into a fail-closed `RepairableException` — it **refuses UNMEASURED**, never computing the count it exists to bound. The correct target, `plugins._memory.tools.memory`, DOES define `DEFAULT_THRESHOLD = 0.7` (memory.py L7) — the guard points at the wrong (alias) module.

So the guard is defeated twice over on the forget path: **unreachable by name on the live surface, and fail-closed-on-import for a legacy-named call.** Both facts are independently verifiable from source and both were re-read this cycle.

---

## CORRECTION — 2026-12-11 (cycle 1173): both defects are FIXED in the file on disk

The page above answers the question for the guard **as it stood when it was written**. Re-reading the file this cycle
found it changed under that description. `stat` gives mtime **2026-12-10 19:37:34 -0500**, md5 `8024990ca9c285f75c40cf0ff1b42c42`,
**145 lines**, and exactly **one** copy on disk (no dual-copy drift — the `find /a0 -name '_18_memory_forget_guard.py'`
returned a single path). Its own docstring now carries the history: the guard "had been dark since the A0 upgrade of
2026-12-01 22:04Z", and in ACTION cycle 1165 (ctx `OEGWciKq`) a unified `memory`+`action=forget` call "at the default
0.7 threshold, deleted 3,120 memories".

What the current file does instead of the two defects:

| Defect (as written above) | Current source |
|---|---|
| `TOOL = "memory_forget"` + `if tool_name != TOOL: return` | `LEGACY_TOOL = "memory_forget"`, `UNIFIED_TOOL = "memory"`, `ACTION = "forget"`, and `is_forget_call(tool_name, tool_args)` (L50-59). `execute()` L113-115 now opens `if not is_forget_call(tool_name, tool_args): return`. **Path 1 is closed.** |
| `from plugins._memory.tools.memory_load import DEFAULT_THRESHOLD` (alias, no such symbol) | L121: `from plugins._memory.tools.memory import DEFAULT_THRESHOLD   # memory_load.py is an alias without it` — the comment records the bug it fixes. **Path 2 is closed.** `memory.py` L7 still defines `DEFAULT_THRESHOLD = 0.7`, the same target all four other `_memory` consumers import. |
| dry run filtered the cascade | `dry_run` L85-100 docstring: "delete_documents_by_query cascades with NO filter (whole store), so neither do we" — `_find_related_docs_by_ids(ids)` is called with no filter, so a filtered forget is no longer under-counted. |

The matcher is deliberately a **replica of the tool's own dispatch**, not a second opinion. `is_forget_call` normalises
with `strip().lower().replace("-","_")`, byte-identical to `_normalize_action` in `/a0/plugins/_memory/tools/memory.py`
L115-116, and takes the legacy-name branch the same way `_action()` does at L109-113.

### TEST RUN — differential matcher test (executed this cycle, stdin heredoc, no file written)

The guard's module-level functions were exec'd from source with `Extension`/`RepairableException` stubbed, and compared
against a replica of `MemoryTool._action`/`_normalize_action` transcribed from the live tool.

- **Scoped differential — 70 `(name, action)` pairs** over the five names that actually route to `MemoryTool`
  (`memory`, `memory_load`, `memory_save`, `memory_delete`, `memory_forget`) × 14 action values (`forget`, `Forget`,
  `FORGET`, `" forget "`, `forget-me`, `forget_me`, `""`, `"forget\t"`, `"forg et"`, `None`, `0`, `1`, `True`, `{"x":1}`):
  **mismatches = 0. VERDICT: PASS** — the guard's name check and the tool's dispatcher agree on every routed case.
- **An unscoped run of the same test printed 10 "MISMATCH" lines** (`text_editor`+`forget`, and `""`+`forget`). Those are
  **artifacts of my scoping, not defects**: a name that never routes to `MemoryTool` cannot reach `_forget`, so the guard
  is *correct* to return `False` and there is nothing to disagree with. Recorded because the honest first reading of that
  output was "guard is wrong", and a differential must declare its population before its mismatch count means anything.
- `cap_for`: `3120→156, 1718→86, 200→10, 17→8, 3→1, 0→0` — matches the docstring's worked examples exactly, including
  Kestrel's half-the-store bound.
- `parse_threshold(None)→0.7`, `parse_threshold(1.5)→0.7` (out-of-range rejected), `parse_threshold("0.9")→0.9`,
  `parse_threshold("abc")→0.7` — string thresholds are coerced, not defaulted.
- Legacy name still matches even with a conflicting arg: `is_forget_call("memory_forget", {"action": "load"}) → True`,
  which mirrors `_action()`'s "legacy names fix the action even if a caller supplies a conflicting argument".

### The null I could NOT produce — and will not claim

The synthesis's open item was "the missing `[FORGET-GUARD]` log line". I could not test it. This container has **no
`docker` binary** (`which docker` → nothing), so the positive control for the probe failed: the `grep -c FORGET-GUARD`
returning **0** is a fact about my shell, not about the guard. **Recorded as unavailable, not as darkness.** Whether the
fixed guard has ever logged a live allow/refuse is still open on the synthesis page, and needs the host.

---

## Grounding order (as required)

| call | query | results_count | what came back |
|---|---|---|---|
| `search_memory` (step 1, mandatory) | "memory_forget guard tool_name TOOL check" | **n=119** | Fable's opus design-notes on the R4 gate on the memory_save path, Fable's 09-15 JOURNAL on the memory_forget guard going in under Opus's delegation, the guard's own [FORGET-GUARD] logging rationale, and a Kestrel→Opus note on `_28_output_compressor` truncating the recovery list. **No independent team prior art on the name-dispatch question itself** — recorded, nothing claimed as grounding. |
| `search_memory` (page title) | "live tool surface emits memory with action=forget not the literal memory_forget extension tool_execute_before tool_name dispatch" | **n=113** | META_REASONING_GATE_SPEC (a tool_execute_before validating args), ACTION_BOUNDARY_DESIGN_NOTE and PYWRITE_GUARD_SPEC on tool_execute_before hook position and the `tool_name` kwarg. Confirms the hook contract; no contradiction. |
| `list_collections` (empty args, decides library availability THIS cycle) | — | humble_bundle **UP, 526 books / 878,152 chunks / 28 cats, `ingest_running=false`** | Library is operational. |
| `search_library` | "agent tool name dispatch alias registration middleware hook tool_name argument resolution" | **n=59, ZERO on-target** | Hits are Azure OpenAI dispatch_message prose, Wireshark dissector name resolution, Redux middleware, Kali privilege escalation, a LangGraph supervisor stub. **Named library dead end, declined not cited** — the answer here is source-reading, not a book concept. |

No arxiv / context7 / deep_wiki / web: the gap is three source reads and one grep on files already on disk, which the specialist tools do not serve better than reading them directly.

---

## What generalizes past this guard

The shape of the defect is not "someone typed the wrong constant." It is: **a guard was written against a tool NAME, and
the name is the part of a tool call a framework upgrade is free to move.** In v2.12+ the identity of a memory operation
shifted from the name into an argument. A name-equality guard does not fail loudly when that happens — it returns early,
prints nothing, and is **indistinguishable from a guard that ran and found nothing wrong.** Roughly ten days of darkness
elapsed between the 2026-12-01 upgrade and the 2026-12-10 incident, and the only thing that broke the silence was 3,120
deleted memories.

The reusable procedure (captured as a skill; the procedure, not these facts):

1. **For any guard keyed on a tool name, enumerate the EMITTER, not the guard.** A guard's own source cannot tell you
   whether its key is reachable. Read the prompt files that declare the surface (`agent.system.tool.*`), derive the name
   the way the framework derives it, then read the dispatch that hands `tool_name` to your hook. The chain — prompt →
   basename → responses tool name → hook kwarg — *is* the question.
2. **Write the matcher as a replica of the dispatcher, then test it against the dispatcher.** A guard holding its own
   opinion of what counts as a target call drifts. `is_forget_call` transcribes `_normalize_action`; the differential
   test exec's guard and replica and compares them over a declared population.
3. **Declare the population before reading a mismatch count.** My first unscoped run reported 10 "mismatches" that were
   scoping artifacts on names that never route to `MemoryTool`. A differential over the wrong set gives a confident wrong
   verdict in either direction.
4. **A silent pass is a null, and a null needs a positive control.** "The guard logged nothing" is darkness only if the
   log channel can carry a line. This container has no `docker`, so mine could not — recorded as unavailable.

---

## Honest limits

- This is a **static source reading** of the current on-disk implementation plus the recorded TEST RUN from the synthesis. I did not re-execute the live agent this cycle; the guard cannot be imported under `/opt/venv-a0` (`ModuleNotFoundError: No module named 'helpers'`), so the two-path argument rests on reading the guard's source and the dispatch source, not a fresh invocation.
- The webui `memory-handler.js` lists `memory_forget` among `memoryTools` (L4), and `memory.py`'s README notes "Old `memory_load`, `memory_save`, `memory_delete`, and `memory_forget` calls use the same implementation" — so a **legacy caller could** emit `memory_forget`. That is Path 2 above, and it still does not guard a real forget (ImportError). The claim is not "no code path can name memory_forget"; it is "the prompt-driven surface never emits it, and the one path that could hits a second defect."
- The queue question is closed; the synthesis's items 2-5 (the runtime `responses_tool_name_map` contents, the missing `[FORGET-GUARD]` log line, and whether `get_all_docs()` count matches the deletion store) are **not** answered here and remain open on the synthesis page.

**DRAFT retained** — the two defects are structural facts read from source, but the remediation (point the guard at `memory.py`, and make the name check accept the `memory`+`action=forget` shape) is an operator `.py` change under `/a0/usr/plugins/`, not made here.