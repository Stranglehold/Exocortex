"""
Long Output View: shorten what the agent sees, never what is kept
=================================================================
Hook: hist_add_tool_result (_95_, after A0's own _90_save_tool_call_file)

A0 saves every tool result of 500+ characters to usr/chats/<ctx>/messages/<n>.txt and gives the agent the path. The old
compressor (tool_execute_after/_28) ran BEFORE that save, so the saved file was the shortened text too, and what it cut was
gone. The agent reported its cuts as her own choice of method: "the cut becomes my own stated reasoning and nobody
downstream can tell the difference" (Aporia, 2026-12-22). She asked for a way to get an omitted range back.

Here the full text is already on disk, so:
- an output up to token_limit is left exactly as it is;
- above it, she sees the start, the end and the error lines from between, and a notice that says which lines are hidden,
  where the full text is, and the command that reads any part of it.

No model call. Any failure leaves the result as it came.
Reader of its log line: `[LONG-OUTPUT]` in docker logs and in the chat log.

Config (config.json "long_output_view"):
  enabled      bool, default true
  token_limit  int,  default 20000   (characters / 4; about a tenth of a 192k context)
  head_tokens  int,  default 8000
  tail_tokens  int,  default 4000
"""

import json
import os
import re
import time

from helpers.extension import Extension

LOG_TAG = "[LONG-OUTPUT]"
_CONFIG_PATH = "/a0/usr/plugins/_exocortex/config/config.json"
_OWN_COPIES = "/tmp/exo_long_outputs"               # only when A0 saved no file (background contexts)
_NEVER = frozenset({"response", "memory", "memory_load", "memory_save", "stack_status"})
_ERROR = re.compile(r"(?i:\b(?:errors?|exceptions?|traceback|critical|fatal|failed|failures?|abort(?:ed)?|panic)\b)"
                    r"|[a-z_](?:Error|Exception)\b|(?i:_error\b)|File \".*\", line \d+")      # ValueError yes, terror no
_MAX_ERROR_LINES, _MAX_LINE = 60, 300
_LONG_LINE = 4000                                   # above this, line numbers are a poor way to ask for a part


def shorten(text, path, limit=20000, head=8000, tail=4000):
    """The view of `text`, or None when it is short enough to show whole. Pure."""
    if len(text) // 4 <= limit:
        return None
    h, t = head * 4, len(text) - tail * 4
    if h >= t:
        return None
    cut = text.rfind("\n", h - 2000, h)             # end the start, and begin the end, on whole lines when one is near
    h = cut + 1 if cut >= 0 else h
    cut = text.find("\n", t, t + 2000)
    t = cut + 1 if cut >= 0 else t
    hidden = text[h:t]
    first = text.count("\n", 0, h) + 1
    lines = hidden.split("\n")
    if hidden.endswith("\n"):
        lines.pop()
    last, total = first + len(lines) - 1, text.count("\n") + 1
    errors = [(first + i, l) for i, l in enumerate(lines) if _ERROR.search(l)]
    if max(map(len, lines)) > _LONG_LINE:
        how = f"python3 -c \"print(open('{path}').read()[{h}:{h + 40000}])\"   (characters {h} to {t} are hidden)"
    else:
        how = f"sed -n '{first},{min(last, first + 400)}p' {path}"
    note = [f"[... lines {first} to {last} of {total} are not shown here, about {len(hidden) // 4} tokens. They did not reach you.",
            f"The full output is saved in {path}. To read a part of it: {how} ...]"]
    if errors:
        note.append(f"[Lines from the hidden part that mention an error ({min(len(errors), _MAX_ERROR_LINES)} of {len(errors)}), with their line numbers:]")
        note += [f"{n}: {l[:_MAX_LINE]}" for n, l in errors[:_MAX_ERROR_LINES]]
        note.append("[... end of those lines ...]")
    start = text[:h]
    return start + ("" if start.endswith("\n") else "\n") + "\n".join(note) + "\n" + text[t:]


def _config():
    try:
        with open(_CONFIG_PATH, encoding="utf-8-sig") as fh:
            c = json.load(fh).get("long_output_view")
        return c if isinstance(c, dict) else {}
    except Exception:
        return {}


class LongOutputView(Extension):
    def execute(self, data=None, **kwargs):         # A0 calls this hook synchronously
        try:
            if not isinstance(data, dict) or not isinstance(data.get("tool_result"), str):
                return
            name, text = str(data.get("tool_name") or ""), data["tool_result"]
            if name in _NEVER:
                return
            c = _config()
            if not c.get("enabled", True):
                return
            limit = int(c.get("token_limit", 20000))
            if len(text) // 4 <= limit:
                return
            path = data.get("file")
            if not path or not os.path.exists(path):
                os.makedirs(_OWN_COPIES, exist_ok=True)
                path = f"{_OWN_COPIES}/{time.time_ns()}.txt"
                with open(path, "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(text)
                data["file"] = path
            view = shorten(text, path, limit, int(c.get("head_tokens", 8000)), int(c.get("tail_tokens", 4000)))
            if view is None or len(view) >= len(text):
                return
            data["tool_result"] = view
            msg = f"{LOG_TAG} {name}: showing {len(view) // 4} of {len(text) // 4} est. tokens; full text in {path}"
            print(msg, flush=True)
            try:
                self.agent.context.log.log(type="info", content=msg)
            except Exception:
                pass
        except Exception as e:
            print(f"{LOG_TAG} error (passthrough): {type(e).__name__}: {e}", flush=True)
