"""
Cycle rotation: which cycle type fires next (2026-12-10)
========================================================
Spec: Opus/design-notes/2026-12-10-cycle-pipeline-evolution.md §Cycle Profiles ("Sequences, Not Counters").
One module, two readers: services/idle_watch.py decides with it, and api/office_feed.py previews with it. Until now
the feed carried "a faithful copy" of the watcher's selector, which had to change in lockstep by hand.

A PROFILE IS AN EXPLICIT SEQUENCE. The watcher walks `rotation_pos` through the active profile's `sequence`, wrapping to 0
after the last slot. What the panel shows is what fires. Counters could not do this: with Opus's first numbers,
Balanced (3/1/6) gave B B B S A S E and Distill (2/0/4) gave B B S B E (Kestrel/studies/2026-12-10-cycle-pipeline/
simulate_profiles.py, whose control reproduces the live B B B B S E).

STATE (engine_state.json, written only by the watcher)
  rotation_profile   name of the profile in force, or absent (legacy counter rotation)
  rotation_sequence  SNAPSHOT of that profile's sequence, taken when it was adopted
  rotation_pos       index of the NEXT slot to fire
CONFIG (config.json idle_time_engine)
  cycle_profile      the operator's selection (a name), or absent/empty = legacy
  cycle_profiles     optional {name: {sequence, step_budgets}}; merged over BUILTIN_PROFILES by name

RULES (each tested in test_cycle_rotation.py)
  - Switching takes effect at the next ROTATION BOUNDARY: in profile mode when rotation_pos is 0 (the previous slot was
    the sequence's last); in legacy mode on the poll after an EXPLORE (or with no history). Never mid-rotation: no
    mapping of a half-walked sequence onto another, and nothing to game. A profile edited in place also waits for the
    boundary, because the sequence in force is a snapshot.
  - No selection: today's counter rotation, exactly (legacy_select is idle_watch ed438b21's _select_cycle_type). So
    deploying this changes nothing until someone selects a profile.
  - A selection that does not resolve to a valid profile changes nothing: the rotation in force continues and the plan
    carries a `deviation` saying why. It is never silently replaced by a default.
  - Clearing the selection returns to legacy at the next boundary, with the legacy counters zeroed.
  - plan() never writes. advance() applies a plan to the state; snapshot()/restore() let the watcher undo it when a fire
    is refused or fails, exactly as it already undoes its counters.

No LLM calls. No file I/O: the caller passes the state and the config.
"""

TYPES = ("BUILD", "SYNTHESIZE", "ACTION", "EXPLORE", "MAINTAIN")
MAX_SEQUENCE = 32
MAX_BUDGET = 200
ROTATION_KEYS = ("rotation_profile", "rotation_sequence", "rotation_pos")

BUILTIN_PROFILES = {
    "Survey":   {"sequence": ["BUILD", "BUILD", "BUILD", "BUILD", "SYNTHESIZE", "EXPLORE"]},
    "Balanced": {"sequence": ["BUILD", "BUILD", "SYNTHESIZE", "ACTION", "EXPLORE"]},
    "Forge":    {"sequence": ["BUILD", "SYNTHESIZE", "ACTION", "EXPLORE"]},
    "Distill":  {"sequence": ["BUILD", "BUILD", "SYNTHESIZE", "EXPLORE"]},
}


def profiles(cfg: dict) -> dict:
    """Built-in profiles, with config's `cycle_profiles` merged over them by name (a config entry replaces a built-in
    of the same name whole). Invalid entries are kept, so validate() can say what is wrong with them."""
    out = {k: dict(v) for k, v in BUILTIN_PROFILES.items()}
    extra = (cfg or {}).get("cycle_profiles")
    if isinstance(extra, dict):
        for name, prof in extra.items():
            out[str(name)] = prof
    return out


def validate(profile) -> str | None:
    """None when the profile is usable, else the reason it is not."""
    if not isinstance(profile, dict):
        return "profile is not an object"
    seq = profile.get("sequence")
    if not isinstance(seq, list) or not seq:
        return "sequence is missing or empty"
    if len(seq) > MAX_SEQUENCE:
        return "sequence has %d slots (max %d)" % (len(seq), MAX_SEQUENCE)
    bad = [s for s in seq if s not in TYPES]
    if bad:
        return "unknown cycle type(s) in sequence: %s" % ", ".join(sorted({str(b) for b in bad}))
    budgets = profile.get("step_budgets")
    if budgets is not None:
        if not isinstance(budgets, dict):
            return "step_budgets is not an object"
        for k, v in budgets.items():
            if k not in TYPES:
                return "step_budgets names an unknown cycle type: %s" % k
            if isinstance(v, bool) or not isinstance(v, int) or not 1 <= v <= MAX_BUDGET:
                return "step_budgets[%s] must be an integer 1..%d" % (k, MAX_BUDGET)
    return None


def resolve(cfg: dict):
    """(name, profile, deviation) for the operator's selection. name None = no selection (legacy)."""
    name = (cfg or {}).get("cycle_profile")
    if name is None or (isinstance(name, str) and not name.strip()):
        return None, None, None
    name = str(name).strip()
    prof = profiles(cfg).get(name)
    if prof is None:
        return name, None, "cycle_profile %r names no profile (known: %s)" % (name, ", ".join(sorted(profiles(cfg))))
    why = validate(prof)
    if why:
        return name, None, "cycle_profile %r is not usable: %s" % (name, why)
    return name, prof, None


def legacy_select(state: dict, cfg: dict) -> str:
    """idle_watch ed438b21 _select_cycle_type, verbatim in its ORDER (MAINTAIN, EXPLORE cap, SYNTHESIZE, BUILD)."""
    cfg = cfg or {}
    maintain_count = state.get("consecutive_maintain_count", 0)
    build_count = state.get("build_cycle_count", 0)
    maintain_threshold = cfg.get("maintain_cooldown_threshold", 3)
    explore_time_cap = cfg.get("explore_time_cap_cycles", 5)
    synthesize_after = int(cfg.get("synthesize_after_builds", 0) or 0)
    if maintain_count < maintain_threshold:
        return "MAINTAIN"
    elif build_count >= explore_time_cap:
        return "EXPLORE"
    elif synthesize_after and build_count >= synthesize_after and state.get("last_cycle_type") != "SYNTHESIZE":
        return "SYNTHESIZE"
    return "BUILD"


def _legacy_boundary(state: dict) -> bool:
    return state.get("last_cycle_type") in (None, "", "EXPLORE")


def plan(state: dict, cfg: dict) -> dict:
    """What the next fire is, without changing anything.
    Keys: mode ('profile' | 'legacy'), type, profile (name in force after this fire, or None), sequence (snapshot in
    force after this fire, or None), pos (slot that fires), next_pos, adopted (True when this fire starts a newly
    selected profile or a legacy return), pending (a selection waiting for the boundary, or None), deviation (why a
    selection is not being used, or None), step_budgets (the profile's overrides, or {})."""
    state = state or {}
    name, prof, deviation = resolve(cfg)
    active = state.get("rotation_profile")
    seq = state.get("rotation_sequence")
    pos = state.get("rotation_pos", 0)
    in_profile = bool(active) and isinstance(seq, list) and bool(seq) and validate({"sequence": seq}) is None
    if in_profile:
        if not isinstance(pos, int) or isinstance(pos, bool) or not 0 <= pos < len(seq):
            pos = 0
        at_boundary = pos == 0
        if at_boundary and name is None:
            # selection cleared: back to the counter rotation from a clean start
            fresh = {**state, "build_cycle_count": 0, "consecutive_maintain_count": 0, "last_cycle_type": "EXPLORE"}
            return {"mode": "legacy", "type": legacy_select(fresh, cfg), "profile": None, "sequence": None,
                    "pos": None, "next_pos": None, "adopted": True, "pending": None, "deviation": None,
                    "step_budgets": {}, "reset_legacy_counters": True}
        if at_boundary and prof is not None and (name != active or list(prof["sequence"]) != list(seq)):
            seq, active, adopted = list(prof["sequence"]), name, True
        else:
            adopted = False
        pending = name if (prof is not None and (name != active or list(prof["sequence"]) != list(seq))) else None
        cur = profiles(cfg).get(active) if active else None
        budgets = (cur or {}).get("step_budgets") if (cur and validate(cur) is None) else None
        return {"mode": "profile", "type": seq[pos], "profile": active, "sequence": list(seq), "pos": pos,
                "next_pos": (pos + 1) % len(seq), "adopted": adopted, "pending": pending, "deviation": deviation,
                "step_budgets": dict(budgets or {}), "returning_to_legacy": name is None}
    # legacy mode
    if prof is not None and _legacy_boundary(state):
        seq = list(prof["sequence"])
        return {"mode": "profile", "type": seq[0], "profile": name, "sequence": seq, "pos": 0,
                "next_pos": 1 % len(seq), "adopted": True, "pending": None, "deviation": None,
                "step_budgets": dict(prof.get("step_budgets") or {})}
    return {"mode": "legacy", "type": legacy_select(state, cfg), "profile": None, "sequence": None, "pos": None,
            "next_pos": None, "adopted": False, "pending": name if prof is not None else None,
            "deviation": deviation, "step_budgets": {}}


def snapshot(state: dict) -> dict:
    """The rotation keys as they are, for restore() (absent keys stay absent)."""
    return {k: state[k] for k in ROTATION_KEYS if k in state}


def restore(state: dict, snap: dict) -> None:
    for k in ROTATION_KEYS:
        if k in snap:
            state[k] = snap[k]
        else:
            state.pop(k, None)


def advance(state: dict, p: dict) -> None:
    """Apply a plan to the state: the slot that fires is spent. Legacy counters stay the watcher's business."""
    if p["mode"] == "profile":
        state["rotation_profile"] = p["profile"]
        state["rotation_sequence"] = list(p["sequence"])
        state["rotation_pos"] = p["next_pos"]
    else:
        for k in ROTATION_KEYS:
            state.pop(k, None)
        if p.get("reset_legacy_counters"):
            state["build_cycle_count"] = 0
            state["consecutive_maintain_count"] = 0


def preview(state: dict, cfg: dict, n: int = 12) -> list:
    """The next n types, simulated through plan()/advance() on a copy (legacy counters stepped as the watcher steps
    them). For the panel. Never touches the real state."""
    st = dict(state or {})
    out = []
    for _ in range(n):
        if st.get("last_cycle_type") == "EXPLORE":
            st["build_cycle_count"] = 0
            st["consecutive_maintain_count"] = 0
        p = plan(st, cfg)
        t = p["type"]
        out.append(t)
        advance(st, p)
        st["last_cycle_type"] = t
        if t == "MAINTAIN":
            st["consecutive_maintain_count"] = st.get("consecutive_maintain_count", 0) + 1
        elif t in ("BUILD", "SYNTHESIZE"):
            st["build_cycle_count"] = st.get("build_cycle_count", 0) + 1
    return out
