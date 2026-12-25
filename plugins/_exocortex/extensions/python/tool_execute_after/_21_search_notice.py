"""
Search Notice: a blank web search says why it is blank
======================================================
Hook: tool_execute_after (_21_)

Agent-Zero's search_engine tool returns "" when SearXNG sends no results, and drops the list of
engines that refused. The agent then reads "(completed without textual output)" and cannot tell
"nothing exists" from "nobody answered". On 2026-12-22, 57 of 61 searches came back blank, with
google, brave, duckduckgo and startpage all refusing; one cycle asked 43 times.

When a search comes back blank, this asks SearXNG the same question once more:
  results now      -> hands them over, in the tool's own format
  engines refused  -> names them with SearXNG's own reason, and says it is no evidence of absence
  all answered     -> says the engines answered and found nothing
  cannot ask       -> says the reason is unknown
A search with any text in it is left alone. No LLM calls. Config: "search_notice": {"enabled": true}
"""

import asyncio
import json

from helpers.extension import Extension

LOG_TAG = "[SEARCH-NOTICE]"
CONFIG = "/a0/usr/plugins/_exocortex/config/config.json"
TIMEOUT_S = 15
MAX_RESULTS = 10


def enabled(path=CONFIG):
    try:
        with open(path, encoding="utf-8") as f:
            return bool((json.load(f).get("search_notice") or {}).get("enabled", True))
    except Exception:
        return True


def notice(data):
    """The text for one second answer from SearXNG (a dict), or for no answer (None)."""
    if not isinstance(data, dict):
        return ("[SEARCH] No results, and the search service did not say why. "
                "This is not evidence that nothing exists.")
    rows = [r for r in (data.get("results") or []) if isinstance(r, dict)]
    if rows:
        return "\n\n".join(f"{r.get('title', '')}\n{r.get('url', '')}\n{r.get('content', '')}" for r in rows[:MAX_RESULTS]).strip()
    refused = [f"{e[0]} ({e[1]})" for e in (data.get("unresponsive_engines") or []) if isinstance(e, (list, tuple)) and len(e) >= 2]
    if refused:
        return (f"[SEARCH] No results, because these search engines did not answer: {', '.join(refused)}. "
                "This is not evidence that nothing exists. The same engines get every search, so other "
                "wording will probably come back blank too until they answer again.")
    return "[SEARCH] No results. The search engines answered and found nothing for this wording."


async def ask_again(query):
    from helpers.searxng import search
    return await asyncio.wait_for(search(query), TIMEOUT_S)


class SearchNotice(Extension):
    async def execute(self, response=None, tool_name="", **kwargs):
        if tool_name != "search_engine" or response is None or not enabled():
            return
        if str(getattr(response, "message", "") or "").strip():
            return
        tool = getattr(getattr(self.agent, "loop_data", None), "current_tool", None)
        query = str((getattr(tool, "args", None) or {}).get("query") or "").strip()
        data = None
        if query:
            try:
                data = await ask_again(query)
            except Exception as e:
                print(f"{LOG_TAG} could not ask again: {type(e).__name__}", flush=True)
        response.message = notice(data)
        n = len((data or {}).get("results") or []) if isinstance(data, dict) else 0
        print(f"{LOG_TAG} blank search: {'second try found ' + str(n) if n else 'reason given'}", flush=True)
