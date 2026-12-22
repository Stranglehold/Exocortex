"""
Unwrap Args: open a tool call whose arguments arrived one layer too deep
========================================================================
Hook: tool_execute_before (_01_, before every guard)

THE DEFECT THIS CLOSES
The served model sometimes sends the whole argument object as ONE string argument:

    {"tool_name": "code_execution_tool", "tool_args": {"tool_args": "\\n{\\"runtime\\": \\"terminal\\", \\"code\\": \\"...\\"}\\n"}}

The call is complete, but nothing downstream reads it. _20_meta_reasoning_gate removed the unknown key with the code
inside it, then told her code_execution_tool "has no 'code'"; text_editor and memory answered "unknown action ''".
Counted over 467 kept cycles, 2026-12-02 to 2026-12-19: 232 rejected code calls, the code present in 218 of them, and
about 100 text_editor calls. It began when the served model changed on 2026-12-06.

WHY _01
The guards at this hook (_02 loop check, _15 action boundary, _16 write guards, _20 gate) judge tool_args["code"] and
tool_args["content"]. Unwrapped later, a call would run without them having seen it. Here they see the real call.

WHAT IT WILL NOT DO
- Guess. The inner text must parse as JSON. Raw newlines inside strings and surplus closing brackets after a complete
  object are accepted; truncated or malformed text is left alone.
- Drop work. A list is opened only when it holds exactly one call.
- Change tools. An inner call that names a different tool is left alone.
- Override a real call. If the outer arguments hold anything the inner ones do not explain, nothing is touched.
- Call a model, or raise. Any failure leaves the call exactly as it came.

Reader of its log line: `[UNWRAP]` in docker logs and in the chat log.
Config: config.json "unwrap_args": {"enabled": true} (default true).
"""

import json
import re

from helpers.extension import Extension

LOG_TAG = "[UNWRAP]"
_CONFIG_PATH = "/a0/usr/plugins/_exocortex/config/config.json"

# `tool_args` is A0's own envelope name, never a tool's parameter, so it is opened for every tool. The other names could
# be a real parameter somewhere, so they are opened only for a tool whose full argument list is known.
_ANY_TOOL = ("tool_args",)
_KNOWN_ONLY = ("args", "arguments", "parameters", "json", "json_args", "json_args_raw", "requests")
_KNOWN = {"code_execution_tool": frozenset({"runtime", "code", "session", "reset", "allow_running"})}
_NO_CODE_RUNTIMES = ("output", "reset")
_MAX_DEPTH = 5
_CLOSERS = re.compile(r"[\s}\]]*\Z")


def _parse(text):
    """The JSON value `text` holds, or None. Only surplus closing brackets may follow it."""
    text = text.strip()
    if not text or text[0] not in "{[":
        return None
    try:
        value, end = json.JSONDecoder(strict=False).raw_decode(text)
    except ValueError:
        return None
    return value if _CLOSERS.match(text, end) else None


def _open(value, tool_name):
    """Follow envelopes down to the argument dict, or None when the way down is not certain."""
    for _ in range(_MAX_DEPTH):
        if isinstance(value, str):
            value = _parse(value)
        if isinstance(value, list):
            value = value[0] if len(value) == 1 else None
        if isinstance(value, str):
            continue
        if not isinstance(value, dict) or not value:
            return None
        named = value.get("tool_name")
        if named is not None and "tool_args" in value and str(named).strip() != tool_name:
            return None
        rest = [k for k in value if k != "tool_name"]
        if len(rest) == 1 and rest[0] in ("tool_args", "requests", "request"):
            value = value[rest[0]]
            continue
        if "tool_args" in value:
            return None                             # an envelope with something else in it: not certain
        return {k: v for k, v in value.items() if k != "tool_name"} if named is not None else value
    return None


def unwrap(tool_name, tool_args):
    """(new_args, wrapper_key) when tool_args is an envelope around a complete call, else (None, None). Pure."""
    if not tool_name or not isinstance(tool_args, dict):
        return None, None
    known = _KNOWN.get(tool_name)
    names = _ANY_TOOL + ((_KNOWN_ONLY + (tool_name,)) if known else ())
    keys = [k for k in tool_args if k in names]
    if len(keys) != 1:
        return None, None
    key = keys[0]
    named = tool_args.get("tool_name")
    if named is not None and str(named).strip() != tool_name:
        return None, None
    inner = _open(tool_args[key], tool_name)
    if inner is None or not all(isinstance(k, str) for k in inner):
        return None, None
    outer = {k: v for k, v in tool_args.items() if k not in (key, "tool_name")}
    if known:
        code = inner.get("code")
        runtime = str(inner.get("runtime", outer.get("runtime", ""))).strip().lower()
        if not (isinstance(code, str) and code.strip()) and runtime not in _NO_CODE_RUNTIMES:
            return None, None
        if str(outer.get("code") or "").strip():
            return None, None                       # there is a real call outside already
        outer = {k: v for k, v in outer.items() if k in known}
    elif any(k not in inner for k in outer):
        return None, None
    return {**outer, **inner}, key


def _enabled():
    try:
        with open(_CONFIG_PATH, encoding="utf-8-sig") as fh:
            return bool((json.load(fh).get("unwrap_args") or {}).get("enabled", True))
    except Exception:
        return True


class UnwrapArgs(Extension):
    async def execute(self, tool_name: str = "", tool_args=None, **kwargs) -> None:
        try:
            new, key = unwrap(tool_name, tool_args)
            if new is None or not _enabled():
                return
            tool_args.clear()                       # in place: this is the dict A0 executes
            tool_args.update(new)
            msg = f"{LOG_TAG} {tool_name}: opened arguments wrapped in '{key}' ({', '.join(sorted(new))[:120]})"
            print(msg, flush=True)
            try:
                self.agent.context.log.log(type="info", content=msg)
            except Exception:
                pass
        except Exception as e:
            print(f"{LOG_TAG} error (passthrough): {type(e).__name__}: {e}", flush=True)
