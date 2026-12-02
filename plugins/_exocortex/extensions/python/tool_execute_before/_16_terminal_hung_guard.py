"""
Terminal-hung guard (tool_execute_before, _16_)
================================================
Refuses a terminal command that would leave its shell busy, BEFORE it runs.

WHY (2026-12-02, Kestrel/studies/2026-12-02-recurring-failures-shape.md)
"Terminal session N might be still running" is not a hang. A0's code_execution_tool refuses a NEW command sent to a
shell whose PREVIOUS command is still running, and the new command never executes (handle_running_session,
/a0/plugins/_code_execution/tools/code_execution_tool.py:220). Across 1,700 stored chats it happened 26 times in 20
chats. What left the shell busy:
  - a heredoc with no closing line (`cat > f << 'EOF'` and no `EOF` line): the shell waits for it forever;
  - a server run in the foreground (`python -m http.server 8080`, a dashboard module), or backgrounded with a plain `&`
    while still writing to the terminal (observed: `... http.server 8080 &` kept session 1 busy; the next command was
    refused).
This guard stops those two commands at the moment they are sent, where the failure arrives (DEC-046), with the exact
fix in the refusal. It does not kill, reset or rewrite anything.

RULINGS (Opus, 2026-12-02, design note 2026-12-02-terminal-hung-import-error-gates.md)
  - refusal by RepairableException, as _18 and _19 do: A0 returns it as the tool's error response
  - _16: after _16_py_write_guard, before _20_meta_reasoning_gate, so a refused command is not a failure strike
  - terminal runtime only (in the python runtime `x << 2` is a bit shift); `<<<` here-strings excluded; `<<-`
    (tab-stripped terminator) handled; several heredocs in one command handled
  - server patterns come from config with defaults in code (plugin config section `terminal_hung_guard`)

FAILS OPEN. Any error inside the guard lets the command through and prints [TERM-GUARD] error: a guard bug must never
block every terminal command. Logs one line per refusal: [TERM-GUARD] refused ...

KNOWN LIMITS. A heredoc opener written inside a quoted string (echo "<<EOF") or shell arithmetic with a variable
($(( x<<y ))) reads as a heredoc; both are rare in her record. No LLM calls.
"""
import json
import os
import re

from helpers.extension import Extension
from helpers.errors import RepairableException

TOOL = "code_execution_tool"
CONFIG_PATH = "/a0/usr/plugins/_exocortex/config/config.json"
DEFAULT_SERVER_PATTERNS = [
    r"\bpython[0-9.]*\s+-m\s+http\.server\b",
    r"\bpython[0-9.]*\s+-m\s+[\w.]*dashboard\b",
    r"\bflask\s+run\b",
    r"\buvicorn\b",
    r"\bgunicorn\b",
    r"\bmanage\.py\s+runserver\b",
    r"\bnpm\s+(run\s+)?start\b",
    r"\bnode\s+\S*server\.js\b",
]
# `<<` not preceded by `<` (that would be part of `<<<`), optional `-`, optional backslash or quote, then the word.
_OPENER = re.compile(r"(?<!<)<<(-?)[ \t]*\\?(['\"]?)([A-Za-z_][A-Za-z0-9_]*)\2(?!<)")


def load_config(path: str = CONFIG_PATH) -> dict:
    cfg = {"enabled": True, "server_patterns": list(DEFAULT_SERVER_PATTERNS)}
    try:
        with open(path, encoding="utf-8-sig") as fh:
            sec = (json.load(fh) or {}).get("terminal_hung_guard") or {}
        if isinstance(sec.get("enabled"), bool):
            cfg["enabled"] = sec["enabled"]
        if isinstance(sec.get("server_patterns"), list) and sec["server_patterns"]:
            cfg["server_patterns"] = [str(p) for p in sec["server_patterns"]]
    except Exception:
        pass
    return cfg


def heredoc_issues(code: str) -> list:
    """Heredocs whose body is never closed. Returns [{token, opener_line, kind, near_line, near_text}], 1-based lines.
    kind "missing": no closing line at all. kind "near_miss": a line that is the token plus whitespace or a carriage
    return, which bash does not accept as the terminator."""
    # Split on \n only. A trailing \r stays on the line: bash does not accept "EOF\r" as the terminator either.
    lines = code.split("\n")
    issues, i = [], 0
    while i < len(lines):
        openers = [(m.group(1) == "-", m.group(3)) for m in _OPENER.finditer(lines[i])]
        j = i + 1
        for dash, token in openers:
            end = None
            for k in range(j, len(lines)):
                body = lines[k].lstrip("\t") if dash else lines[k]
                if body == token:
                    end = k
                    break
            if end is None:
                near = next((k for k in range(j, len(lines)) if lines[k].strip() == token), None)
                issues.append({"token": token, "opener_line": i + 1, "kind": "near_miss" if near is not None
                               else "missing", "near_line": None if near is None else near + 1,
                               "near_text": None if near is None else lines[near]})
                return issues                      # everything after an unclosed heredoc is its body
            j = end + 1
        i = j if openers else i + 1
    return issues


def _backgrounded_safely(line: str) -> bool:
    """nohup / setsid detach the output; an explicit redirect with a trailing & also does. A plain `&` does not:
    the server keeps writing to the terminal and A0 never sees the prompt return."""
    s = line.strip()
    if re.search(r"\b(nohup|setsid)\b", s):
        return True
    trailing_bg = re.search(r"(?<!&)&\s*(disown)?\s*(#.*)?$", s) is not None
    return trailing_bg and re.search(r"(?<![<0-9&])>\s*\S", s) is not None


def server_issues(code: str, patterns: list) -> list:
    """Lines that start a server in a way that keeps the terminal busy. [{line, text, pattern}]."""
    out, rx = [], []
    for p in patterns:
        try:
            rx.append(re.compile(p))
        except re.error:
            continue
    for n, line in enumerate(code.split("\n"), 1):
        if line.lstrip().startswith("#"):
            continue
        hit = next((r.pattern for r in rx if r.search(line)), None)
        if hit and not _backgrounded_safely(line):
            out.append({"line": n, "text": line.strip(), "pattern": hit})
    return out


def refusal_message(hd: list, srv: list) -> str:
    if hd:
        h = hd[0]
        if h["kind"] == "near_miss":
            return (f"Refused before running: the heredoc '<<{h['token']}' (line {h['opener_line']}) is never closed. "
                    f"Line {h['near_line']} reads {h['near_text']!r}, but the closing line must be exactly "
                    f"'{h['token']}' with no spaces, tabs or carriage return. Otherwise the shell keeps waiting, this "
                    f"terminal session stays busy, and every later command in it is refused. Fix that line and "
                    f"send the command again.")
        return (f"Refused before running: the heredoc '<<{h['token']}' (line {h['opener_line']}) has no closing line. "
                f"The shell would wait for '{h['token']}' forever, this terminal session would stay busy, and every "
                f"later command in it would be refused. Add a line containing exactly {h['token']} after the "
                f"content and send the command again.")
    s = srv[0]
    return (f"Refused before running: line {s['line']} starts a server in the foreground ({s['text'][:120]!r}). It "
            f"would keep this terminal session busy, and every later command in it would be refused. Start it "
            f"detached with its output redirected, for example: nohup {s['text'].rstrip('&').strip()} > "
            f"/tmp/server.log 2>&1 &  (a plain '&' is not enough: the server keeps writing to the terminal).")


class TerminalHungGuard(Extension):
    async def execute(self, tool_name: str = "", tool_args: dict | None = None, **kwargs) -> None:
        if tool_name != TOOL:
            return
        try:
            args = tool_args or {}
            if str(args.get("runtime") or "").strip().lower() != "terminal":
                return
            code = str(args.get("code") or "")
            if not code.strip():
                return
            cfg = load_config()
            if not cfg["enabled"]:
                return
            hd = heredoc_issues(code)
            srv = [] if hd else server_issues(code, cfg["server_patterns"])
            if not hd and not srv:
                return
            msg = refusal_message(hd, srv)
            what = ("heredoc <<%s %s" % (hd[0]["token"], hd[0]["kind"])) if hd else ("server line %d" % srv[0]["line"])
        except Exception as e:
            print(f"[TERM-GUARD] error ({type(e).__name__}: {e}); command allowed", flush=True)
            return
        print(f"[TERM-GUARD] refused {what}", flush=True)
        raise RepairableException(msg)
