"""memory_action.py: one place that says which memory action a tool call is. STAGED 2026-12-15, not deployed.

Spec: Opus, design-notes/2026-12-12-shared-memory-action-helper.md (md5 89412839). Built by Kestrel 2026-12-15.
Lives in /a0/usr/plugins/_exocortex/helpers/. Callers use the house pattern: put _EXOCORTEX_HELPERS on sys.path,
then `import memory_action` INSIDE execute(), so a broken helper costs only the extensions that call it.

Why: A0's 12-01 upgrade unified memory_save / memory_load / memory_delete / memory_forget into one tool, `memory`,
with the action in tool_args["action"]. Each extension that hardcoded a legacy name went dark on its own, silently.
This file holds the normalisation once.

Three corrections to the spec's code, each marked "KESTREL 12-15" below and listed in the README:
  1. The name-drift check (self-test part 3) globbed /a0/prompts/default/agent.system.tool.*.md. That matches 0 files
     on the live container: the memory tool's prompt is /a0/plugins/_memory/prompts/agent.system.tool.memory.md. And
     _tool_names_from_prompt returns a LIST, so `set.add(list)` raised TypeError, which `except: pass` swallowed. The
     check could never run. It now walks the prompt dirs scan_tool_names.py walks (the spec's cited source) and
     iterates the list.
  2. `name_check` records whether part 3 ran and over how many names, so a silent skip is visible.
  3. tool_execute_after gets `response` and `tool_name`, not tool_args (agent.py:1224 and :1505). An after-hook
     reads the args from agent.loop_data.current_tool, which A0 sets before both hooks (:1206 and the process_tools
     path) and clears after. current_tool_args() does that, and returns None unless that tool's name matches.

No LLM calls. Never raises at import: the self-test sets `status` to "OK" or "DRIFT: <reason>".
"""
import glob as _glob
import os as _os

_EXOCORTEX_HELPERS = "/a0/usr/plugins/_exocortex/helpers"

LEGACY_MAP = {
    "memory_save": "save",
    "memory_load": "load",
    "memory_delete": "delete",
    "memory_forget": "forget",
}
UNIFIED_TOOL = "memory"
ACTIONS = ("save", "load", "delete", "forget")

# Set by _self_test at module load. "OK" or "DRIFT: <reason>" (or "SELF_TEST_CRASHED").
# Callers check this before trusting the helper's answer, and apply their own fail mode.
status = "PENDING"
# KESTREL 12-15 (correction 2): what part 3 of the self-test did. "ran: N names from M prompt files", or
# "skipped: <reason>". The spec makes part 3 opportunistic (a failure is not drift); this makes a skip visible.
name_check = "not run"

# KESTREL 12-15 (correction 1): the prompt directories scan_tool_names.py walks (Kestrel/studies/2026-12-11-forget-
# guard/scan_tool_names.py, PROMPT_DIRS), which the spec cites as the working loop. Globs, evaluated at self-test.
PROMPT_DIR_GLOBS = ("/a0/prompts", "/a0/agents/agent0/prompts", "/a0/plugins/*/prompts", "/a0/usr/plugins/*/prompts")


def memory_action(tool_name, tool_args=None):
    """Return the normalised memory action for a tool call, or None if not a memory call.

    Handles both dispatch conventions:
      - Legacy (pre-12-01): tool_name is 'memory_save', 'memory_load', etc.
      - Unified (12-01+):   tool_name is 'memory', action is in tool_args['action'].

    Follows MemoryTool._action() / _normalize_action() (plugins/_memory/tools/memory.py): strip, lower, hyphen to
    underscore. Slightly broader on tool_name (.lower()), which A0 resolves by exact file name; harmless, since
    tool names arrive lowercase.

    Returns one of 'save', 'load', 'delete', 'forget', or None.
    """
    name = str(tool_name or "").strip().lower()

    if name in LEGACY_MAP:                  # legacy: the tool name IS the action (A0's _action fixes it so too)
        return LEGACY_MAP[name]

    if name != UNIFIED_TOOL:
        return None

    action = tool_args.get("action") if isinstance(tool_args, dict) else None
    normalised = str(action or "").strip().lower().replace("-", "_")
    return normalised if normalised in ACTIONS else None


def current_tool_args(agent, tool_name):
    """KESTREL 12-15 (correction 3). The args of the call now executing, for a tool_execute_after hook.

    A0 does not pass tool_args to tool_execute_after. It does set agent.loop_data.current_tool (a Tool, whose .args is
    the dict the tool ran with) before tool_execute_before and clears it after tool_execute_after. Returns that dict
    when the current tool's name equals `tool_name`, else None. Never raises.
    """
    try:
        tool = getattr(getattr(agent, "loop_data", None), "current_tool", None)
        if tool is None or str(getattr(tool, "name", "") or "") != str(tool_name or ""):
            return None
        args = getattr(tool, "args", None)
        return args if isinstance(args, dict) else None
    except Exception:
        return None


def _self_test():
    """Check the helper against A0's actual dispatch. Sets `status` and `name_check`. NEVER raises."""
    global status, name_check
    problems = []

    # Part 1: fixed table (normalisation)
    cases = [
        ("memory_save", None, "save"),
        ("memory_load", None, "load"),
        ("memory_delete", None, "delete"),
        ("memory_forget", None, "forget"),
        ("memory", {"action": "save"}, "save"),
        ("memory", {"action": "load"}, "load"),
        ("memory", {"action": "delete"}, "delete"),
        ("memory", {"action": "forget"}, "forget"),
        ("memory", {"action": "Save"}, "save"),
        ("memory", {"action": "FORGET"}, "forget"),
        ("memory", {"action": ""}, None),
        ("memory", {}, None),
        ("memory", None, None),
        ("code_execution", None, None),
        (None, None, None),
    ]
    for tool_name, tool_args, expected in cases:
        result = memory_action(tool_name, tool_args)
        if result != expected:
            problems.append("fixed table: memory_action(%r, %r) = %r, expected %r"
                            % (tool_name, tool_args, result, expected))

    # Part 2: A0's own normaliser (normalisation drift). _normalize_action is a MODULE-level function.
    try:
        from plugins._memory.tools.memory import _normalize_action
        for action_str in ACTIONS:
            a0_result = _normalize_action(action_str)
            our_result = memory_action(UNIFIED_TOOL, {"action": action_str})
            if a0_result is not None and a0_result != our_result:
                problems.append("normaliser drift: _normalize_action(%r) = %r, we say %r"
                                % (action_str, a0_result, our_result))
    except ImportError:
        pass  # _normalize_action may not exist in all versions; not fatal
    except Exception as e:
        problems.append("normaliser check failed: %s" % e)

    # Part 3: the emittable name set (name drift: the 12-01 break). One prompt's TEXT + fallback name per call,
    # and the function returns a LIST (helpers/responses_tools.py:329). KESTREL 12-15 (correction 1).
    try:
        from helpers.responses_tools import _tool_names_from_prompt, _tool_name_from_prompt_basename
        emittable, files = set(), 0
        for pattern in PROMPT_DIR_GLOBS:
            for d in _glob.glob(pattern):
                for path in _glob.glob(_os.path.join(d, "agent.system.tool.*.md")):
                    fallback = _tool_name_from_prompt_basename(_os.path.basename(path))
                    if not fallback:
                        continue
                    with open(path, encoding="utf-8", errors="replace") as f:
                        text = f.read()
                    emittable.update(_tool_names_from_prompt(text, fallback=fallback))
                    files += 1
        if emittable:
            name_check = "ran: %d names from %d prompt files" % (len(emittable), files)
            if UNIFIED_TOOL not in emittable:
                problems.append("name drift: %r not in emittable set (%d names)" % (UNIFIED_TOOL, len(emittable)))
        else:
            name_check = "skipped: no tool prompts found under %s" % (", ".join(PROMPT_DIR_GLOBS),)
    except Exception as e:
        name_check = "skipped: %s: %s" % (type(e).__name__, str(e)[:80])  # opportunistic; failure is not drift

    status = ("DRIFT: " + "; ".join(problems[:3])) if problems else "OK"


try:
    _self_test()
except Exception:
    status = "SELF_TEST_CRASHED"
