"""
_05_shape_repair.py — repair the SHAPE of a tool call before A0's context doctor judges it.

Hook: message_loop_result (sorts after core _05_leaked_tool_call, before core _05_truncated_response and the
_context_doctor plugin's _10_context_doctor; A0 sorts extensions from every path by file name).

WHY (Kestrel, 2026-12-06; spec Opus/design-notes/2026-12-06-shape-repair-plugin.md, md5 1fb9dd1e):
  A0 v2.12's _context_doctor runs json_repair on every text reply. When the result is still not a tool call
  (a string tool_name AND a dict tool_args) it stores the reply, warns "Your reply did not include a valid tool
  call" and sets skip_default_processing, so process_tools never runs. Our process_tools/start repairs
  (_04, _04b, _05, ...) therefore never see a failing reply. The doctor fixes SYNTAX (prose, fences, truncation);
  what it cannot fix is SHAPE:
    - arguments written at the top level beside tool_name instead of inside tool_args (#986: five `parallel`
      calls with tool_calls/wait at the top level; core stopped the cycle after the fifth);
    - a no-argument tool called with no tool_args at all (audit: exocortex_memory.list_collections, 13);
    - argument keys leaked beside a present tool_args, at the top level or inside a parallel item (#986:
      scope/top_k beside an item's tool_args, which the parallel tool ignores).

WHAT IT DOES (deterministic; no LLM call):
  Acts only on a reply A0 would REJECT (an accepted call is never reshaped), and only when the WHOLE reply is
  exactly one JSON object by A0's own root scanner, parsed by A0's own parser
  (json_parse_dirty), with a non-empty string tool_name. Then:
    FLAT   tool_args missing: every non-frame key moves into a new tool_args.
    EMPTY  tool_args missing and nothing to move: insert {} ONLY for tools that take no arguments (NO_ARG_TOOLS).
    LEAK   tool_args present: non-frame keys beside it move in; tool_args wins on a conflict (logged).
    ITEMS  for parallel, the same three rules applied to each tool_calls item.
  Frame keys never move: thoughts, headline, tool_name, tool_args; only identifier-like keys that are not
  thought/tool_name variants move (junk keys stay where A0 already ignores them). Alias forms A0 already accepts (`tool`, an
  `args` dict, `actions`, type=function) are left alone. The repaired text must be accepted by A0's own
  extract_tool_request, or the reply is left exactly as it was.

WHAT IT DOES NOT DO:
  - Fabricate a tool_name, or a tool call from thoughts-only text (that is the doctor's retry path, by design).
  - Insert {} for a tool that needs arguments (an empty `response` would end the turn with nothing).
  - Touch syntax: prose, fences, several objects, truncation. Those stay with the doctor.
  - Set skip_default_processing, or change the 5-strikes stop. The doctor still runs after this.
"""

from __future__ import annotations

import json
import re
from typing import Any

from helpers import extract_tools
from helpers.extension import Extension

FRAME_KEYS = ("thoughts", "headline", "tool_name", "tool_args")
# Only keys that look like argument names move. The 2026-12-06 replay over 4,419 stored replies found models also
# emit thoughts_2, tool_name_reset, an empty key, and JSON fragments as keys; moving those would hand tools junk.
_ARG_NAME = re.compile(r"^[A-Za-z][A-Za-z0-9_]{0,63}$")
_NOT_ARGS = ("thought", "headline", "tool_name", "tool_args", "reasoning")
NO_ARG_TOOLS = frozenset({
    "exocortex_memory.list_collections",
    "exocortex_memory.list_sources",
    "exocortex_memory.index_status",
    "skills_tool:list",
})

print("[SHAPE-REPAIR] loaded (module import): message_loop_result, runs before _10_context_doctor; repairs tool-call "
      "shape only (flat args, leaked keys, no-argument tools)", flush=True)


def _is_arg_name(key) -> bool:
    return isinstance(key, str) and bool(_ARG_NAME.match(key)) and not key.lower().startswith(_NOT_ARGS)


def _alias_form(obj: dict) -> bool:
    """Forms A0's normalize_tool_request already accepts; never reshape them."""
    return ("tool" in obj and not obj.get("tool_name")) or isinstance(obj.get("args"), dict) \
        or "actions" in obj or obj.get("type") == "function"


def _reshape(obj: dict, notes: list, where: str) -> dict | None:
    """Return a reshaped copy of one call object, or None when no rule applies or it must be left alone."""
    name = obj.get("tool_name")
    if not isinstance(name, str) or not name.strip() or _alias_form(obj):
        return None
    loose = {k: v for k, v in obj.items() if k not in FRAME_KEYS and _is_arg_name(k)}
    rest = {k: v for k, v in obj.items() if k in FRAME_KEYS or not _is_arg_name(k)}
    args = obj.get("tool_args")
    if "tool_args" not in obj:
        if loose:
            new = dict(rest)
            new["tool_args"] = dict(loose)
            notes.append("FLAT %s%s: moved %s into tool_args" % (where, name, sorted(loose)))
            return new
        if name in NO_ARG_TOOLS:
            new = dict(obj)
            new["tool_args"] = {}
            notes.append("EMPTY %s%s: inserted empty tool_args (no-argument tool)" % (where, name))
            return new
        notes.append("SKIP %s%s: no tool_args and no arguments, and it is not a no-argument tool" % (where, name))
        return None
    if not isinstance(args, dict):
        notes.append("SKIP %s%s: tool_args is a %s, not an object" % (where, name, type(args).__name__))
        return None
    if not loose:
        return None
    merged = dict(args)
    lost = sorted(k for k in loose if k in args and args[k] != loose[k])
    for k, v in loose.items():
        merged.setdefault(k, v)
    new = dict(rest)
    new["tool_args"] = merged
    notes.append("LEAK %s%s: swept %s into tool_args%s" % (
        where, name, sorted(loose), (" (tool_args kept on conflict: %s)" % lost) if lost else ""))
    return new


def repair_object(obj: dict) -> tuple[dict | None, list]:
    """(repaired object or None, notes). Applies the call rules, then the item rules for parallel."""
    notes: list = []
    out = _reshape(obj, notes, "")
    cur = out if out is not None else obj
    if str(cur.get("tool_name") or "").split(":", 1)[0] == "parallel" and isinstance(cur.get("tool_args"), dict) \
            and isinstance(cur["tool_args"].get("tool_calls"), list):
        items, changed = [], False
        for i, item in enumerate(cur["tool_args"]["tool_calls"]):
            fixed = _reshape(item, notes, "tool_calls[%d] " % i) if isinstance(item, dict) else None
            items.append(fixed if fixed is not None else item)
            changed = changed or fixed is not None
        if changed:
            cur = dict(cur)
            cur["tool_args"] = dict(cur["tool_args"], tool_calls=items)
            out = cur
    return out, notes


def repair_text(text: str, parse_whole, accepts) -> tuple[str | None, list]:
    """(repaired text or None, notes). parse_whole(text) -> dict only when the whole text is one JSON object;
    accepts(text) -> bool is A0's own verdict. Injected so the rules are testable outside the container."""
    if not isinstance(text, str) or not text.strip():
        return None, []
    if accepts(text.strip()):
        return None, []  # A0 already runs this call; an accepted call is never reshaped (replay: 177 would be)
    obj = parse_whole(text.strip())
    if not isinstance(obj, dict):
        return None, []
    fixed, notes = repair_object(obj)
    if fixed is None:
        return None, notes
    out = json.dumps(fixed, ensure_ascii=False, separators=(",", ":"))
    if not accepts(out):
        return None, notes + ["REVERTED: A0 does not accept the reshaped call; reply left unchanged"]
    return out, notes


def _parse_whole(text: str):
    roots = extract_tools.extract_json_root_strings(text)
    if len(roots) != 1 or roots[0] != text:
        return None
    return extract_tools.json_parse_dirty(text)


def _accepts(text: str) -> bool:
    req = extract_tools.extract_tool_request(text)
    if req is None:
        return False
    try:
        extract_tools.normalize_tool_request(req)
    except ValueError:
        return False
    return True


class ShapeRepair(Extension):
    def execute(self, result_data: dict[str, Any] | None = None, **kwargs: Any) -> None:
        if not self.agent or not isinstance(result_data, dict):
            return
        if result_data.get("skip_default_processing"):
            return
        llm_result = result_data.get("llm_result")
        if getattr(llm_result, "function_calls", None) or getattr(llm_result, "builtin_items", None):
            return
        response = getattr(llm_result, "response", None)
        try:
            repaired, notes = repair_text(response, _parse_whole, _accepts)
        except Exception as e:  # never break the loop: the doctor still runs on the original reply
            print("[SHAPE-REPAIR] error (passthrough): %s: %s" % (type(e).__name__, e), flush=True)
            return
        for note in notes:
            print("[SHAPE-REPAIR] %s" % note, flush=True)
        if repaired is None:
            return
        result_data.setdefault("raw_response", response)
        llm_result.response = repaired
        self.agent.context.log.log(type="util", content="Shape repair: " + "; ".join(n for n in notes if not n.startswith("SKIP")))
