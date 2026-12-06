import re
from helpers.extension import Extension
from helpers.tool import Response

FAILURES_KEY = "_tool_failures"
FORMAT_TRACKER_KEY = "_failure_tracker"  # Owned by error_format/_30_failure_tracker.py
OUTPUT_TRACKER_KEY = "_tool_output_tracker"  # Successful output hashes for stagnation detection
MAX_HISTORY = 20
MAX_OUTPUT_HISTORY = 8  # Rolling window for stagnation detection

SUCCESS_INDICATORS = [
    r"(?i)successfully installed",
    r"(?i)successfully built",
    r"(?i)requirement already satisfied",
    r"(?i)already installed",
    r"(?i)is up to date",
    r"(?i)install complete",
    r"(?i)done\.\s*$",
    r"(?i)^ok\b",
    r"(?i)setting up \S+",
    r"(?i)unpacking \S+",
    r"(?i)processing triggers",
    r"(?i)created wheel for",
    r"(?i)stored in directory:",
]

# ── What counts as a FAILED tool call (rewritten 2026-12-06, Kestrel; Fable's review 8de43ddf) ─────────────────
# The old rule scanned EVERY tool's result text for bare words and numbers (timeout, critical, fatal, DNS, forbidden,
# unauthorized, not found, 401, 403, 404). A search hit on "Critical Infrastructure", an arXiv id 1401.x or a statute
# section 403 was recorded as a failure, and five of those gave her "Multiple consecutive failures without success"
# with nothing failing (#991: 14 of 23 results recorded, 7 warnings; all stored chats: 72 of 197, 37%). STRESS_TEST_001
# measured ~80% false positives in February and named the cause, "no exit-code awareness"; the scan itself was never
# fixed. Now:
#   1. ANY tool fails when the tool says so in its own first words, anchored at the start of the reply. Every shape
#      below was read off stored results (studies/2026-12-06-fallback-classifier, mcp_shapes.py): A0's MCP wrapper
#      "ERROR: <exception>", FastMCP "Error executing tool ...", text_editor "error patching/reading <path>" and
#      "unknown method '...'", document_query and parallel "Error: ...", deep_wiki "Error processing/fetching ...",
#      pydantic "N validation error(s) for call[...]", jsonschema "Input validation error: ...", A0's
#      'Tool "x" does not exist' / "Tool x not found.", and parallel's own {"status":"error"} (every job failed).
#   2. Only TERMINAL output is read for evidence inside the text (code_execution_tool, input), and only by
#      line-anchored forms that a real failure prints; no bare words, no bare numbers anywhere.
#   3. Nothing else is classified by content: a search hit, a file read or a memory is data, whatever words it holds.
#      parallel's children run in their own contexts (helpers/parallel_tools.py); scanning their combined text here
#      charged one child's "critical" to the parent (#991, the warning at log entry 25).
#   4. `response` is the agent's own speech and is never a failed tool call.
TERMINAL_TOOLS = {"code_execution_tool", "input"}
TOOL_LAYER_ERRORS = [
    (re.compile(r"\A(?:ERROR|Error|error)(?::| (?:executing|patching|reading|writing|processing|fetching|loading"
                r"|saving|deleting|running|calling|parsing)\b)"), "tool_error"),
    (re.compile(r"\A\d+ validation errors? for call\["), "tool_error"),
    (re.compile(r"\AInput validation error: "), "tool_error"),
    (re.compile(r"\ATool \"[^\"\n]*\" does not exist\b"), "tool_error"),
    (re.compile(r"\ATool \S+ not found\."), "tool_error"),
    (re.compile(r"\Aunknown method '"), "tool_error"),
    (re.compile(r"\A\{\"status\":\"error\""), "tool_error"),
    (re.compile(r"\A[A-Z][A-Z0-9_]+ [a-z_]+ error: "), "tool_error"),  # e.g. "SWARMFISH predict error: ..."
]
# A terminal line may carry the shell prompt before the error: "(venv) root@host:/a0# bash: syntax error ...".
_LINE = r"(?m)(?:^|[#$] )"
TERMINAL_ERRORS = [
    (re.compile(_LINE + r"Traceback \(most recent call last\):"), "execution"),
    (re.compile(r"(?m)^[A-Z]\w*(?:Error|Exception)[ \t]+Traceback \(most recent call last\)"), "execution"),  # IPython
    (re.compile(_LINE + r"(?:ModuleNotFoundError|ImportError): "), "dependency"),
    (re.compile(r"(?m)^[^\n]*python[\d.]*: No module named "), "dependency"),
    (re.compile(_LINE + r"[\w./-]*sh: (?:line \d+: )?syntax error"), "syntax"),
    (re.compile(r"(?m)^[^\n]*: command not found[ \t]*$"), "not_found"),
    (re.compile(r"(?m)^[^\n]*: (?:\[Errno 2\] )?No such file or directory[ \t]*$"), "not_found"),
    (re.compile(r"(?m)^[^\n]*: Permission denied[ \t]*$"), "permission"),
    (re.compile(_LINE + r"\[Errno \d+\] "), "execution"),  # a bare OSError string at line start
    (re.compile(_LINE + r"curl: \(\d+\) "), "network"),
    (re.compile(_LINE + r"(?:[A-Z]\w*Error|[A-Z]\w*Exception): "), "execution"),
    (re.compile(_LINE + r"(?:fatal|error): "), "execution"),
    (re.compile(_LINE + r"E: "), "execution"),
    (re.compile(_LINE + r"npm ERR! "), "execution"),
]
_SUCCESS_RX = [re.compile(p) for p in SUCCESS_INDICATORS]


def is_terminal(tool_name: str) -> bool:
    """A0 passes the raw name, which can carry a method ("text_editor:read"); the tool is the part before ':'."""
    return str(tool_name or "").split(":", 1)[0] in TERMINAL_TOOLS


def classify(message: str, tool_name: str = "") -> str | None:
    """The failure class of one tool result, or None. Pure: the replay instrument calls exactly this."""
    if not message or tool_name == "response":
        return None
    for rx, kind in TOOL_LAYER_ERRORS:
        if rx.search(message):
            return kind
    if not is_terminal(tool_name):
        return None
    for rx in _SUCCESS_RX:
        if rx.search(message):
            return None
    for rx, kind in TERMINAL_ERRORS:
        if rx.search(message):
            return kind
    return None


class ToolFallbackLogger(Extension):
    """Classifies tool execution results and logs failures for the fallback advisor.

    Key change from original: history is cleared on success, providing
    natural decay so the fallback advisor doesn't fire indefinitely
    after a sequence of resolved errors.
    """

    async def execute(self, response: Response | None = None, **kwargs):
        try:
            if not response:
                return

            tool_name = kwargs.get("tool_name", "")
            if not tool_name:
                return

            # Check if error comprehension already diagnosed this
            # Error comprehension's diagnosis is terminal-output reasoning; it is trusted for terminal tools only.
            diagnosis = self.agent.get_data("_error_diagnosis")
            if diagnosis and diagnosis.get("error_class") and is_terminal(tool_name):
                error_type = diagnosis["error_class"]
            else:
                error_type = classify(response.message, tool_name)

            failures = self.agent.get_data(FAILURES_KEY) or {}
            if "history" not in failures:
                failures["history"] = []
            if "consecutive" not in failures:
                failures["consecutive"] = {}

            if not error_type:
                # Phase 3: read prev failures before resetting — for success profile buffering.
                # Capture the count that just resolved so the supervisor can record
                # (tool_name, domain, failures_before_success) as a learning datapoint.
                prev_failures = failures["consecutive"].get(tool_name, 0)
                failures["consecutive"][tool_name] = 0
                # Don't clear history on response tool — it's a terminal action,
                # not a task success. History should only clear when actual work succeeds.
                if tool_name != "response":
                    failures["history"] = []
                    # Clear supervisor warning flag — failure cycle is over.
                    try:
                        self.agent.set_data("_supervisor_warned", False)
                    except Exception:
                        pass
                self.agent.set_data(FAILURES_KEY, failures)
                # Reset format failure counter — reflection prompts shouldn't persist after recovery
                tracker = self.agent.get_data(FORMAT_TRACKER_KEY) or {}
                if tracker.get(tool_name, 0) > 0:
                    tracker[tool_name] = 0
                    self.agent.set_data(FORMAT_TRACKER_KEY, tracker)
                # Track successful output hash for stagnation detection.
                # Only track actual work tools — response is a terminal action, not progress.
                if tool_name != "response" and response.message:
                    try:
                        output_tracker = self.agent.get_data(OUTPUT_TRACKER_KEY) or []
                        output_tracker.append({
                            "tool": tool_name,
                            "output_hash": hash(response.message[:500]),
                            "status": "success",
                        })
                        if len(output_tracker) > MAX_OUTPUT_HISTORY:
                            output_tracker = output_tracker[-MAX_OUTPUT_HISTORY:]
                        self.agent.set_data(OUTPUT_TRACKER_KEY, output_tracker)
                    except Exception:
                        pass
                # Phase 3: buffer success episode for profile store.
                # Only when there were actual failures to learn from (prev_failures >= 1).
                # The supervisor processes this buffer every 3 turns and records the
                # (tool_name, primary_domain, failures_before_success) observation.
                if prev_failures >= 1 and tool_name != "response":
                    try:
                        buffer = self.agent.get_data("_success_episode_buffer") or []
                        bst_store = getattr(self.agent, "_bst_store", {}) or {}
                        compound_sig = bst_store.get("_compound_sig", "")
                        buffer.append({
                            "tool_name": tool_name,
                            "failure_count": prev_failures,
                            "compound_domain": compound_sig,
                        })
                        self.agent.set_data("_success_episode_buffer", buffer)
                    except Exception:
                        pass
                return

            failures["history"].append({
                "tool": tool_name,
                "error_type": error_type,
                "message_preview": response.message[:150],
            })

            if len(failures["history"]) > MAX_HISTORY:
                failures["history"] = failures["history"][-MAX_HISTORY:]

            prev = failures["consecutive"].get(tool_name, 0)
            failures["consecutive"][tool_name] = prev + 1

            self.agent.set_data(FAILURES_KEY, failures)

        except Exception:
            pass

    def _classify_response(self, message: str, tool_name: str = "") -> str | None:
        return classify(message, tool_name)
