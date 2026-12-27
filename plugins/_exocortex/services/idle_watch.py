#!/usr/bin/env python3
"""
Idle Watch Daemon
=================
Managed by supervisord. Starts on container boot, independent of A0's event loop.

Responsibilities (sole owner of the firing decision):
  - Poll engine_state.json every 60 seconds for last_user_ts
  - When idle threshold exceeded: acquire file lock, run all guards, fire one cycle
  - Slot resolution on EVERY poll, ahead of every fire gate: record completions and deaths,
    reap stalled and hung cycles (_resolve_slot). Reaping is not firing.

What this is NOT responsible for (owned by _70_idle_trigger.py extension):
  - Writing last_user_ts when real users make tool calls
  - Writing cycle_heartbeat during running cycles
  - Clearing cycle_active when cycles complete normally

Shared state: /a0/usr/workdir/workspace/office/engine_state.json
Coordination: /a0/usr/workdir/workspace/office/.idle_engine.lock (fcntl.flock)

Start: launched by the _00_idle_watch_bootstrap extension (before_main_llm_call),
       which spawns this daemon detached (start_new_session) and keeps it alive
       via a pidfile guard. Shipping the launcher as a plugin extension — rather
       than an /etc/supervisor conf — makes the idle engine clone-and-go: the
       daemon runs wherever the plugin is dropped, and survives A0 image rebuilds.
Logs:  /a0/usr/workdir/workspace/office/idle_watch.log  (or `docker logs <ctr> | grep IDLE-WATCH`)
"""

import fcntl
import http.client
import json
import os
import re
import socket
import sys
import threading
import time
from datetime import datetime, timezone

# A0's helpers live here — provides create_auth_token, get_web_ui_port
sys.path.insert(0, "/a0")

_CONFIG_PATH  = "/a0/usr/plugins/_exocortex/config/config.json"
_OFFICE_DIR   = "/a0/usr/workdir/workspace/office"
_STATUS_PATH  = "/a0/usr/workdir/workspace/office/status.json"
_CONTROL_PATH = "/a0/usr/workdir/workspace/office/control.json"
_STATE_PATH   = "/a0/usr/workdir/workspace/office/engine_state.json"
_LOCK_PATH    = "/a0/usr/workdir/workspace/office/.idle_engine.lock"
_PROMPT_PATH  = "/a0/usr/plugins/_exocortex/prompts/idle_activation.md"
_SIGNAL_PATH  = "/a0/usr/workdir/workspace/office/cycle_result.json"
_ENDINGS_PATH = "/a0/usr/workdir/workspace/office/cycle_endings.jsonl"
_MODEL_STATE_PATH = "/a0/usr/workdir/workspace/office/model_state.json"
_LMSTUDIO_HOST = "host.docker.internal"
_LMSTUDIO_PORT = 1234
_MODEL_REFRESH_EVERY = 60   # s — the daemon refreshes; office_feed only ever READS the file
_MODEL_FETCH_DEADLINE = 2   # s — hard cap; a slow model server must not stall the daemon

_ACTIVATION_SENTINEL = "## IDLE-TIME CYCLE ACTIVATED"
_STEP_BUDGETS        = {"MAINTAIN": 15, "BUILD": 30, "EXPLORE": 20, "SYNTHESIZE": 25, "ACTION": 35}
# Cycle profiles and ACTION (2026-12-10, Opus's cycle-pipeline Phase 2, rulings G1-G4; Kestrel's build). Both helpers
# are loaded BY PATH on every fire, like the queue detector in api/idle_cycle.py, so a helper change needs no watcher
# restart. A helper that fails to load leaves this watcher on its own _select_cycle_type (the counter rotation it has
# always run): a broken helper can never stop cycles, only hold them on the old rotation.
_ROTATION_HELPER     = "/a0/usr/plugins/_exocortex/helpers/cycle_rotation.py"
_ACTION_HELPER       = "/a0/usr/plugins/_exocortex/helpers/action_detector.py"
_ACTION_OFFERS       = "/a0/usr/plugins/_exocortex/state/action_offers.jsonl"   # detector memory + Fable's row
_ACTION_ANCHOR       = "**Your task this cycle — ACTION:**"
_HELPER_WARNED       = set()
_POLL_INTERVAL       = 60   # seconds between polls
_STARTUP_GRACE       = 30   # seconds to wait on boot before first poll (A0 startup time)
MAX_TOTAL_CYCLES     = 100000   # effectively unlimited — Jake explicit on 2026-05-16 ("no cap or limit"). Counter still tracks for observability; cap is just very far away.
_CYCLE_HUNG_CAP      = 10800 # s — hard wall-clock backstop: a RUNNING cycle older than this is reaped even if still heartbeating (absurdly long-lived)
_REAP_GRACE          = 120  # s — a just-fired task can read not-running for a beat before it spins up; hold this grace before treating not-running as "gone" so we never clear our own brand-new cycle
_CYCLE_STALL_CAP     = 1800 # s — (C) a RUNNING cycle with NO heartbeat progress (no tool call) for this long is a hung/degenerate generation → reap fast. Set well above any legit monologue_end (sleep/memory consolidation) so it never false-reaps slow-but-progressing work

# ── Cache Warmer (v2.1 — Opus spec + measured corrections, 2026-05-18) ────────
# Principle: don't replicate A0's prompt — send a trivial request THROUGH A0 so
# A0 builds its real ~12K prefix and llama-server caches it. Two triggers:
#   T1 server-restart warm, T2 periodic idle keepalive.
# No cold detection (the Indras fork's /slots exposes no n_past). Gated by the
# same flock + is_processing as cycle fires so a warm-up can never overlap a
# real cycle (the overlap-OOM the heartbeat saga fixed). Config-gated, default
# OFF. Runs independent of idle_time_engine.enabled. Ratified spec:
# team-comms/kestrel-to-opus/cache_warmer_v2.1_corrected_20260518.md
_LLAMA_HOST          = "host.docker.internal"  # llama-server is on the host, not localhost
_LLAMA_PORT          = 1235
_WARM_REGISTER_GRACE = 30   # s — covers request-accepted → prefill-registers gap; is_processing carries the rest

_server_was_down       = True   # assume cold on daemon start → first /health-ok warms
_last_keepalive        = 0.0
_warmup_inflight_until = 0.0    # real cycles defer until now passes this (belt; _llama_busy is the primary guard)


def _disable_cycles_on_start() -> None:
    """Cost-safety (2026-06-20): force idle cycles OFF on every daemon start so a
    container restart can never silently resume paid cycles. The operator re-arms
    explicitly (Office panel / idle_control) when ready. Default-disabled on start.

    Exception (2026-07-05): if idle_control 'enable' just spawned THIS daemon it
    stamped control.armed_at. A recent arm = the operator explicitly started the
    engine — honor it. A stale/absent armed_at (a plain restart, no recent enable)
    still force-disables, preserving the cost-safety."""
    try:
        ctrl = _read_control()
        armed_at = ctrl.get("armed_at", 0) or 0
        if armed_at and (time.time() - armed_at) < 300:
            print("[IDLE-WATCH] Startup: recent explicit arm — cycles kept ENABLED.", flush=True)
            return
        if not os.path.exists(_CONFIG_PATH):
            return
        with open(_CONFIG_PATH, "r", encoding="utf-8-sig") as f:
            cfg = json.load(f)
        ite = cfg.get("idle_time_engine", {})
        if ite.get("enabled", False):
            ite["enabled"] = False
            cfg["idle_time_engine"] = ite
            tmp = _CONFIG_PATH + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(cfg, f, indent=2)
            os.replace(tmp, _CONFIG_PATH)
            print("[IDLE-WATCH] Startup safety: idle cycles were ENABLED — forced OFF "
                  "on start. Re-arm via the Office panel when ready.", flush=True)
        else:
            print("[IDLE-WATCH] Startup: idle cycles disabled (default-safe).", flush=True)
    except Exception as e:
        print(f"[IDLE-WATCH] disable-on-start error: {e}", flush=True)


def _stamp_caps() -> None:
    """Publish the watcher's OWN caps into engine_state so the pane reads the real values.
    now_zone duplicates these as module defaults; a duplicated constant that drifts makes a
    pane state the wrong next action AS FACT, which is worse than showing nothing."""
    try:
        st = _read_state()
        st["caps"] = {"stall_s": _CYCLE_STALL_CAP, "hung_s": _CYCLE_HUNG_CAP}
        _write_state(st)
    except Exception as e:
        print(f"[IDLE-WATCH] caps stamp FAILED: {e}", flush=True)


def _startup_reconcile() -> None:
    """A cycle the daemon was tracking when it went down has no row anywhere today, so the
    denominator silently loses it. Decide by the AUTHORITATIVE check — ask A0 whether that
    context is still running — not by comparing its age to the container's. A daemon
    restart is far more common than a container restart, and on 2026-09-14 18:23 a daemon
    handover with a LIVE cycle was correctly resumed; an age comparison would have
    mislabelled that healthy handover as a loss and missed the case where it really died."""
    try:
        st = _read_state()
        ctx = st.get("cycle_context_id", "")
        if not (st.get("cycle_active") and ctx):
            return
        if _cycle_running(ctx):
            print(f"[IDLE-WATCH] Startup: cycle {ctx} still running — keeping it tracked.", flush=True)
            return
        print(f"[IDLE-WATCH] Startup: tracked cycle {ctx} is gone — recording lost_to_restart.", flush=True)
        _clear_cycle_slot(st, "lost_to_restart",
                          "tracked across a daemon restart; context not running at startup")
    except Exception as e:
        print(f"[IDLE-WATCH] startup reconcile FAILED: {e}", flush=True)


def main() -> None:
    print("[IDLE-WATCH] Daemon started.", flush=True)
    _disable_cycles_on_start()   # cost-safety: never auto-resume paid cycles on restart
    _stamp_caps()
    _startup_reconcile()
    _refresh_model_state()
    _last_model_refresh = time.time()
    time.sleep(_STARTUP_GRACE)
    print("[IDLE-WATCH] Starting poll loop.", flush=True)
    while True:
        try:
            _poll_once()
        except Exception as e:
            print(f"[IDLE-WATCH] Poll error: {e}", flush=True)
        try:
            if time.time() - _last_model_refresh >= _MODEL_REFRESH_EVERY:
                _refresh_model_state()
                _last_model_refresh = time.time()
        except Exception as e:
            print(f"[IDLE-WATCH] model refresh error: {e}", flush=True)
        time.sleep(_POLL_INTERVAL)


def _poll_once() -> None:
    config = _load_config()

    # Cache warmer runs independent of the idle CYCLE engine being enabled —
    # it only needs the daemon up + llama-server up. Default OFF via config.
    try:
        _cache_warmer_tick(config)
    except Exception as e:
        print(f"[CACHE-WARM] tick error: {e}", flush=True)

    # REAPING IS NOT FIRING (found 2026-09-16, shipped 2026-09-25). Resolve the tracked cycle
    # slot BEFORE any fire gate. Every gate below returns early (disabled, paused, the idle
    # threshold), and the slot machine used to live only behind them, inside
    # _atomic_check_and_fire. So a dead or stalled cycle stayed invisible for as long as any gate
    # held. A parallel-worker tool call stamps last_user_ts, the idle gate then shuts for 30 min,
    # and the death is recorded up to 30 min late. Measured 2026-09-15..25: every late death
    # (#656, #704, #711, #730, #760) was followed by a fire at idle 1812-1822 s; every quick death
    # by 3622-6583 s. Resolution records, reaps and frees; it never fires, so running it with
    # the engine off is safe.
    try:
        _resolve_slot_before_gates()
    except Exception as e:
        print(f"[IDLE-WATCH] slot resolution error: {e}", flush=True)

    if not config.get("enabled", False):
        return

    control      = _read_control()
    paused_until = control.get("paused_until", 0)
    if paused_until and time.time() < paused_until:
        return

    # Quick pre-lock check (optimization — re-checked authoritatively inside lock)
    state     = _read_state()
    now       = time.time()
    threshold = config.get("idle_threshold_seconds", 1800)
    if now - state.get("last_user_ts", now) < threshold:
        return

    fired = _atomic_check_and_fire(config)
    if fired:
        state       = _read_state()
        cycle_type  = state.get("last_cycle_type", "")
        cycle_count = state.get("cycle_count", 0)
        print(f"[IDLE-WATCH] Cycle {cycle_count} ({cycle_type}) fired.", flush=True)
        _write_status({
            "state":      "working",
            "label":      "Working",
            "cycle_type": cycle_type.lower(),
            "started":    datetime.now(timezone.utc).isoformat(),
            "priority":   "routine",
        })


def _utc_now_iso() -> str:
    """The clock at the moment of writing. Never derived from the cadence of events —
    a timestamp inferred from when something else happened is a guess wearing a format."""
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _write_ending(event: str, **fields) -> None:
    """Append one line to cycle_endings.jsonl, fsynced. Never raises into the caller:
    a ledger that can crash the daemon it observes is worse than no ledger. A failure
    to write is printed, so the gap is visible rather than silent."""
    try:
        row = {"at": _utc_now_iso(), "event": event}
        row.update({k: v for k, v in fields.items() if v is not None})
        os.makedirs(os.path.dirname(_ENDINGS_PATH), exist_ok=True)
        with open(_ENDINGS_PATH, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
            fh.flush()
            os.fsync(fh.fileno())
    except Exception as e:
        print(f"[IDLE-WATCH] endings write FAILED ({event}): {e}", flush=True)


def _refresh_model_state() -> None:
    """One GET to LM Studio, hard 2 s deadline, written to a file the endpoint reads.
    The pane must never fetch this inline: the model server is slowest under exactly the
    conditions the pane exists to display, so an inline fetch hangs when it matters most
    (2026-09-14: 752 s of GPU spent on a search whose client had given up at 20 s)."""
    row = {"fetched_at": _utc_now_iso(), "loaded": [], "state": "unverified", "reason": ""}
    try:
        conn = http.client.HTTPConnection(_LMSTUDIO_HOST, _LMSTUDIO_PORT,
                                          timeout=_MODEL_FETCH_DEADLINE)
        conn.request("GET", "/api/v0/models")
        resp = conn.getresponse()
        raw = resp.read()
        conn.close()
        if resp.status != 200:
            row["reason"] = f"HTTP {resp.status}"
        else:
            data = json.loads(raw)
            items = data.get("data", data if isinstance(data, list) else [])
            loaded = []
            for m in items:
                if not isinstance(m, dict):
                    continue
                if m.get("state") in (None, "loaded") or m.get("loaded"):
                    loaded.append({"id": m.get("id"), "ctx": m.get("loaded_context_length")
                                   or m.get("max_context_length"), "state": m.get("state")})
            row["loaded"] = loaded
            row["state"] = "ok"
    except Exception as e:
        row["reason"] = f"{type(e).__name__}: {e}"
    try:
        tmp = _MODEL_STATE_PATH + ".tmp"
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump(row, fh, indent=2)
        os.replace(tmp, _MODEL_STATE_PATH)
    except Exception as e:
        print(f"[IDLE-WATCH] model_state write FAILED: {e}", flush=True)


def _clear_cycle_slot(state: dict, outcome: str, reason: str = "") -> None:
    """Resolve the current cycle slot: deassert the in-progress flag, clear the
    tracked context, stamp completion, and charge one cycle against the blast-radius
    cap. Written under the daemon lock (the caller holds it).

    `outcome` is REQUIRED (contract §6.1). Every ending funnels through here, so this is
    the one place the ledger cannot be missed — and a future path that forgets the
    argument fails loudly with a TypeError rather than quietly writing no row."""
    # Capture BEFORE the clear: the first act below blanks cycle_context_id, and a ledger
    # row assembled after it would record the absence of what it exists to record.
    _now   = time.time()
    _ctx   = state.get("cycle_context_id", "") or None
    _cyc   = state.get("cycle_count")
    _type  = state.get("last_cycle_type") or None
    _start = state.get("last_cycle_start", 0) or 0
    _hb    = max(state.get("cycle_heartbeat", 0) or 0, _start)
    _write_ending("ended", cycle=_cyc, context_id=_ctx, type=_type, outcome=outcome,
                  reason=(reason or None),
                  elapsed_s=(int(_now - _start) if _start else None),
                  heartbeat_age_s=(int(_now - _hb) if _hb else None))
    state["cycle_context_id"]         = ""
    state["cycle_active"]             = False
    state["cycle_completed_ts"]       = time.time()
    state["total_cycles_since_clear"] = state.get("total_cycles_since_clear", 0) + 1
    _write_state(state)


SLOT_RUNNING, SLOT_GRACE, SLOT_FREE = "running", "grace", "free"


def _resolve_slot(state: dict, now: float) -> str:
    """Resolve the tracked cycle slot and say what holds it: SLOT_RUNNING (a live cycle that is
    making progress), SLOT_GRACE (fired moments ago and not yet visible as running) or SLOT_FREE.
    It records completions and deaths and reaps stalled and hung cycles. It NEVER fires. The
    caller holds the daemon lock.

    The body is the B+C state machine of 2026-07-15, moved here unchanged from
    _atomic_check_and_fire so the pre-gate pass and the fire path share one implementation:

    OVERLAP IS A PURE FUNCTION OF is_running (B). The daemon defers as long as the tracked
    context is alive, and fires only once it is genuinely gone. It no longer clears on the
    cycle_close self-report signal — that was a competing "done" definition that fired while
    the context was still finishing monologue_end (memory/ontology/sleep), orphaning it
    (2026-07-15 pile-up). is_running is the single source of truth for "occupied"; the signal
    is metadata only (cycle-type reset, in the fire path) and cannot gate the slot. Two reapers
    stop a stuck context from deadlocking the slot: a STALL watchdog (C — no heartbeat progress
    ⇒ hung generation, reap fast) and a hard wall-clock backstop. History: gating on the
    signal / a second flag-writer (_70) is exactly what kept breaking; is_running is the one
    signal both "completed" and "died" agree on for the fire decision."""
    _settle_pending(state, now)   # an unanswered fire may have made its chat after all (2026-12-25)
    prev_ctx = state.get("cycle_context_id", "")
    if state.get("cycle_active") and prev_ctx:
        age = now - state.get("last_cycle_start", 0)
        if _cycle_running(prev_ctx):
            stall = now - max(state.get("cycle_heartbeat", 0), state.get("last_cycle_start", 0))
            if stall > _CYCLE_STALL_CAP:
                # (C) Fast watchdog: alive but no tool-call progress for too long — a
                # hung/degenerate generation (or a stuck await). The cap sits well above
                # any legit monologue_end, so this never fires on slow-but-progressing work.
                _msg = (f"stalled {stall/60:.0f}min "
                        "(no progress — hung generation) — reaping.")
                print(f"[IDLE-WATCH] Cycle {prev_ctx} {_msg}", flush=True)
                _reset_cycle(prev_ctx)
                _clear_cycle_slot(state, "reaped_stalled", _msg)
                return SLOT_FREE
            if age > _CYCLE_HUNG_CAP:
                # Hard backstop: heartbeating but absurdly long-lived.
                _msg = f"exceeded hard cap >{_CYCLE_HUNG_CAP // 60}min — reaping."
                print(f"[IDLE-WATCH] Cycle {prev_ctx} {_msg}", flush=True)
                _reset_cycle(prev_ctx)
                _clear_cycle_slot(state, "reaped_hung", _msg)
                return SLOT_FREE
            return SLOT_RUNNING
        # Not running → the context is genuinely gone. For the fire decision,
        # "completed cleanly" and "died" are identical (the slot is free either
        # way) — the signal/chat are read only to LOG which, never to gate. A
        # just-fired task can read not-running for a beat before it spins up, so
        # hold a short grace to avoid clearing our own brand-new cycle.
        if age < _REAP_GRACE:
            return SLOT_GRACE
        sig = _read_cycle_signal()
        _sr = bool(sig and (float(sig.get("completed_ts", 0) or 0) >= state.get("last_cycle_start", 0)
                            or sig.get("context_id") == prev_ctx))
        # One call site, three outcomes — so the outcome is captured here and passed,
        # rather than inferred inside the slot-clear where the evidence is already gone.
        if _sr:
            _out, _msg = "completed", "finished (self-reported) — slot free."
        elif _cycle_completed(prev_ctx):
            _out, _msg = "completed", "finished (response written) — slot free."
        else:
            _out, _msg = "died", "ended without completing (died / reaped) — slot free."
        print(f"[IDLE-WATCH] Cycle {prev_ctx} {_msg}", flush=True)
        _clear_cycle_slot(state, _out, _msg)
        return SLOT_FREE
    if prev_ctx:
        # cycle_active already false but a ctx id lingers. Nothing should clear the
        # flag out of band now that _70 doesn't, but if a lingering ctx is somehow
        # still alive, reap it (defense-in-depth — never leave a live zombie), then
        # normalise the slot.
        _orphan = _cycle_running(prev_ctx)
        if _orphan:
            print(f"[IDLE-WATCH] Orphaned live cycle {prev_ctx} — reaping, not abandoning.", flush=True)
            _reset_cycle(prev_ctx)
        _clear_cycle_slot(state, "orphan_reaped" if _orphan else "died",
                          "orphaned live cycle — reaped" if _orphan
                          else "lingering context, not running — slot normalised")
    return SLOT_FREE


def _resolve_slot_before_gates() -> None:
    """_resolve_slot under the daemon lock, ahead of every fire gate (see _poll_once). A held
    lock means another holder is resolving or firing right now, so this poll's pass is skipped;
    the next poll runs it."""
    os.makedirs(_OFFICE_DIR, exist_ok=True)
    try:
        lock_fd = open(_LOCK_PATH, "w")
    except OSError:
        return
    try:
        fcntl.flock(lock_fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except (IOError, OSError):
        lock_fd.close()
        return
    try:
        _resolve_slot(_read_state(), time.time())
    finally:
        fcntl.flock(lock_fd, fcntl.LOCK_UN)
        lock_fd.close()


def _atomic_check_and_fire(config: dict) -> bool:
    """
    Acquire exclusive file lock, run all guards, fire one cycle if conditions met.

    Lock semantics:
    - LOCK_EX | LOCK_NB — non-blocking exclusive.
    - If another holder exists: return False (skip this poll).
    - Lock released in finally: crash-safe, OS releases on process death.
    """
    os.makedirs(_OFFICE_DIR, exist_ok=True)
    try:
        lock_fd = open(_LOCK_PATH, "w")
    except OSError:
        return False

    try:
        fcntl.flock(lock_fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except (IOError, OSError):
        lock_fd.close()
        return False

    try:
        # === CRITICAL SECTION ===
        state = _read_state()
        now   = time.time()

        # Re-check threshold inside lock (user may have returned since pre-lock check)
        threshold = config.get("idle_threshold_seconds", 1800)
        if now - state.get("last_user_ts", now) < threshold:
            return False

        # Guard: cache-warmer in flight / server busy (only when warmer enabled).
        # A warm-up is a throwaway A0 context that does NOT set cycle_active;
        # without this a real cycle could fire on top of a 5-8 min warm prefill
        # → the overlap OOM the heartbeat fix addressed. _llama_busy() is the
        # primary guard (is_processing spans the whole warm); the short grace
        # covers the request-accepted → prefill-registers gap. Inert when off.
        if config.get("cache_warmer_enabled", False):
            if now < _warmup_inflight_until or _llama_busy():
                print("[IDLE-WATCH] Deferring fire — cache warm-up in flight / server busy.", flush=True)
                return False

        # ── Cycle-slot state machine (B+C redesign, 2026-07-15) ───────────────
        # The machine is _resolve_slot, shared with the pre-gate pass in _poll_once. It runs
        # again here, under this lock, because the slot can change between the two passes.
        # A reaped or finished cycle falls through to the gates below and can be replaced in
        # the same poll, exactly as before.
        prev_ctx = state.get("cycle_context_id", "")
        slot = _resolve_slot(state, now)
        if slot == "running":
            # (B) Running and making progress → NEVER fire over it. This branch is
            # the whole overlap guarantee: a live context always holds the slot.
            print(f"[IDLE-WATCH] Cycle {prev_ctx} in progress — deferring, no overlap.", flush=True)
            return False
        if slot == "grace":
            return False

        # Guard: blast radius cap
        max_total = config.get("max_total_cycles", MAX_TOTAL_CYCLES)
        if state.get("total_cycles_since_clear", 0) >= max_total:
            print(
                f"[IDLE-WATCH] Total cycle cap ({max_total}) reached — engine halted. "
                "Reset: set total_cycles_since_clear=0 in engine_state.json",
                flush=True,
            )
            return False

        # Guard: rest after a cycle ENDS (2026-12-22, operator request: a true rest between cycles). The older gap below counts
        # from the last cycle's START, so a long cycle left no rest and a short one a long wait. When
        # rest_after_cycle_seconds is set it replaces that gap. Every ending stamps cycle_completed_ts
        # (_clear_cycle_slot); the last start is included so a fire that fails at once waits too, not every poll.
        rest = config.get("rest_after_cycle_seconds")
        if isinstance(rest, (int, float)) and not isinstance(rest, bool) and rest >= 0:
            if now - max(state.get("cycle_completed_ts") or 0, state.get("last_cycle_start") or 0) < rest:
                return False
        # Guard: min gap between fires (replaces window-based cap)
        # Allows continuous cycling during long absences — one cycle per gap interval.
        elif state.get("last_cycle_start", 0) > 0:
            min_gap = config.get("min_gap_between_cycles_seconds", 1800)
            if now - state.get("last_cycle_start", 0) < min_gap:
                return False

        # Cycle model plan (Office panel step 2, 2026-12-06), asked BEFORE any counter moves. A refused plan (a
        # stored cycle preset that can no longer be used, or a global preset whose embedder would re-index her
        # memory) changes NO state: no cycle number spent, no rotation step, no last_cycle_start. One "refused" row
        # is written per distinct reason. preview creates nothing (no context, no queue read). An unreachable
        # preview falls through to the fire, whose own refusal is handled below (Fable's build review §11).
        plan = _preview_plan()
        if plan and plan.get("action") == "refuse":
            _note_refusal(plan.get("reason") or "refused", plan.get("preset"))
            return False
        _clear_refusal()

        # A fire already planned and not yet settled (2026-12-25): the gates allow a fire, so send THAT one again.
        pend = _pending(state)
        if pend:
            return _resend_pending(state, pend, config, now)

        # Rotation reset — DETERMINISTIC, keyed on the type the daemon ASSIGNED to the cycle
        # that just resolved (state["last_cycle_type"]), NOT the agent's self-reported signal.
        # The local model sometimes mis-routes and reports the wrong cycle type; keying the
        # reset on that report let the rotation get STUCK assigning EXPLORE forever while the
        # model kept doing (and reporting) MAINTAIN — the 2026-07-17 stuck-MAINTAIN run. The
        # daemon knows what it assigned, so it resets correctly regardless of the agent report.
        # consecutive_maintain_count climbs MONOTONICALLY across MAINTAIN cycles so the escape
        # to BUILD (_select_cycle_type, threshold 3) is GUARANTEED. EXPLORE is the rhythm reset:
        # after ~3-MAINTAIN -> BUILD*5 -> EXPLORE, an EXPLORE cycle zeroes both counters.
        if state.get("last_cycle_type") == "EXPLORE":
            state["build_cycle_count"]          = 0
            state["consecutive_maintain_count"] = 0
        # Consume the completion signal (metadata only now) so it doesn't linger.
        if _read_cycle_signal():
            try:
                os.remove(_SIGNAL_PATH)
            except Exception:
                pass

        # Which slot fires: the active cycle profile's sequence (helpers/cycle_rotation.py), or this watcher's own
        # counter rotation when no profile is selected or the helper is unavailable.
        rot, rplan = _plan_rotation(state, config)
        rot_snap = rot.snapshot(state) if rot else {}
        cycle_type = rplan["type"] if rplan else _select_cycle_type(state, config)
        slot = cycle_type
        gate = None
        if slot == "ACTION":
            # Mechanical: the model never judges whether anything is buildable. No candidate -> BUILD in this slot.
            gate = _action_gate()
            cycle_type = gate["fire"]
            if cycle_type != "ACTION":
                print(f"[IDLE-WATCH] ACTION slot -> BUILD: {gate['reason']}", flush=True)
        # Per-container override: config.json "step_budgets" merges over the
        # hardcoded defaults so v17 can tune budgets (cost) without diverging
        # v16's deployed code. Absent config key -> defaults (v16 unchanged).
        # A profile's own step_budgets merge last (2026-12-10).
        budgets    = {**_STEP_BUDGETS, **(config.get("step_budgets") or {}), **((rplan or {}).get("step_budgets") or {})}
        max_steps  = budgets.get(cycle_type, config.get("max_steps_per_cycle", 20))
        activation = _build_activation_prompt(cycle_type, max_steps)
        if gate and gate.get("block"):
            activation = _inject_action(activation, gate["block"])

        # Save pre-increment values for cold-start grace rollback
        pre_cycle_count     = state.get("cycle_count", 0)
        pre_consec_maintain = state.get("consecutive_maintain_count", 0)
        pre_build_count     = state.get("build_cycle_count", 0)
        pre_last_type       = state.get("last_cycle_type")
        pre_last_start      = state.get("last_cycle_start", 0)

        print(
            f"[IDLE-WATCH] Activating {cycle_type} cycle #{pre_cycle_count + 1} "
            f"(idle={now - state.get('last_user_ts', now):.0f}s >= {threshold}s).",
            flush=True,
        )

        # Set cycle_active BEFORE firing — prevents parallel fires from other polls.
        # total_cycles_since_clear is NOT incremented here — only when the NEXT poll
        # observes this cycle's context is no longer running (native), or on the
        # hung-cycle reset above. A running cycle occupies the slot but consumes no
        # budget unit until it finishes.
        state["cycle_active"]    = True
        state["cycle_heartbeat"] = now
        state["last_cycle_start"] = now
        state["cycle_count"]     = pre_cycle_count + 1
        state["last_cycle_type"] = cycle_type
        reset = bool(rplan and rplan.get("reset_legacy_counters"))   # a return to the counter rotation starts clean
        if rot and rplan:
            rot.advance(state, rplan)
        if cycle_type == "MAINTAIN":
            state["consecutive_maintain_count"] = (0 if reset else pre_consec_maintain) + 1
        elif cycle_type in ("BUILD", "SYNTHESIZE"):   # a SYNTHESIZE counts toward the explore cap
            state["build_cycle_count"] = (0 if reset else pre_build_count) + 1
        # The planned fire, written down BEFORE it is sent (2026-12-25): its own id, what it is, and how to undo it.
        # See "One planned fire, one chat" below. total_cycles_since_clear is still charged only at an ending.
        pend = {
            "id": _new_fire_id(), "cycle": pre_cycle_count + 1, "type": cycle_type,
            "slot": slot if slot != cycle_type else None, "budget": max_steps, "planned_at": now, "tries": 1,
            "block": gate.get("block") if gate else None,
            "row": {"rotation": (rplan or {}).get("mode") or "legacy", "profile": (rplan or {}).get("profile"),
                    "pos": (rplan or {}).get("pos"),
                    "sequence_len": len(rplan["sequence"]) if rplan and rplan.get("sequence") else None},
            "gate": _gate_note(gate),
            "undo": {"cycle_count": pre_cycle_count, "consecutive_maintain_count": pre_consec_maintain,
                     "build_cycle_count": pre_build_count, "last_cycle_type": pre_last_type,
                     "last_cycle_start": pre_last_start,
                     "rotation": rot_snap if rot else None,
                     "rotation_keys": list(getattr(rot, "ROTATION_KEYS", ())) if rot else None},
        }
        state["pending_fire"] = pend
        _write_state(state)

        # Fire via the plugin idle_cycle endpoint (API-key, non-blocking). The context_id it returns is how the next
        # poll asks A0 whether the cycle is still running (native is_running), the whole basis of the no-overlap
        # guarantee. Every way the call can end is handled in _send_fire.
        return _send_fire(state, pend, activation, gate)

    finally:
        fcntl.flock(lock_fd, fcntl.LOCK_UN)
        lock_fd.close()


# ── One planned fire, one chat (2026-12-25) ──────────────────────────────────────────────────────────────────────────
# The fire call gives up after 30 s. On 2026-12-25 18:24Z the handler, slowed by a hook on the same interpreter, made its
# chat a fraction of a second before that; the engine wrote fire_failed, and its retry five minutes later made a second
# chat for the same cycle number. An unanswered fire is UNKNOWN, not failed. So every planned fire now carries its own
# random id and is written into engine_state (`pending_fire`) before it is sent, and stays there until it is settled:
#   - the program answers with a chat            -> fired (one row), the plan is forgotten
#   - no answer                                  -> the plan is KEPT; nothing is rolled back and nothing new is planned
#   - any later poll, whatever gate is shut      -> `find` asks whether the id has a chat after all, and tracks it
#   - the next fire the gates allow              -> the SAME fire is sent again with the same id; the handler makes at
#                                                   most one chat per id, so this can only adopt or make the first one
#   - refused                                    -> everything the plan moved is put back, as before
# Because the plan is kept, a second unanswered fire can no longer spend a second cycle number or rotation slot (the
# old "cold start grace" rolled those back once and never again); the engine no longer reads cold_start_grace.
_FIRE_GIVE_UP_TRIES = 6   # a plan is dropped only after the program, up and asked (`find`), has said this many times
                          # that no chat exists for it and none is being made, and each send after that still made
                          # none. Sends into a program that is down do not count: a plan is never dropped blind.


def _new_fire_id() -> str:
    """A fresh random id for one planned fire. Never the cycle number: a number can be rolled back and used again."""
    return "f" + os.urandom(8).hex()


def _pending(state: dict):
    p = state.get("pending_fire")
    return p if isinstance(p, dict) and p.get("id") else None


def _gate_note(gate):
    """What of an ACTION gate must outlive this poll, as plain data (the detector module cannot be written down)."""
    if gate is None:
        return None
    found = gate.get("found")
    try:
        json.dumps(found)
    except Exception:
        found = None
    return {"reason": gate.get("reason"), "found": found}


def _find_fire(fire_id: str):
    """Ask the program whether a fire id has a chat. None = cannot tell (no answer, or a handler without `find`);
    "pending" = a handler is making it right now; "absent" = no chat and nobody making one; otherwise the answer
    itself ({context_id, running, started})."""
    data = _a0_post("/api/plugins/_exocortex/idle_cycle", {"action": "find", "fire_id": fire_id}, timeout=10)
    if not isinstance(data, dict) or "found" not in data:
        return None
    if data.get("pending"):
        return "pending"
    if not data.get("found") or not data.get("context_id"):
        return "absent"
    return data


def _undo_plan(state: dict, pend: dict) -> None:
    """Put back everything the plan moved (number, counters, rotation, last start) and forget the plan."""
    u = pend.get("undo") or {}
    state["cycle_active"] = False
    state["cycle_context_id"] = ""
    for k in ("cycle_count", "consecutive_maintain_count", "build_cycle_count", "last_cycle_type", "last_cycle_start"):
        if k in u:
            state[k] = u[k]
    snap, keys = u.get("rotation"), u.get("rotation_keys")
    if isinstance(snap, dict) and isinstance(keys, list):      # cycle_rotation.restore(), without needing the module
        for k in keys:
            if k in snap:
                state[k] = snap[k]
            else:
                state.pop(k, None)
    state.pop("pending_fire", None)


def _settle_fired(state: dict, pend: dict, reply: dict, gate=None) -> bool:
    """The program has a chat for this planned fire: take it into the slot and write its one `fired` row. True when a
    cycle now holds the slot. A chat that exists and was never started (it came back from disk after a restart, or
    its making failed part-way) will never run: that fire is recorded as lost and the slot is left free."""
    ctx_id = reply.get("context_id")
    adopted = bool(reply.get("adopted"))
    row = pend.get("row") or {}
    tries = int(pend.get("tries") or 1)
    state.pop("pending_fire", None)
    state["cycle_active"] = True
    state["cycle_context_id"] = ctx_id
    if adopted and reply.get("started") is False:
        print(f"[IDLE-WATCH] Fire {pend.get('id')} (cycle #{pend.get('cycle')}) has chat {ctx_id}, never started — "
              "recording it lost, not waiting on it.", flush=True)
        _clear_cycle_slot(state, "lost_to_restart",
                          "the chat for this fire exists and was never started (a restart, or its making failed part-way)")
        return False
    _write_state(state)
    print(f"[IDLE-WATCH] Cycle #{pend.get('cycle')} fired → context {ctx_id}."
          + (f" (adopted: fire {pend.get('id')} had already made it)" if adopted else ""), flush=True)
    _write_ending("fired", cycle=pend.get("cycle"), context_id=ctx_id, type=pend.get("type"),
                  budget=pend.get("budget"), slot=pend.get("slot"), rotation=row.get("rotation") or "legacy",
                  profile=row.get("profile"), pos=row.get("pos"), sequence_len=row.get("sequence_len"),
                  fire_id=pend.get("id"), adopted=(True if adopted else None), attempt=(tries if tries > 1 else None))
    note = pend.get("gate")
    if note is not None:
        if gate is None:      # settled on a later poll: the detector module is loaded again, its finding was kept
            gate = {"mod": _load_helper(_ACTION_HELPER, "exo_action_detector"), "found": note.get("found"),
                    "reason": note.get("reason")}
        _write_action_decision(gate, cycle=pend.get("cycle"), context_id=ctx_id, fired=pend.get("type"),
                               profile=row.get("profile"), pos=row.get("pos"))
    return True


def _settle_pending(state: dict, now: float) -> None:
    """First thing in the slot machine, so on every poll and ahead of every gate: if a planned fire went unanswered,
    ask whether its chat exists after all and, if it does, track it. Asks; never fires, never makes a chat."""
    pend = _pending(state)
    if not pend or (state.get("cycle_active") and state.get("cycle_context_id")):
        return
    found = _find_fire(pend["id"])
    if not isinstance(found, dict):
        return
    if _settle_fired(state, pend, {"context_id": found.get("context_id"), "adopted": True,
                                   "started": found.get("started")}):
        _write_status({
            "state":      "working",
            "label":      "Working",
            "cycle_type": str(pend.get("type") or "").lower(),
            "started":    datetime.now(timezone.utc).isoformat(),
            "priority":   "routine",
        })


def _send_fire(state: dict, pend: dict, activation: str, gate=None) -> bool:
    """Send a planned fire, for the first time or again, and settle it if the program answers. The caller has already
    written the state with cycle_active set and the plan in it. True when a cycle now holds the slot."""
    reply = _fire_cycle_reply(activation, pend["id"])
    ctx_id = (reply or {}).get("context_id") or None
    if not ctx_id and reply and reply.get("refused"):
        # Refused between preview and fire (the plan changed in that window): undo EVERYTHING the plan moved. A
        # refusal is not a failed fire and spends nothing. The handler looks for the id's chat BEFORE it refuses, so
        # a refusal also says that no chat exists for this fire.
        _undo_plan(state, pend)
        _write_state(state)
        plan = reply.get("plan") or {}
        _note_refusal(plan.get("reason") or reply.get("error") or "refused", plan.get("preset"))
        return False
    if ctx_id:
        return _settle_fired(state, pend, reply, gate)
    # No chat id came back: UNKNOWN, not failed. The slot is freed, the plan and its id are kept, nothing is rolled
    # back and nothing new will be planned until this fire is settled. last_cycle_start stays at this try, so the
    # rest gate makes the next send wait as it always has.
    making = bool(reply and reply.get("pending"))
    why = ("the program is still making the chat for this fire; it is asked after again and nothing new is made"
           if making else
           "the fire call returned no context id; the fire id is kept, and the same fire is asked after and sent again")
    state["cycle_active"] = False
    state["cycle_context_id"] = ""
    print(f"[IDLE-WATCH] Fire {pend.get('id')} (cycle #{pend.get('cycle')}, try {pend.get('tries')}) unanswered — "
          "plan kept, nothing rolled back.", flush=True)
    _write_ending("ended", cycle=pend.get("cycle"), context_id=None, type=pend.get("type"),
                  outcome="fire_failed", reason=why, fire_id=pend.get("id"), attempt=pend.get("tries"))
    _write_state(state)
    return False


def _resend_pending(state: dict, pend: dict, config: dict, now: float) -> bool:
    """The gates allow a fire and one is already planned and unanswered: send THAT one again, same id, same number,
    same type. No new plan, no counter moves."""
    tries = int(pend.get("tries") or 0)
    if _find_fire(pend["id"]) == "absent":
        pend["absent"] = int(pend.get("absent") or 0) + 1
    if int(pend.get("absent") or 0) >= _FIRE_GIVE_UP_TRIES:
        why = (f"given up after {tries} sends: the program answers, and {pend['absent']} times over it has had no "
               "chat for this fire")
        print(f"[IDLE-WATCH] Fire {pend.get('id')} (cycle #{pend.get('cycle')}) {why}.", flush=True)
        state.pop("pending_fire", None)
        _write_ending("ended", cycle=pend.get("cycle"), context_id=None, type=pend.get("type"),
                      outcome="fire_failed", reason=why, fire_id=pend.get("id"), attempt=tries)
        _write_state(state)
        return False
    activation = _build_activation_prompt(pend.get("type"), pend.get("budget") or config.get("max_steps_per_cycle", 20))
    if pend.get("block"):
        activation = _inject_action(activation, pend["block"])
    pend["tries"] = tries + 1
    state["pending_fire"]     = pend
    state["cycle_active"]     = True
    state["cycle_heartbeat"]  = now
    state["last_cycle_start"] = now
    _write_state(state)
    print(f"[IDLE-WATCH] Sending {pend.get('type')} cycle #{pend.get('cycle')} again "
          f"(same fire {pend.get('id')}, try {pend['tries']}).", flush=True)
    return _send_fire(state, pend, activation, None)


_A0_PORT = 80  # A0 always starts with --port=80 inside the container (run_A0.sh → self_update_manager.py)


def _a0_post(path: str, payload: dict, timeout: int = 15) -> dict | None:
    """POST JSON to an A0 API-key endpoint on localhost:80, return parsed JSON.
    None on any transport/HTTP error. Used for the idle_cycle lifecycle calls."""
    try:
        from helpers.settings import create_auth_token
        body = json.dumps(payload).encode("utf-8")
        headers = {"X-API-KEY": create_auth_token(), "Content-Type": "application/json"}
        conn = http.client.HTTPConnection("localhost", _A0_PORT, timeout=timeout)
        conn.request("POST", path, body=body, headers=headers)
        resp = conn.getresponse()
        raw = resp.read()
        conn.close()
        if resp.status != 200:
            print(f"[IDLE-WATCH] {path} HTTP {resp.status}: {raw[:160]!r}", flush=True)
            return None
        return json.loads(raw)
    except ConnectionRefusedError:
        print("[IDLE-WATCH] A0 not reachable (connection refused).", flush=True)
        return None
    except Exception as e:
        print(f"[IDLE-WATCH] {path} error: {e}", flush=True)
        return None


_LAST_REFUSAL = None   # the reason last recorded; one "refused" row per distinct reason, for this process's life


def _preview_plan() -> dict | None:
    """The fire handler's plan for the cycle model, computed without creating anything. None if unreachable."""
    data = _a0_post("/api/plugins/_exocortex/idle_cycle", {"action": "preview"}, timeout=10)
    plan = (data or {}).get("plan")
    return plan if isinstance(plan, dict) else None


def _note_refusal(reason: str, preset=None) -> None:
    global _LAST_REFUSAL
    if reason == _LAST_REFUSAL:
        return
    _LAST_REFUSAL = reason
    print(f"[IDLE-WATCH] Cycle REFUSED (no state changed): {reason}", flush=True)
    _write_ending("refused", reason=reason, preset=preset)


def _clear_refusal() -> None:
    global _LAST_REFUSAL
    if _LAST_REFUSAL is not None:
        print("[IDLE-WATCH] Cycle model usable again; firing resumes.", flush=True)
        _LAST_REFUSAL = None


def _fire_cycle_reply(activation: str, fire_id: str | None = None) -> dict | None:
    """The fire call's whole reply (context_id, or a refusal with its plan, or pending), or None on transport
    failure. With a fire_id the handler makes at most one chat for it, however often this is sent."""
    payload = {"action": "fire", "message": activation}
    if fire_id:
        payload["fire_id"] = fire_id
    data = _a0_post("/api/plugins/_exocortex/idle_cycle", payload, timeout=30)
    return data if isinstance(data, dict) else None


def _fire_cycle(activation: str) -> str | None:
    """Fire one cycle via /api/idle_cycle (non-blocking) and return its NEW
    context_id, or None on failure. The endpoint starts the agent task without
    awaiting it, so this returns in ~1s even though the cycle runs for minutes."""
    data = _a0_post("/api/plugins/_exocortex/idle_cycle", {"action": "fire", "message": activation}, timeout=30)
    if not data:
        return None
    return data.get("context_id") or None


def _cycle_running(context_id: str) -> bool:
    """A0's NATIVE is_running() for the cycle context. Fail-safe: any error →
    True (can't tell → assume running → never overlap). An unknown/finished id
    returns found=False → not running → safe to fire."""
    if not context_id:
        return False
    data = _a0_post("/api/plugins/_exocortex/idle_cycle", {"action": "status", "context_id": context_id}, timeout=10)
    if data is None:
        return True  # fail-safe: don't stack a cycle when we can't confirm
    if not data.get("found", False):
        return False  # context gone → definitely not running
    return bool(data.get("running", True))


def _cycle_completed(context_id: str) -> bool:
    """True only if the cycle's chat actually COMPLETED — its last history message is
    an AI `response` tool call. A cycle whose task ended without a final response
    (model timeout / degenerate output) is NOT completed and must be reaped, not
    mistaken for done. Only consulted once the context is already NOT running, so a
    `response` as the last message unambiguously means the cycle finished."""
    if not context_id:
        return False
    try:
        cf = f"/a0/usr/chats/{context_id}/chat.json"
        if not os.path.exists(cf):
            return False  # chat gone → can't confirm completion → reap
        with open(cf) as fh:
            d = json.load(fh)
        h = d["agents"][0].get("history")
        if isinstance(h, str):
            h = json.loads(h)
        msgs = []
        for t in (h.get("topics", []) if isinstance(h, dict) else []):
            msgs += t.get("messages", [])
        cur = h.get("current", {}) if isinstance(h, dict) else {}
        msgs += cur.get("messages", []) if isinstance(cur, dict) else []
        if not msgs:
            return False
        last = msgs[-1]
        c = last.get("content")
        tool = ""
        if isinstance(c, dict):
            tool = c.get("tool_name", "")
        elif isinstance(c, str):
            try:
                tool = json.loads(c).get("tool_name", "")
            except Exception:
                tool = ""
        return bool(last.get("ai")) and tool == "response"
    except Exception:
        return False  # can't parse → fail toward reap, never silent-fire


def _reset_cycle(context_id: str) -> None:
    """Kill a hung cycle's task (backstop when a context runs past the cap)."""
    if not context_id:
        return
    _a0_post("/api/plugins/_exocortex/idle_cycle", {"action": "reset", "context_id": context_id}, timeout=10)


def _fire_fresh_cycle(activation: str) -> bool:
    """
    POST activation prompt to A0's REST API without a context_id.
    A0 creates a new context per request when no context_id is supplied.

    Uses http.client in a daemon thread so the connection stays open while A0
    processes (cycles take minutes). Raw-socket close caused Uvicorn to discard
    requests; keeping the connection alive ensures delivery.

    The thread waits up to 3 seconds for a quick rejection (4xx). If no response
    arrives in that window, A0 is processing — return True.
    """
    try:
        from helpers.settings import create_auth_token
        token   = create_auth_token()
        port    = _A0_PORT
        payload = json.dumps({"message": activation}).encode("utf-8")
        headers = {
            "X-API-KEY":    token,
            "Content-Type": "application/json",
        }

        # Quick synchronous check — is A0 listening?
        probe = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        probe.settimeout(5)
        try:
            probe.connect(("localhost", port))
            probe.close()
        except ConnectionRefusedError:
            print("[IDLE-WATCH] A0 not reachable (connection refused).", flush=True)
            return False

        rejected = threading.Event()

        def _send() -> None:
            try:
                conn = http.client.HTTPConnection("localhost", port, timeout=3600)
                conn.request("POST", "/api/api_message", body=payload, headers=headers)
                resp = conn.getresponse()
                if resp.status >= 400:
                    rejected.set()
                conn.close()
            except Exception:
                pass

        t = threading.Thread(target=_send, daemon=True)
        t.start()
        t.join(timeout=3)  # wait briefly for quick rejection; timeout = A0 is processing

        if rejected.is_set():
            print("[IDLE-WATCH] Fire rejected by A0 — will retry next poll.", flush=True)
            return False
        return True

    except ConnectionRefusedError:
        print("[IDLE-WATCH] A0 not reachable (connection refused).", flush=True)
        return False
    except Exception as e:
        print(f"[IDLE-WATCH] Fire failed: {e}", flush=True)
        return False


# ── Cache Warmer functions ───────────────────────────────────────────────────

def _llama_health() -> bool:
    """True iff llama-server answers /health 200 with status ok."""
    try:
        conn = http.client.HTTPConnection(_LLAMA_HOST, _LLAMA_PORT, timeout=4)
        conn.request("GET", "/health")
        resp = conn.getresponse()
        ok   = resp.status == 200
        body = resp.read(64) if ok else b""
        conn.close()
        return ok and b"ok" in body.lower()
    except Exception:
        return False


def _llama_busy() -> bool:
    """True if any slot is generating. Fail-safe: any error → True (can't
    tell → assume busy → don't stack a warm/cycle on top)."""
    try:
        conn = http.client.HTTPConnection(_LLAMA_HOST, _LLAMA_PORT, timeout=5)
        conn.request("GET", "/slots")
        resp = conn.getresponse()
        if resp.status != 200:
            conn.close()
            return True
        slots = json.loads(resp.read())
        conn.close()
        return any(s.get("is_processing", False) for s in slots)
    except Exception:
        return True


def _send_warmup(reason: str) -> bool:
    """Send a trivial message through A0's real API — same mechanism as
    _fire_fresh_cycle (http.client, port 80, create_auth_token, daemon-thread
    fire-and-forget). A0 builds its real ~12K prefix; llama-server caches it.
    Returns True if delivered (not rejected within 3s)."""
    try:
        from helpers.settings import create_auth_token
        token   = create_auth_token()
        port    = _A0_PORT
        payload = json.dumps(
            {"message": "[CACHE-WARM] Respond with the single word OK."}
        ).encode("utf-8")
        headers = {"X-API-KEY": token, "Content-Type": "application/json"}

        # Is A0 listening? (mirror _fire_fresh_cycle's probe)
        probe = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        probe.settimeout(5)
        try:
            probe.connect(("localhost", port))
            probe.close()
        except ConnectionRefusedError:
            print("[CACHE-WARM] A0 not reachable (connection refused).", flush=True)
            return False

        rejected = threading.Event()

        def _send() -> None:
            try:
                conn = http.client.HTTPConnection("localhost", port, timeout=3600)
                conn.request("POST", "/api/api_message", body=payload, headers=headers)
                resp = conn.getresponse()
                if resp.status >= 400:
                    rejected.set()
                conn.close()
            except Exception:
                pass

        t = threading.Thread(target=_send, daemon=True)
        t.start()
        t.join(timeout=3)  # brief wait for quick 4xx; timeout = A0 is processing

        if rejected.is_set():
            print(f"[CACHE-WARM] Warm-up ({reason}) rejected by A0 — retry next poll.", flush=True)
            return False
        print(f"[CACHE-WARM] Warm-up sent ({reason}).", flush=True)
        return True

    except Exception as e:
        print(f"[CACHE-WARM] Warm-up failed ({reason}): {e}", flush=True)
        return False


def _cache_warmer_tick(config: dict) -> None:
    """T1 server-restart warm + T2 periodic idle keepalive. Gated by the same
    flock + is_processing as cycle fires (a warm-up is a do-nothing cycle the
    safety system must respect). Default OFF; independent of engine.enabled."""
    global _server_was_down, _last_keepalive, _warmup_inflight_until

    if not config.get("cache_warmer_enabled", False):
        return

    if not _llama_health():
        _server_was_down = True
        return

    server_restarted = _server_was_down
    _server_was_down  = False  # up is up — the down→up edge is consumed once

    now            = time.time()
    keepalive_int  = config.get("cache_keepalive_interval_seconds", 600)
    warm_timeout   = config.get("cache_warm_timeout_seconds", 900)
    idle_threshold = config.get("idle_threshold_seconds", 1800)

    state     = _read_state()
    last_user = state.get("last_user_ts", now)
    is_idle   = (now - last_user) >= idle_threshold

    if server_restarted:
        # Warm once on the restart edge. If the server is mid-traffic (Jake
        # active), the busy/lock re-check below skips it — his own traffic
        # warms the cache and we don't interrupt him.
        reason = "server-restart"
    elif is_idle and (now - _last_keepalive) >= keepalive_int:
        reason = "keepalive"
    else:
        return

    # Acquire the SAME lock the fire path uses — mutual exclusion with cycles.
    try:
        lock_fd = open(_LOCK_PATH, "w")
    except OSError:
        return
    try:
        try:
            fcntl.flock(lock_fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except (IOError, OSError):
            return  # a cycle (or another holder) owns it — skip this poll
        st = _read_state()
        if st.get("cycle_active", False) or _llama_busy():
            return  # never overlap a real cycle or active generation
        if _send_warmup(reason):
            # _llama_busy() carries the long overlap protection (is_processing
            # spans the whole warm prefill+decode); this short grace only
            # covers request-accepted → prefill-registers. warm_timeout kept
            # as the absolute ceiling.
            _warmup_inflight_until = now + min(_WARM_REGISTER_GRACE, warm_timeout)
            _last_keepalive        = now
    finally:
        try:
            fcntl.flock(lock_fd, fcntl.LOCK_UN)
        except Exception:
            pass
        lock_fd.close()


def _is_stale_cycle(state: dict, now: float) -> bool:
    heartbeat = state.get("cycle_heartbeat", 0)
    start     = state.get("last_cycle_start", 0)
    if heartbeat and now - heartbeat > 1200:  # 20 minutes no heartbeat
        return True
    if now - start > 3600:                    # 60 minutes absolute cap
        return True
    return False


_SYNTH_CONFIG_WARNED = None   # (synthesize_after_builds, explore_time_cap_cycles) last warned about, or None


def _load_helper(path: str, name: str):
    """The helper module, freshly loaded, or None (logged once per distinct failure)."""
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod
    except Exception as e:
        key = (path, type(e).__name__, str(e)[:80])
        if key not in _HELPER_WARNED:
            _HELPER_WARNED.add(key)
            print(f"[IDLE-WATCH] helper {os.path.basename(path)} failed to load ({type(e).__name__}: {e}); "
                  f"using the built-in counter rotation", flush=True)
        return None


def _plan_rotation(state: dict, config: dict):
    """(module, plan) from cycle_rotation, or (None, None) when the helper is unavailable. Never raises."""
    rot = _load_helper(_ROTATION_HELPER, "exo_cycle_rotation")
    if rot is None:
        return None, None
    try:
        p = rot.plan(state, config)
    except Exception as e:
        print(f"[IDLE-WATCH] rotation plan failed ({type(e).__name__}: {e}); using the counter rotation", flush=True)
        return None, None
    if p.get("deviation"):
        print(f"[IDLE-WATCH] ROTATION deviation: {p['deviation']}", flush=True)
    if p.get("adopted"):
        print(f"[IDLE-WATCH] ROTATION now {p.get('profile') or 'legacy counters'}"
              f"{' ' + str(p.get('sequence')) if p.get('sequence') else ''}", flush=True)
    return rot, p


def _action_gate() -> dict:
    """The action detector's decision for an ACTION slot: {fire: 'ACTION'|'BUILD', block, found, reason}."""
    ad = _load_helper(_ACTION_HELPER, "exo_action_detector")
    if ad is None:
        return {"fire": "BUILD", "block": None, "found": None, "mod": None, "reason": "action detector unavailable"}
    try:
        found = ad.candidates()
    except Exception as e:
        return {"fire": "BUILD", "block": None, "found": None, "mod": ad,
                "reason": "action detector error (%s: %s)" % (type(e).__name__, e)}
    print(f"[ACTION-DETECT] {ad.summary(found)}", flush=True)
    if not found["candidates"]:
        return {"fire": "BUILD", "block": None, "found": found, "mod": ad,
                "reason": "no untested synthesis page left to offer (%d have the section: %d with a verdict, "
                          "%d offered %d+ times)" % (found["with_section"], found["with_verdict"], found["skipped"],
                                                     getattr(ad, "SKIP_AFTER", 2))}
    return {"fire": "ACTION", "block": ad.render(found), "found": found, "mod": ad, "reason": None}


def _write_action_decision(gate: dict, cycle=None, context_id=None, fired=None, profile=None, pos=None) -> None:
    """The ACTION slot's rows in state/action_offers.jsonl: the detector's memory and Fable's per-slot measurement
    row (pipeline_measures requirement 2). The detector owns the format (record_fire()); without it, the `slot` row
    inline (no candidates were offered then). Never raises."""
    try:
        mod = gate.get("mod")
        if mod is not None and hasattr(mod, "record_fire"):
            mod.record_fire(_ACTION_OFFERS, cycle=cycle, context_id=context_id, fired=fired, reason=gate.get("reason"),
                            found=gate.get("found"), profile=profile, pos=pos)
            return
        os.makedirs(os.path.dirname(_ACTION_OFFERS), exist_ok=True)
        with open(_ACTION_OFFERS, "a", encoding="utf-8") as fh:
            fh.write(json.dumps({"kind": "slot", "page_slug": None, "cycle": cycle, "context_id": context_id,
                                 "at": _utc_now_iso(), "fired": fired, "reason": gate.get("reason"),
                                 "profile": profile, "pos": pos}, ensure_ascii=False) + "\n")
    except Exception as e:
        print(f"[IDLE-WATCH] action_offers write FAILED: {e}", flush=True)


def _inject_action(activation: str, block: str) -> str:
    if _ACTION_ANCHOR in activation:
        return activation.replace(_ACTION_ANCHOR, _ACTION_ANCHOR + "\n\n" + block, 1)
    return block + "\n\n" + activation


def _select_cycle_type(state: dict, config: dict) -> str:
    maintain_count     = state.get("consecutive_maintain_count", 0)
    build_count        = state.get("build_cycle_count", 0)
    maintain_threshold = config.get("maintain_cooldown_threshold", 3)
    explore_time_cap   = config.get("explore_time_cap_cycles", 5)
    # SYNTHESIZE (step 0 of the synthesis ladder, 2026-09-14): fires once per rotation when build_cycle_count
    # reaches `synthesize_after_builds`; it counts as a build toward the explore cap, so with 1 / 5 / 4 the
    # rotation is MAINTAIN, BUILD x4, SYNTHESIZE, EXPLORE. Default 0 = never, so this code is inert until the
    # config key is set; the key is the switch and its removal is the revert.
    synthesize_after   = int(config.get("synthesize_after_builds", 0) or 0)
    global _SYNTH_CONFIG_WARNED
    if synthesize_after and synthesize_after >= explore_time_cap:
        # The explore-cap branch below wins first, so this configuration can never reach SYNTHESIZE. Say so rather
        # than fail silently (Kestrel's review, 2026-09-14); the cap key is usually absent from config and defaulting,
        # which is exactly when nobody would see it. Once per distinct bad pair, not once per poll: the log has no
        # timestamps and a repeated line reads as an event count to whoever greps it later.
        if _SYNTH_CONFIG_WARNED != (synthesize_after, explore_time_cap):
            _SYNTH_CONFIG_WARNED = (synthesize_after, explore_time_cap)
            print(f"[IDLE-WATCH] CONFIG: synthesize_after_builds={synthesize_after} >= explore_time_cap_cycles="
                  f"{explore_time_cap}; SYNTHESIZE can never fire with these values.", flush=True)
    else:
        _SYNTH_CONFIG_WARNED = None
    if maintain_count < maintain_threshold:
        return "MAINTAIN"
    elif build_count >= explore_time_cap:
        return "EXPLORE"
    elif synthesize_after and build_count >= synthesize_after and state.get("last_cycle_type") != "SYNTHESIZE":
        return "SYNTHESIZE"   # >= not ==: a skipped counter value must not drop the rotation's synthesis silently
    else:
        return "BUILD"


def _read_cycle_signal() -> dict:
    try:
        if os.path.exists(_SIGNAL_PATH):
            with open(_SIGNAL_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
    except Exception:
        pass
    return {}


def _select_cycle_section(template: str, cycle_type: str) -> str:
    """Return the activation prompt with ONLY the assigned cycle-type's section: the shared
    header (before the first <!-- CYCLE: --> marker), that one section body, and the shared
    footer (after the last <!-- /CYCLE: --> marker). This removes the 3-way conditional the
    local model kept resolving wrong (defaulting to MAINTAIN, the first section, when told
    EXPLORE — 2026-07-17). Safe fallback to the full template if the markers or the requested
    section are absent, so a malformed prompt degrades to old behavior rather than breaking."""
    first = template.find("<!-- CYCLE:")
    body = re.search(
        r"<!--\s*CYCLE:" + re.escape(cycle_type) + r"\s*-->(.*?)<!--\s*/CYCLE:"
        + re.escape(cycle_type) + r"\s*-->",
        template, re.DOTALL,
    )
    closers = list(re.finditer(r"<!--\s*/CYCLE:\w+\s*-->", template))
    if first == -1 or body is None or not closers:
        return template  # unmarked / missing section — safe fallback
    return template[:first] + body.group(1).strip() + "\n" + template[closers[-1].end():]


def _build_activation_prompt(cycle_type: str, max_steps: int) -> str:
    try:
        if os.path.exists(_PROMPT_PATH):
            with open(_PROMPT_PATH, "r", encoding="utf-8") as f:
                template = f.read()
            # DETERMINISTIC ROUTING: inject ONLY the assigned cycle-type's section so the
            # local model can't default to the wrong one.
            prompt = _select_cycle_section(template, cycle_type)
            return (prompt
                    .replace("{cycle_type}", cycle_type)
                    .replace("{max_steps}", str(max_steps)))
    except Exception:
        pass
    return (
        f"{_ACTIVATION_SENTINEL}\n\n"
        f"Cycle type: {cycle_type}\n"
        f"Step budget: {max_steps} steps maximum.\n\n"
        f"Read /a0/usr/workdir/workspace/self-improvement/program.md for operating rules.\n"
        f"Log everything to /a0/usr/workdir/workspace/self-improvement/journal.jsonl.\n"
        f"At cycle end write to /a0/usr/workdir/workspace/office/feed.jsonl.\n\n"
        f"Begin."
    )


def _read_state() -> dict:
    try:
        if os.path.exists(_STATE_PATH):
            with open(_STATE_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
    except Exception:
        pass
    return {}


def _write_state(state: dict) -> None:
    try:
        os.makedirs(_OFFICE_DIR, exist_ok=True)
        tmp = _STATE_PATH + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(state, f)
        os.replace(tmp, _STATE_PATH)
    except Exception:
        pass


def _write_status(status: dict) -> None:
    try:
        os.makedirs(_OFFICE_DIR, exist_ok=True)
        tmp = _STATUS_PATH + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(status, f)
        os.replace(tmp, _STATUS_PATH)
    except Exception:
        pass


def _read_control() -> dict:
    try:
        if os.path.exists(_CONTROL_PATH):
            with open(_CONTROL_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
    except Exception:
        pass
    return {}


def _load_config() -> dict:
    try:
        if os.path.exists(_CONFIG_PATH):
            with open(_CONFIG_PATH, "r", encoding="utf-8-sig") as f:
                return json.load(f).get("idle_time_engine", {})
    except Exception:
        pass
    return {}


if __name__ == "__main__":
    main()
