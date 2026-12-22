"""
Lost Call: run a complete tool call that A0's own rescue turned away
====================================================================
Hook: message_loop_result (_06_, after A0's _05_leaked_tool_call, before _10_context_doctor)

The served model sometimes sends a call in its native text form, <tool_call><function=...>, instead of A0's JSON. A0 opens
one only when it is the entire message and perfectly marked up. Anything else is replaced in the agent's history by "{}"
with the note "Your reply did not include a valid tool call": the call does not run, and she can no longer see what it was.
Counted in 467 kept cycles, 2026-12-02 to 2026-12-19: 279 such replies. 105 were one complete call with a sentence in
front. On 2026-12-22 one was a 13,113-character page, reported as written.

RUNS a call only when all of these hold:
- there is exactly one, outside code fences and backticks, and nothing but closing marks follows it;
- its arguments are complete: A0's own strict reader accepts the call, or they are one whole JSON object;
- the tool exists.
Values are never repaired or guessed; only the line break the native form puts on each side of a value is taken off. The call then goes through the normal dispatcher, so every guard still sees it. Her
words before the call are kept as `thoughts`.

Anything else that holds a raw call is left to A0 and described in result_data["_exo_lost_call"], which
_15_lost_call_notice reads after A0 has written its note.

No model call. Any failure leaves the reply exactly as it came. Log line: [LOST-CALL].
Config: config.json "lost_call": {"enabled": true} (default true).
"""

import json
import re

from helpers import extract_tools
from helpers.extension import Extension

LOG_TAG = "[LOST-CALL]"
STATE = "_exo_lost_call"
_CONFIG_PATH = "/a0/usr/plugins/_exocortex/config/config.json"
_MARK = re.compile(r"<tool_call>|<function=")
_FUNCTION = re.compile(r"<function=([A-Za-z0-9_.:-]+)>?")
_CODE = re.compile(r"(?m)^ {0,3}(`{3,}|~{3,})[^\n]*\n.*?(?:^ {0,3}\1[ \t]*(?:\n|$)|\Z)|(`+)[^`\n]*?\2", re.S)
_OPENERS = re.compile(r"</?(?:tool_args|parameter|tool_name)\b[^>{]*>?|<parameter=|[\s\"':=>]")
_CLOSERS = re.compile(r"</(?:tool_args|parameter|tool_name|function|tool_call)>|```|[\s}\]]")


def _start(text):
    """Where the first raw call begins, ignoring anything inside code marks. -1 when there is none."""
    first = _MARK.search(text)
    if first is None:
        return -1
    # Only what comes BEFORE the call can quote it; backticks inside the call's own code must not hide it.
    for m in _CODE.finditer(text):
        if m.start() <= first.start() < m.end():
            first = _MARK.search(text, m.end())
            if first is None:
                return -1
        elif m.start() > first.start():
            break
    return first.start()


def _json_call(call):
    """One call whose arguments are a single whole JSON object inside loose marks, or None."""
    m = _FUNCTION.search(call)
    if m is None or call[:m.start()].replace("<tool_call>", "").strip():
        return None
    name, body = m.group(1), call[m.end():]
    brace = body.find("{")
    if brace < 0:
        return None
    head = _OPENERS.sub("", body[:brace])
    if head not in ("", name):
        return None
    try:
        args, end = json.JSONDecoder(strict=False).raw_decode(body, brace)
    except (ValueError, RecursionError):
        return None
    if _CLOSERS.sub("", body[end:]) or not isinstance(args, dict) or not args:
        return None
    if set(args) == {"tool_name", "tool_args"}:
        if args["tool_name"] != name or not isinstance(args["tool_args"], dict):
            return None
        args = args["tool_args"]
    return {"tool_name": name, "tool_args": args}


def _unpad(args):
    """The native form is <parameter=x>\\nvalue\\n</parameter>: one line break on each side belongs to the marks."""
    out = {}
    for k, v in args.items():
        if isinstance(v, str) and len(v) > 1 and v[0] == "\n" and v[-1] == "\n":
            v = v[1:-1]
        out[k] = v
    return out


def read(text):
    """(request, words_before, None) for a call to run, (None, None, lost) for one that cannot, (None, None, None) for no
    raw call at all. Pure."""
    if not isinstance(text, str) or not text.strip() or extract_tools.extract_tool_request(text.strip()) is not None:
        return None, None, None
    status, _ = extract_tools.extract_leaked_tool_request(text)
    if status == "call":
        return None, None, None                     # A0 runs this one itself
    at = _start(text)
    if at < 0:
        return None, None, None
    call = text[at:].strip()
    status, request = extract_tools.extract_leaked_tool_request(call)
    if request is not None and "<parameter=" in call and isinstance(request.get("tool_args"), dict):
        request["tool_args"] = _unpad(request["tool_args"])
    if request is None:
        request = _json_call(call)
    if request is not None and isinstance(request.get("tool_args"), dict) and request["tool_args"]:
        return {"tool_name": request["tool_name"], "tool_args": request["tool_args"]}, text[:at].strip(), None
    names = _FUNCTION.findall(call)
    path = re.search(r"<parameter=path>\s*([^\s<]+)|\"path\"\s*:\s*\"([^\"]+)\"", call)
    action = re.search(r"<parameter=action>\s*(\w+)|\"action\"\s*:\s*\"(\w+)\"", call)
    if len(names) > 1:
        why = f"it held {len(names)} calls, and one message can run only one"
    elif status == "truncated" or not re.search(r"</function>|</tool_call>", call):
        why = "it was cut off before its end"
    else:
        why = "its marks could not be read as one complete call"
    return None, None, {"tool": names[0] if names else "a tool", "action": next((g for g in (action.groups() if action else ()) if g), ""),
                        "path": next((g for g in (path.groups() if path else ()) if g), ""), "chars": len(text), "why": why, "text": text}


def _enabled():
    try:
        with open(_CONFIG_PATH, encoding="utf-8-sig") as fh:
            return bool((json.load(fh).get("lost_call") or {}).get("enabled", True))
    except Exception:
        return True


def _known_name(agent, llm_result, name):
    """A0's own name for the tool, or None when no such tool exists. The same lookup as _05_leaked_tool_call."""
    from helpers.responses_tools import build_responses_function_tools, original_tool_name

    if getattr(llm_result, "mode", None) == "chat_completions":
        _, names = build_responses_function_tools(agent)
    else:
        names = agent.get_data("responses_tool_name_map")
    if not isinstance(names, dict):
        return None
    name = original_tool_name(name, names)
    return name if name in names.values() else None


class LostCall(Extension):
    def execute(self, result_data=None, **kwargs):
        try:
            if not self.agent or not isinstance(result_data, dict) or result_data.get("skip_default_processing"):
                return
            llm_result = result_data.get("llm_result")
            if getattr(llm_result, "function_calls", None) or getattr(llm_result, "builtin_items", None):
                return
            response = getattr(llm_result, "response", None)
            request, before, lost = read(response)
            if (request is None and lost is None) or not _enabled():
                return
            if request is not None:
                name = _known_name(self.agent, llm_result, request["tool_name"])
                if name is None:
                    lost = {"tool": request["tool_name"], "action": "", "path": "", "chars": len(response),
                            "why": "no tool has that name", "text": response}
                else:
                    out = {"thoughts": [before]} if before else {}
                    out.update(tool_name=name, tool_args=request["tool_args"])
                    result_data.setdefault("raw_response", response)
                    llm_result.response = json.dumps(out, ensure_ascii=False, separators=(",", ":"))
                    self._log("util", f"{LOG_TAG} ran a complete {name} call that would have been dropped ({len(response)} characters)")
                    return
            result_data[STATE] = lost
        except Exception as e:
            print(f"{LOG_TAG} error (passthrough): {type(e).__name__}: {e}", flush=True)

    def _log(self, kind, msg):
        print(msg, flush=True)
        try:
            self.agent.context.log.log(type=kind, content=msg)
        except Exception:
            pass
