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

  find   {fire_id}                   -> {found, pending} and, when found, {context_id, running, started}.
                                        Makes nothing. `pending` = a fire with this id is being
                                        made right now.

Fire ids (2026-12-25): idle_watch gives every planned fire its own random `fire_id` and gives up on the fire call
  after 30 s. A handler slowed past that (2026-12-25 18:24Z: 30 s where one second is usual) still made its chat, the
  engine wrote "failed", and the retry made a second chat. With a fire_id, `fire` makes at most ONE chat per id: the
  id is claimed when the handler starts, before anything slow, and a second `fire` with it answers `pending` while
  the first is at work and the first one's chat (`adopted`) afterwards. The id is kept on the chat as
  context.data["idle_fire_id"], beside the idle_cycle marker and not inside it, so the marker's readers see no
  change. A fire without a fire_id behaves exactly as before.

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
import sys
import threading
import types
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


CYCLE_PRESET_HELPER = "/a0/usr/plugins/_exocortex/helpers/cycle_preset.py"


def cycle_preset_plan() -> dict:
    """The cycle model decision (helpers/cycle_preset.py, loaded by path each fire). An unreadable helper fails OPEN to
    the global preset, loudly: a broken selector must not stop the engine, but it must not be silent either."""
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location("_exo_cycle_preset", CYCLE_PRESET_HELPER)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod.plan()
    except Exception as e:
        print("[CYCLE-PRESET] error (following the global preset): %s: %s" % (type(e).__name__, e), flush=True)
        return {"action": "follow_global", "preset": None, "reason": "cycle preset helper failed (%s)" % type(e).__name__}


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


FIRE_KEY = "idle_fire_id"          # context.data: the engine's own id for the fire that made this chat


def _claims():
    """(ids, lock): the fire ids a handler in this process is making a chat for right now. Kept in sys.modules and not
    in this module, because clearing the handler cache loads this file again while an earlier handler may still be at
    work, and a second copy of the set would not see its claim. The lock is held for the check only, never across an
    await; handlers run on different threads."""
    holder = sys.modules.get("_exo_fire_claims")
    if holder is None:
        holder = types.ModuleType("_exo_fire_claims")
        holder.ids, holder.lock = set(), threading.Lock()
        holder = sys.modules.setdefault("_exo_fire_claims", holder)
    return holder.ids, holder.lock


_CLAIMS, _CLAIMS_LOCK = _claims()


def _fire_id_of(input: dict) -> str:
    fid = input.get("fire_id")
    return fid.strip() if isinstance(fid, str) else ""


def _chat_for_fire(fire_id: str):
    """The chat already made for this fire id, or None. Reads every context's data; makes nothing."""
    for ctx in AgentContext.all():
        try:
            if ctx.get_data(FIRE_KEY) == fire_id:
                return ctx
        except Exception:
            continue       # a context still being constructed has no data yet; its claim covers it
    return None


def _fire_answer(ctx) -> dict:
    """`started` False = the chat exists and no task was ever started for it in this process (it came back from disk
    after a restart, or its making failed part-way). Such a chat will never run."""
    return {"context_id": ctx.id, "running": ctx.is_running(), "started": getattr(ctx, "task", None) is not None,
            "adopted": True}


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
            # One chat per fire id (2026-12-25). The id is CLAIMED here, before the preset plan, the queue detector
            # or the context: a retry that arrives while this handler is still at work finds the claim and makes
            # nothing. A claim lives in this process only and is always released, whatever way the making ends.
            fire_id = _fire_id_of(input)
            if fire_id:
                with _CLAIMS_LOCK:
                    if fire_id in _CLAIMS:
                        return {"pending": True, "fire_id": fire_id}
                    made = _chat_for_fire(fire_id)
                    if made is None:
                        _CLAIMS.add(fire_id)
                if made is not None:
                    print("[IDLE-CYCLE] fire %s already has chat %s; nothing made" % (fire_id, made.id), flush=True)
                    return _fire_answer(made)
            try:
                return await self._fire(input, fire_id)
            finally:
                if fire_id:
                    with _CLAIMS_LOCK:
                        _CLAIMS.discard(fire_id)

        elif action == "preview":
            # What the next fire would do with the model, WITHOUT doing it: no context, no queue read, no record.
            return {"plan": cycle_preset_plan()}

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

        elif action == "find":
            # Does this fire id have a chat? Makes nothing, starts nothing.
            fire_id = _fire_id_of(input)
            if not fire_id:
                return {"error": "fire_id required"}
            with _CLAIMS_LOCK:
                if fire_id in _CLAIMS:
                    return {"found": False, "pending": True}
                made = _chat_for_fire(fire_id)
            if made is None:
                return {"found": False, "pending": False}
            return {"found": True, "pending": False, **_fire_answer(made)}

        elif action == "reset":
            cid = input.get("context_id", "")
            ctx = AgentContext.get(cid) if cid else None
            if not ctx:
                return {"found": False, "reset": False}
            ctx.kill_process()  # DeferredTask.kill() — stop a hung cycle
            return {"found": True, "reset": True}

        return {"error": f"unknown action {action!r}. Use fire | find | preview | status | reset."}

    async def _fire(self, input: dict, fire_id: str) -> dict | Response:
        """Make one cycle chat and start it. The body of the `fire` action as it was, moved here unchanged so that
        process() can release the fire id's claim however this ends; the one added line stamps the id on the chat."""
        message = input.get("message", "")
        if not message:
            return {"error": "message required"}
        # The idle-cycle model (Office panel step 2). Decided BEFORE anything is created: a stored selection that
        # can no longer be used refuses the fire here, so a refused fire leaves no context, no offer, no ledger row.
        cycle_plan = cycle_preset_plan()
        if cycle_plan.get("action") == "refuse":
            print("[CYCLE-PRESET] REFUSED to fire: %s" % cycle_plan.get("reason"), flush=True)
            return {"error": "cycle preset unusable: %s" % cycle_plan.get("reason"), "refused": "cycle_preset",
                    "plan": cycle_plan}
        message, queue_finding, queue_detector = await queue_inject(message)
        # Mirror /api/api_message context creation — but DO NOT await the task.
        config = initialize_agent()
        context = AgentContext(config=config, type=AgentContextType.USER)
        if fire_id:
            context.set_data(FIRE_KEY, fire_id)   # how a retry of this same fire finds this chat
        if cycle_plan.get("action") == "apply":
            # A0's own per-chat override, set before communicate(): the whole cycle (chat, utility, embedding
            # slots) resolves through it. Only a preset NAME is stored, never a model dict.
            context.set_data("chat_model_override", {"preset_name": cycle_plan["preset"]})
            print("[CYCLE-PRESET] applied %s to %s" % (cycle_plan["preset"], context.id), flush=True)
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
            "cycle_preset": cycle_plan.get("preset") if cycle_plan.get("action") == "apply" else None,
        })
        context.last_message = datetime.now(timezone.utc)
        context.communicate(UserMessage(message=message))  # starts DeferredTask; returns now
        if queue_finding is not None:
            await queue_record(queue_detector, queue_finding, context.id)
        return {"context_id": context.id, "running": context.is_running()}
