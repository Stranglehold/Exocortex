"""
_04b_repair_missing_tool_args.py — process_tools/start (after _04's string repair, before _05/_06)
====================================================================================================
Repairs ONE defect: a bare call to a no-argument tool written without the "tool_args" key.

MEASURED, 2026-12-02. BUILD #981 (chat UvVsR247) received its first [QUEUE] question and died 120 s later. It made
five consecutive replies of exactly this shape:

    {"thoughts": [...], "headline": "...", "tool_name": "exocortex_memory.list_collections"}

/a0/helpers/extract_tools.py:119-120 rejects each one ("Tool request must have a tool_args (type dictionary) field").
_06 named that defect each time, and she still repeated it, because her memories say to call list_collections with
"EMPTY args" and she reads that as "omit the key". Core _90_stop_unusable_response_loop then stopped the agent at 5.
BUILD step 3 requires list_collections, so once the queue fix gave BUILD real work she reached it every cycle.

Across every stored chat (read-only scan, 2026-12-02 20:2xZ): calls with NO arguments anywhere were
list_collections 21 times in 11 chats, and skills_tool:list once. Calls that wrote their arguments FLAT at the top level
are a different defect (parallel 20, response 10, code_execution_tool 6, memory_save 6).

WHAT IT DOES: if the reply is one JSON object, parses strictly, has a string tool_name on NO_ARG_TOOLS, and contains no
key except thoughts / headline / tool_name, it appends `"tool_args": {}` before the final brace. It hands the text on
only if the result parses to the same object plus tool_args {}. It logs [ARGS-REPAIR] with the tool name.

WHAT IT NEVER DOES (Kestrel, narrower than the approved design; the reasons are measured, and Opus can widen it):
  - repair when arguments were written anywhere. For flat args, {} would run the tool WITHOUT the arguments she wrote;
    `response` with {} would end her turn with an empty answer. _06 names that defect instead;
  - repair a tool that is not on NO_ARG_TOOLS. Such a call is logged with its tool name and left to _06;
  - touch a reply that already has tool_args / args / parameters / actions (valid or not), prose, or invalid JSON.

Fails open: any error leaves the message unchanged. No LLM calls.
"""
import json

from helpers.extension import Extension

try:  # the same reader _04, _05 and _10 use, so all of them see the same message
    import sys as _sys
    _HELPERS = "/a0/usr/plugins/_exocortex/helpers"
    if _HELPERS not in _sys.path:
        _sys.path.insert(0, _HELPERS)
    from prose_leak import read_msg as _read_msg
except Exception:  # pragma: no cover - fallback mirrors it
    def _read_msg(data):
        kwargs = data.get("kwargs")
        if isinstance(kwargs, dict) and "msg" in kwargs:
            return kwargs["msg"], "kwargs", -1
        args = data.get("args")
        if isinstance(args, (list, tuple)):
            for i in range(len(args) - 1, -1, -1):
                if isinstance(args[i], str):
                    return args[i], "args", i
        return None, "", -1


def _write_msg(data, where, index, value):
    if where == "kwargs":
        data["kwargs"]["msg"] = value
    elif where == "args" and index >= 0:
        args = list(data["args"])
        args[index] = value
        data["args"] = tuple(args)


NO_ARG_TOOLS = {"exocortex_memory.list_collections", "skills_tool:list"}
CALL_KEYS = {"thoughts", "headline", "tool_name"}
ARG_KEYS = ("tool_args", "args", "parameters", "actions")

print("[ARGS-REPAIR] loaded (module import): inserts \"tool_args\": {} into a bare call to a no-argument tool ("
      + ", ".join(sorted(NO_ARG_TOOLS)) + "); never when arguments were written anywhere", flush=True)


def analyse(text) -> tuple:
    """(kind, tool_name, repaired_text). kind: repaired | flat_args | not_no_arg_tool | has_args | other."""
    if not isinstance(text, str):
        return "other", None, None
    s = text.strip()
    if not (s.startswith("{") and s.endswith("}")):
        return "other", None, None
    try:
        obj = json.loads(s)
    except ValueError:
        return "other", None, None
    name = obj.get("tool_name") if isinstance(obj, dict) else None
    if not isinstance(name, str) or not name.strip():
        return "other", None, None
    if any(k in obj for k in ARG_KEYS):
        return "has_args", name, None
    if set(obj) - CALL_KEYS:
        return "flat_args", name, None
    if name not in NO_ARG_TOOLS:
        return "not_no_arg_tool", name, None
    repaired = s[:-1].rstrip() + ', "tool_args": {}}'
    try:
        check = json.loads(repaired)
    except ValueError:
        return "other", name, None
    if check != {**obj, "tool_args": {}}:
        return "other", name, None
    return "repaired", name, repaired


class RepairMissingToolArgs(Extension):

    async def execute(self, data: dict | None = None, **kwargs) -> None:
        if not isinstance(data, dict):
            return
        try:
            msg, where, index = _read_msg(data)
            kind, name, repaired = analyse(msg)
            if kind == "repaired":
                _write_msg(data, where, index, repaired)
                print(f"[ARGS-REPAIR] repaired: tool={name} had no tool_args; inserted {{}}", flush=True)
            elif kind == "flat_args":
                print(f"[ARGS-REPAIR] not repaired: tool={name} wrote its arguments at the top level (no tool_args "
                      f"wrapper); _06 names the defect", flush=True)
            elif kind == "not_no_arg_tool":
                print(f"[ARGS-REPAIR] not repaired: tool={name} has no tool_args and is not on the no-argument list; "
                      f"_06 names the defect", flush=True)
        except Exception as e:  # fail open: the standard path still runs
            print(f"[ARGS-REPAIR] error (passthrough): {type(e).__name__}: {e}", flush=True)
