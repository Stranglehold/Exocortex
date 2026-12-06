"""
Idle Cycle lifecycle endpoint — POST /api/idle_cycle  (API-key auth)
====================================================================
Lets the idle_watch daemon manage autonomous cycle contexts using Agent Zero's
NATIVE context state instead of the tool-call heartbeat proxy.

Why this exists (2026-07-05): the idle engine used to infer "is the cycle still
generating?" from `cycle_heartbeat`, which the _70 sensor only updates on tool
calls. A cycle that makes ZERO tool calls (model timeout / degenerate one-line
output) never advanced the heartbeat, so the daemon declared it stale at the
20-min mark and fired a NEW cycle on top of it — the overlap / pile-up.

A0 already tracks this natively: `AgentContext.is_running()` == `task.is_alive()`
is True for the whole cycle, independent of whether it makes tool calls. This
endpoint exposes that (and cycle fire/reset) over API-key auth so the separate
daemon process can use it. Neither native endpoint fit: /api/api_message awaits
task.result() (blocks for minutes); /api/message_async returns the id
immediately but requires web/CSRF auth the daemon does not have.

Actions:
  fire   {message, lifetime_hours?}  -> create a fresh USER context, START the
                                        agent task (does NOT await), return
                                        {context_id, running}.
  status {context_id}                -> {found, running, last_message}. running
                                        is A0's own is_running(). Unknown id ->
                                        found False, running False (the context
                                        finished / was never here -> safe to fire).
  reset  {context_id}                -> kill the context's task (hung-cycle
                                        backstop). {found, reset}.

Queue detector (2026-12-02, Opus/design-notes/2026-12-02-build-saturation-fix.md):
  `fire` writes the queue detector's finding ([QUEUE] or [ANALYZE]) into a BUILD
  activation message before the cycle starts, so the model never judges whether
  the wiki is "saturated". helpers/queue_detector.py is loaded by path on every
  fire, so an edit to it applies without a restart. Fails open: any error leaves
  the message unchanged and prints [QUEUE-DETECT] error; the BUILD prompt calls a
  missing injection a system error. Once the context exists, the offer (stamped
  with its context id) and any newly skipped source are appended to
  state/queue_offers.jsonl; an offer counts toward the skip only after
  idle_watch's ledger shows that cycle completed. A failure there keeps the
  injection.
"""

import asyncio
import importlib.util
import os
from datetime import datetime, timezone

from agent import AgentContext, AgentContextType, UserMessage
from helpers.api import ApiHandler, Request, Response
from initialize import initialize_agent

QUEUE_DETECTOR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "helpers",
                              "queue_detector.py")


def _load_queue_detector():
    spec = importlib.util.spec_from_file_location("exo_queue_detector", QUEUE_DETECTOR)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


async def queue_inject(message: str):
    """(message, finding, detector): the BUILD activation message with the queue finding written in; any other
    message unchanged with finding None. Fails open."""
    try:
        qd = _load_queue_detector()
        if not qd.is_build_activation(message):
            return message, None, None
        finding = await asyncio.to_thread(qd.find)        # reads ~500 wiki pages: off the event loop
        out = qd.inject(message, qd.render(finding))
    except Exception as e:
        print(f"[QUEUE-DETECT] error ({type(e).__name__}: {e}); BUILD message unchanged", flush=True)
        return message, None, None
    for stem, source, offers in finding.get("newly_skipped", []):
        print(f"[QUEUE-DETECT] skip source={source} offers={offers} (no page cites it)", flush=True)
    print(f"[QUEUE-DETECT] BUILD {qd.summary(finding)}", flush=True)
    return out, finding, qd


async def queue_record(qd, finding, context_id: str) -> None:
    """Append the offer (stamped with the cycle's context id; it counts only once the ledger shows that cycle
    completed) and any new skips. A failure here keeps the injection."""
    try:
        await asyncio.to_thread(qd.record, finding, qd.OFFERS, context_id)
    except Exception as e:
        print(f"[QUEUE-DETECT] record error ({type(e).__name__}: {e}); injection kept, offer not recorded",
              flush=True)


class IdleCycle(ApiHandler):
    """POST /api/idle_cycle — fire | status | reset an autonomous cycle context."""

    @classmethod
    def requires_auth(cls) -> bool:
        return False  # no web session

    @classmethod
    def requires_api_key(cls) -> bool:
        return True  # daemon authenticates with X-API-KEY (same as /api/api_message)

    @classmethod
    def requires_csrf(cls) -> bool:
        return False

    @classmethod
    def get_methods(cls) -> list[str]:
        return ["POST"]

    async def process(self, input: dict, request: Request) -> dict | Response:
        action = (input.get("action") or "").strip().lower()

        if action == "fire":
            message = input.get("message", "")
            if not message:
                return {"error": "message required"}
            message, queue_finding, queue_detector = await queue_inject(message)
            # Mirror /api/api_message context creation — but DO NOT await the task.
            config = initialize_agent()
            context = AgentContext(config=config, type=AgentContextType.USER)
            AgentContext.use(context.id)
            context.set_data("lifetime_hours", input.get("lifetime_hours", 24))
            # Attendedness marker, read by _07_recovery_gate as its PRIMARY signal.
            # Set here, in-process, BEFORE communicate() starts the DeferredTask, so
            # there is no file, no daemon and no window between firing and recording.
            # engine_state.json cannot serve: idle_watch fires first and writes second,
            # so a failed write leaves the previous cycle's id behind and the gate then
            # fails OPEN on exactly the unattended turn it exists for.
            #
            # A DICT, never a boolean. Step 0 needs this key to carry the minted cycle
            # id; shipping it as True would force either a rename (severed consumer) or
            # a dict tested against a boolean. _07 tests PRESENCE of the key.
            context.set_data("idle_cycle", {
                "cycle_id": input.get("cycle_id"),
                "fired_at": datetime.now(timezone.utc).isoformat(),
            })
            context.last_message = datetime.now(timezone.utc)
            context.communicate(UserMessage(message=message))  # starts DeferredTask; returns now
            if queue_finding is not None:
                await queue_record(queue_detector, queue_finding, context.id)
            return {"context_id": context.id, "running": context.is_running()}

        elif action == "status":
            cid = input.get("context_id", "")
            ctx = AgentContext.get(cid) if cid else None
            if not ctx:
                return {"found": False, "running": False}
            lm = ctx.last_message
            return {
                "found": True,
                "running": ctx.is_running(),
                "last_message": lm.isoformat() if lm else None,
            }

        elif action == "reset":
            cid = input.get("context_id", "")
            ctx = AgentContext.get(cid) if cid else None
            if not ctx:
                return {"found": False, "reset": False}
            ctx.kill_process()  # DeferredTask.kill() — stop a hung cycle
            return {"found": True, "reset": True}

        return {"error": f"unknown action {action!r}. Use fire | status | reset."}
