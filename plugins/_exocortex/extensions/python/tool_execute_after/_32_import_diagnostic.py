"""
Import diagnostic (tool_execute_after, _32_)
=============================================
On "ModuleNotFoundError: No module named 'X'" from code_execution_tool, append FACTS about where X actually exists to
the tool result the model reads. Never advice to install, never a retry, never a block.

WHY (2026-12-02, Kestrel/studies/2026-12-02-recurring-failures-shape.md)
64 import errors in 25 stored chats. Mostly not missing packages:
  - her terminal activates /opt/venv (Python 3.13, /root/.bashrc:9) and the python runtime runs /opt/venv/bin/ipython;
    litellm, langchain, openai, flask are installed in /opt/venv-a0 (Python 3.12, Agent Zero's) and not in /opt/venv;
  - settings, stack_status, tools are Agent Zero internals; exocortex_memory matches the MCP server exocortex-memory;
  - firecrawl is the only module absent everywhere.
The old advice ("install with /opt/venv-a0/bin/pip, restart") was wrong for all of the first two groups. This file
states where the module is; _20_error_comprehension's import_error text was corrected in the same change.

RULINGS (Opus, 2026-12-02): four fact categories, no install suggestion (an unknown name installed from PyPI is a
dependency-confusion and typosquat risk); the interpreter is /opt/venv's unless the command names an absolute path.

HOW: the tool's arguments come from agent.loop_data.current_tool (set before execute, cleared after after_execution,
/a0/agent.py:1206,1243). Each lookup is `<python> -c importlib.util.find_spec(name)` as an asyncio subprocess with a
timeout, so the event loop never blocks. At most three lookups per failure; failures are rare.

FAILS OPEN: any error leaves the tool result unchanged and prints [IMPORT-DX] error. One log line per diagnosis.
No LLM calls.
"""
import asyncio
import json
import re
from typing import Any

from helpers.extension import Extension
from helpers.tool import Response

TOOL = "code_execution_tool"
A0_VENV = "/opt/venv-a0"
SHELL_VENV = "/opt/venv"
A0_ROOT = "/a0"
SETTINGS_PATH = "/a0/usr/settings.json"
LOOKUP_TIMEOUT_S = 5.0
_ERR = re.compile(r"ModuleNotFoundError: No module named '([^']+)'")
_ABS_PY = re.compile(r"(/[\w./-]*/bin/(?:python[0-9.]*|ipython[0-9.]*))\b")
_PROBE = "import importlib.util,sys; sys.exit(0 if importlib.util.find_spec(sys.argv[1]) else 1)"
_PROBE_A0 = ("import importlib.util,sys; sys.path.insert(0, sys.argv[2]); "
             "sys.exit(0 if importlib.util.find_spec(sys.argv[1]) else 1)")


def missing_module(message: str):
    """The module named in the LAST ModuleNotFoundError of the output (the one that ended the run), or None."""
    found = _ERR.findall(message or "")
    return found[-1] if found else None


def interpreter_for(runtime: str, code: str) -> str:
    """Which Python ran the command. The shell activates /opt/venv (/root/.bashrc:9), so python3 and ipython resolve
    there unless the command names an absolute interpreter path."""
    m = _ABS_PY.search(code or "")
    if m:
        return m.group(1)
    if (runtime or "").strip().lower() == "python":
        return SHELL_VENV + "/bin/ipython (the python runtime runs ipython in the shell, which activates /opt/venv)"
    return SHELL_VENV + "/bin/python3 (the terminal shell activates /opt/venv)"


def mcp_server_names(path: str = SETTINGS_PATH) -> list:
    try:
        with open(path, encoding="utf-8") as fh:
            raw = (json.load(fh) or {}).get("mcp_servers")
        cfg = json.loads(raw) if isinstance(raw, str) else raw
        return list(((cfg or {}).get("mcpServers") or {}).keys())
    except Exception:
        return []


def _norm(name: str) -> str:
    return re.sub(r"[-_.]", "", str(name).lower())


# Fifth fact (Opus, 2026-12-02): a FILE named X.py that exists but is not importable as bare 'X'. Found live:
# settings -> /a0/helpers/settings.py, stack_status -> /a0/usr/plugins/_exocortex/tools/stack_status.py. Bounded
# roots only: the archive under /a0/usr holds unrelated projects with their own settings.py.
SEARCH_ROOTS = ["/a0/helpers", "/a0/tools", "/a0/plugins", "/a0/usr/plugins"]
SEARCH_SKIP = {"node_modules", "__pycache__", "venv", ".venv", "site-packages"}
SEARCH_DEPTH = 5
SEARCH_LIMIT = 3
_DOTTED_PARENTS = {"/a0/helpers": "helpers", "/a0/tools": "tools"}


def find_files(top: str, roots=None, depth: int = SEARCH_DEPTH, limit: int = SEARCH_LIMIT) -> list:
    """Paths of '<top>.py' under the roots, at most `limit`, skipping dot-dirs and SEARCH_SKIP."""
    import os
    hits = []
    for root in (roots if roots is not None else SEARCH_ROOTS):
        root = root.rstrip("/")
        if not os.path.isdir(root):
            continue
        base = root.count(os.sep)
        for d, dirs, files in os.walk(root):
            if d.count(os.sep) - base >= depth:
                dirs[:] = []
            dirs[:] = sorted(x for x in dirs if x not in SEARCH_SKIP and not x.startswith("."))
            if top + ".py" in files:
                hits.append(os.path.join(d, top + ".py"))
                if len(hits) >= limit:
                    return hits
    return hits


def file_fact(top: str, path: str) -> str:
    import os
    d = os.path.dirname(path)
    pkg = _DOTTED_PARENTS.get(d)
    how = (f"it imports as '{pkg}.{top}' with {A0_ROOT} on sys.path" if pkg
           else f"it imports as '{top}' with {d} on sys.path")
    return f"- A file named '{top}.py' exists at {path}: {how}."


def facts(name: str, interp: str, in_a0: bool, in_shell: bool, a0_internal: bool, mcp: str | None,
          files=()) -> str:
    top = name.split(".")[0]
    lines = [f"[DIAGNOSTIC] '{name}' could not be imported by {interp}."]
    if in_a0:
        lines.append(f"- '{top}' is installed in {A0_VENV} (Agent Zero's environment): {A0_VENV}/bin/python3 can "
                     f"import it.")
    if in_shell:
        lines.append(f"- '{top}' is installed in {SHELL_VENV} (the shell's environment).")
    if a0_internal:
        lines.append(f"- '{top}' is an Agent Zero internal module: it imports only with {A0_ROOT} on sys.path.")
    if mcp:
        lines.append(f"- '{top}' matches the MCP server '{mcp}': MCP servers are called as tools, they are not "
                     f"Python modules.")
    for p in files or ():
        lines.append(file_fact(top, p))
    if not (in_a0 or in_shell or a0_internal or mcp or files):
        lines.append(f"- '{top}' was not found in {A0_VENV}, in {SHELL_VENV}, under {A0_ROOT}, or among the MCP "
                     f"servers.")
    return "\n".join(lines)


async def _importable(python: str, name: str, extra: list | None = None) -> bool:
    """`-I` (isolated: no cwd or script dir on sys.path, no PYTHON* variables) from cwd "/". Without it the probe
    inherits A0's cwd, /a0, and reported `tools` as "installed in /opt/venv-a0" because /a0/tools was found through the
    working directory (positive control in the container, 2026-12-02)."""
    try:
        proc = await asyncio.create_subprocess_exec(
            python, "-I", "-c", _PROBE_A0 if extra else _PROBE, name, *(extra or []), cwd="/",
            stdout=asyncio.subprocess.DEVNULL, stderr=asyncio.subprocess.DEVNULL)
        try:
            return await asyncio.wait_for(proc.wait(), LOOKUP_TIMEOUT_S) == 0
        except asyncio.TimeoutError:
            proc.kill()
            return False
    except Exception:
        return False


class ImportDiagnostic(Extension):
    async def execute(self, response: Response | None = None, **kwargs) -> Any:
        if kwargs.get("tool_name") != TOOL or not response or not getattr(response, "message", None):
            return
        try:
            name = missing_module(response.message)
            if not name:
                return
            tool = getattr(getattr(self.agent, "loop_data", None), "current_tool", None)
            args = getattr(tool, "args", None) or {}
            interp = interpreter_for(str(args.get("runtime") or ""), str(args.get("code") or ""))
            top = name.split(".")[0]
            in_a0 = await _importable(A0_VENV + "/bin/python3", top)
            in_shell = await _importable(SHELL_VENV + "/bin/python3", top)
            a0_internal = (not in_a0) and await _importable(A0_VENV + "/bin/python3", top, [A0_ROOT])
            mcp = next((m for m in mcp_server_names() if _norm(m) == _norm(top)), None)
            files = []
            if not (in_a0 or in_shell or a0_internal or mcp):
                files = await asyncio.to_thread(find_files, top)      # filesystem walk off the event loop
            response.message = response.message.rstrip() + "\n\n" + facts(name, interp, in_a0, in_shell,
                                                                           a0_internal, mcp, files)
            print(f"[IMPORT-DX] module={name} a0={in_a0} shell={in_shell} a0_internal={a0_internal} "
                  f"mcp={mcp} files={len(files)} interp={interp.split(' ')[0]}", flush=True)
        except Exception as e:
            print(f"[IMPORT-DX] error ({type(e).__name__}: {e}); tool result unchanged", flush=True)
