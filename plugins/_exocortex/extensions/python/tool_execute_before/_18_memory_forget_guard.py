"""
memory_forget guard (tool_execute_before, _18_)
================================================
Refuses a memory_forget call that would delete more of the store than a bounded cleanup can mean.

Why (2026-09-14/15): Aporia's memory store was emptied twice in one day by her own memory_forget calls, 1,710 of
1,713 at 04:21 UTC and 1,717 of 1,718 at 18:17 UTC (MAINTAIN cycle 573, query "confirmed via sleep_findings.json
output consolidation zero-finding state", meant for about three entries). The tool hands the query to
delete_documents_by_query with the default 0.7 threshold, include_exact=True and cascade=True, deletes a page of a
hundred at a time until a page comes back short, then deletes everything related to what it removed, and reports the
number only after it has done it. She noticed both times ("Deleting 1717 memories is concerning") and could not stop it.
Ruling (Opus under delegation, 2026-09-15 04:1x UTC): hard cap max(10, 5 % of the store); refuse, return the count,
log the query; no override argument. The agent narrows the query or decides not to.

How: before the tool runs, walk the same selection the tool would (threshold matches with the tool's own threshold
and filter, exact-text matches, then the cascade of documents whose metadata references any of those ids) WITHOUT
deleting, count it against the cap, and raise RepairableException with the count when it is over. A0 turns that into
the tool's error response, so she reads "would delete N of M, refused" instead of "memories_deleted: 1717".

Fails closed: if the dry run cannot run (memory plugin API moved, store unreadable), the call is refused with the
reason, because a guard that fails open is the hole it was built to close. A legitimate one-to-three-entry forget
that hits the closed guard costs one refused call and one log line; a wipe costs the store.

Logs one line either way: [FORGET-GUARD] allowed|refused ... so docker logs carry the count and the query.

2026-12-10: THIS GUARD HAD BEEN DARK SINCE THE A0 UPGRADE OF 2026-12-01 22:04Z. It worked on v2.9 (2026-09-15 07:54: refused
22 of 23, then allowed 1 of 23; Fable/JOURNAL.md). The upgrade shipped one unified `memory` tool: a forget now arrives as
tool_name="memory" with tool_args["action"]="forget" (MemoryTool.execute normalises the action: strip, lower, '-' to '_').
The check here compared tool_name to "memory_forget" only, so every unified forget passed untouched. In ACTION cycle #1165
(ctx OEGWciKq, ~20:5xZ) one such call, a ~55-word verbatim query at the default 0.7 threshold, deleted 3,120 memories.
The legacy name "memory_forget" still resolves (MemoryTool._action fixes the action from the name), so BOTH forms are
matched now. Two more defects fixed with it: DEFAULT_THRESHOLD was imported from tools/memory_load.py, a one-line alias
that does not re-export it (ImportError, so the legacy form was refused for the wrong reason); and the dry run passed the
filter to the cascade, while delete_documents_by_query cascades over the whole store (it calls
_find_related_docs_by_ids(removed_ids) with no filter), so a filtered forget was under-counted.
"""
import math
import sys

from helpers.extension import Extension
from helpers.errors import RepairableException

CAP_FLOOR = 10          # never below this many on a store that can afford it, so cleanup stays possible
CAP_FRACTION = 0.05     # never above this share of the store
SAMPLE = 8              # matched entries quoted in the refusal, so she can see WHY the query is wide
LEGACY_TOOL = "memory_forget"   # the old per-action tool name; A0 still resolves it, and it always forgets
UNIFIED_TOOL = "memory"         # the v2.12+ tool; it forgets when its action normalises to "forget"
ACTION = "forget"
_EXOCORTEX_HELPERS = "/a0/usr/plugins/_exocortex/helpers"   # memory_action.py lives there (12-15)
_DRIFT_WARNED = {"done": False}
_KNOWN_NON_FORGET = ("save", "load", "delete")   # actions the local fallback lets through on drift


def _local_forget_verdict(tool_name, tool_args) -> bool:
    """This guard's own normalisation (8024990c), the fallback when the shared helper is missing or reports
    drift (Opus's amendment, 2026-12-15). True: the legacy forget name, a unified call whose action is forget,
    or a unified call whose action cannot be read (CLOSED). False: not a memory call, or a unified call whose
    action is a known non-forget (save, load, delete), which is not dangerous and passes."""
    name = str(tool_name or "")
    if name == LEGACY_TOOL:
        return True
    if name != UNIFIED_TOOL:
        return False
    action = (tool_args or {}).get("action") if isinstance(tool_args, dict) else None
    return str(action or "").strip().lower().replace("-", "_") not in _KNOWN_NON_FORGET


def is_forget_call(tool_name, tool_args) -> bool:
    """True when A0 would run MemoryTool._forget for this call (plugins/_memory/tools/memory.py execute/_action).

    Since 12-15 this asks the shared helper, helpers/memory_action.py (Opus's spec, design-notes/2026-12-12-
    shared-memory-action-helper.md). When the helper is missing or reports drift, it falls back to this guard's
    own check (_local_forget_verdict): forgets and unreadable memory calls are measured (CLOSED); save, load
    and delete pass, with the drift warning; other tools pass. Opus amended the spec to this on 12-15: CLOSED
    for everything would have stopped all of her memory for the nine days of the 12-01 break.
    """
    try:
        if _EXOCORTEX_HELPERS not in sys.path:
            sys.path.insert(0, _EXOCORTEX_HELPERS)
        import memory_action
        state = memory_action.status
    except Exception as e:
        memory_action, state = None, "UNAVAILABLE: %s: %s" % (type(e).__name__, e)
    if state != "OK":
        if not _DRIFT_WARNED["done"]:
            _DRIFT_WARNED["done"] = True
            print(f"[FORGET-GUARD] memory_action {state[:160]}; using this guard's own check: forgets and "
                  f"unreadable {UNIFIED_TOOL!r} calls are measured, save/load/delete pass", flush=True)
        return _local_forget_verdict(tool_name, tool_args)
    return memory_action.memory_action(tool_name, tool_args) == ACTION


def cap_for(store_size: int) -> int:
    """Opus's ruling max(10, 5 %) bounded by half the store (Kestrel's note, 2026-09-15): on a store that has
    already been emptied the floor of 10 would be most of what is left, and that store is the one to protect.
    1,718 → 86; 200 → 10; 17 → 8; 3 → 1; 0 → 0."""
    n = max(0, int(store_size))
    ruled = max(CAP_FLOOR, int(math.ceil(CAP_FRACTION * n)))
    return min(ruled, n // 2)


def _snippet(doc, width: int = 90) -> str:
    text = " ".join(str(getattr(doc, "page_content", "") or "").split())
    return text[:width] + ("…" if len(text) > width else "")


def parse_threshold(value, default: float) -> float:
    try:
        t = float(value)
    except (TypeError, ValueError):
        return default
    if not (0.0 <= t <= 1.0):
        return default
    return t


async def dry_run(db, query: str, threshold: float, filter: str) -> dict:
    """Count what memory_forget would delete, the way delete_documents_by_query selects it, deleting nothing.
    Returns {"store": M, "threshold": a, "exact": b, "cascade": c, "total": n}. Raises on any API mismatch."""
    all_docs = db.db.get_all_docs()
    store = len(all_docs)
    ids: set[str] = set()
    hits = await db.search_similarity_threshold(query, limit=max(store, 1), threshold=threshold, filter=filter)
    for d in hits:
        ids.add(str(d.metadata["id"]))
    n_threshold = len(ids)
    exact = db._find_exact_query_docs(query, filter, ids)      # the tool passes include_exact=True
    for d in exact or []:
        ids.add(str(d.metadata["id"]))
    n_exact = len(ids) - n_threshold
    # The tool passes cascade=True, and delete_documents_by_query cascades with NO filter (whole store), so neither do we.
    related = db._find_related_docs_by_ids(ids) if ids else []
    n_cascade = len({str(d.metadata["id"]) for d in related or []} - ids)
    sample = [_snippet(d) for d in list(hits)[:SAMPLE]]
    if len(sample) < SAMPLE:
        sample += [_snippet(d) for d in list(exact or [])[:SAMPLE - len(sample)]]
    if len(sample) < SAMPLE:
        sample += [_snippet(d) for d in list(related or [])[:SAMPLE - len(sample)]]
    return {"store": store, "threshold": n_threshold, "exact": n_exact, "cascade": n_cascade,
            "total": n_threshold + n_exact + n_cascade, "sample": sample}


class MemoryForgetGuard(Extension):

    async def execute(self, tool_name: str = "", tool_args: dict | None = None, **kwargs) -> None:
        if not is_forget_call(tool_name, tool_args):
            return
        args = tool_args or {}
        query = str(args.get("query") or "")
        filter_ = str(args.get("filter") or "")
        try:
            from plugins._memory.helpers.memory import Memory
            from plugins._memory.tools.memory import DEFAULT_THRESHOLD   # memory_load.py is an alias without it
            threshold = parse_threshold(args.get("threshold"), DEFAULT_THRESHOLD)
            db = await Memory.get(self.agent)
            counts = await dry_run(db, query, threshold, filter_)
        except Exception as e:  # fail closed
            msg = (f"memory_forget refused: the deletion guard could not measure what this call would delete "
                   f"({type(e).__name__}: {e}). Nothing was deleted. Report this; do not retry the same call.")
            print(f"[FORGET-GUARD] refused (dry run failed: {type(e).__name__}: {e}) query={query[:160]!r}", flush=True)
            raise RepairableException(msg)
        cap = cap_for(counts["store"])
        if counts["total"] > cap:
            print(f"[FORGET-GUARD] refused: would delete {counts['total']} of {counts['store']} "
                  f"(threshold {counts['threshold']}, exact {counts['exact']}, cascade {counts['cascade']}; cap {cap}; "
                  f"similarity {threshold}) query={query[:160]!r} filter={filter_[:80]!r}", flush=True)
            shown = "\n".join(f"  - {s}" for s in counts["sample"]) or "  (no text available)"
            raise RepairableException(
                f"memory_forget refused: this query would delete {counts['total']} of {counts['store']} memories "
                f"(cap {cap}: {counts['threshold']} by similarity at {threshold}, {counts['exact']} exact, "
                f"{counts['cascade']} by cascade). Nothing was deleted. The first {len(counts['sample'])} it would "
                f"have taken:\n{shown}\nmemory_forget is for one to a few specific entries: narrow the query to the "
                f"exact wording of the entries you mean, raise the threshold, or add a filter; never use it for "
                f"broad cleanup."
            )
        print(f"[FORGET-GUARD] allowed: would delete {counts['total']} of {counts['store']} (cap {cap}) "
              f"query={query[:160]!r}", flush=True)
