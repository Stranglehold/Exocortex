"""
Idle Config API Handler
=======================
Route (auto-registered): POST /api/plugins/_exocortex/idle_config

Actions:
  get_presets  — A0's model presets, names and model ids only, each with its compatibility verdicts.
  set_preset   — RETIRED (2026-12-06). It wrote A0's GLOBAL model_preset, which also changes Jake's own chats and
                 the utility slot. Jake's ruling (Kestrel's session, 2026-12-06): "I'd like the office panel to be the
                 place where you set the model for the idle cycles, I know there is a place inside of agent zero to
                 set the default model so we should try to work with the existing places for setting the default
                 model rather than making our own path and reinventing the wheel." So the default model is set in A0's
                 own settings; the idle-cycle model arrives in step 2 as a per-cycle selection applied through A0's
                 own per-chat override (context chat_model_override), never by writing the global file.

Interim original: Opus, 2026-12-06 (design-notes/2026-12-06-office-panel-revamp.md, CONFIG). Step-0 revision: Kestrel,
2026-12-06, per Fable's build review §2.6: endpoints are returned without user-info or query string, a read failure
returns fixed text (the exception type goes to the server log only), and the embedding check compares against the
memory store's own embedding.json instead of a model name written into this file.
"""

import json
import os
from urllib.parse import urlsplit, urlunsplit

import yaml

from helpers.api import ApiHandler, Request, Response

_PRESETS_PATH = "/a0/usr/plugins/_model_config/presets.yaml"
_MODEL_CONFIG_PATH = "/a0/usr/plugins/_model_config/config.json"
# The store's own record of the embedder it was built with. A preset with another embedder would make A0 re-index the
# whole store the first time a context on it initialises memory (plugins/_memory/helpers/memory.py, the embedding.json
# comparison), so it is never selectable for cycles.
_STORE_EMBEDDING = "/a0/usr/memory/default/embedding.json"
_RETIRED = ("set_preset is retired: it changed A0's global model, which your own chats use too. Set the default model "
            "in Agent Zero's settings. The idle-cycle model is chosen here once the cycle-scoped selector ships.")


class IdleConfig(ApiHandler):
    """POST /api/plugins/_exocortex/idle_config"""

    @classmethod
    def get_methods(cls) -> list[str]:
        return ["POST"]

    @classmethod
    def requires_auth(cls) -> bool:
        return True

    async def process(self, input: dict, request: Request) -> dict | Response:
        action = (input.get("action") or "").strip().lower()
        if action == "get_presets":
            return _get_presets()
        if action == "set_preset":
            return {"error": _RETIRED, "refused": True}
        if action == "set_cycle_preset":
            # The idle-cycle model (step 2): a preset NAME, checked, stored in the plugin's state; a fire applies it
            # through A0's own per-chat override. "" or null = follow the global preset. Never writes A0's selection.
            try:
                return _cycle_helper().write(input.get("preset") or None, by="console")
            except Exception as e:
                print("[IDLE-CONFIG] set_cycle_preset failed: %s" % type(e).__name__, flush=True)
                return {"success": False, "error": "The cycle preset could not be stored."}
        if action == "get_cycle_profiles":
            try:
                return _get_cycle_profiles()
            except Exception as e:
                print("[IDLE-CONFIG] get_cycle_profiles failed: %s: %s" % (type(e).__name__, e), flush=True)
                return {"error": "The cycle profiles could not be read (%s)." % type(e).__name__}
        if action == "set_cycle_profile":
            return _set_cycle_profile(input.get("profile"))
        return {"error": "Unknown action %r. Use 'get_presets', 'set_cycle_preset', 'get_cycle_profiles' or "
                         "'set_cycle_profile'." % action}


# ── cycle profiles (2026-12-10, Opus's cycle-pipeline Phase 2) ─────────────────────────────────────────────────────
# A profile is an explicit sequence of cycle types (helpers/cycle_rotation.py: four built in, config's
# idle_time_engine.cycle_profiles may add or replace). The selection is ONE key, idle_time_engine.cycle_profile, a
# name; the watcher adopts it at the next rotation boundary and never mid-rotation. "" or null clears it: the counter
# rotation returns at the next boundary. Nothing else in config.json is touched (read-merge-write, atomic).
_ROTATION_HELPER = "/a0/usr/plugins/_exocortex/helpers/cycle_rotation.py"
_CONFIG_PATH = "/a0/usr/plugins/_exocortex/config/config.json"
_ENGINE_STATE = "/a0/usr/workdir/workspace/office/engine_state.json"


def _rotation_helper():
    import importlib.util
    spec = importlib.util.spec_from_file_location("_exo_cycle_rotation_cfg", _ROTATION_HELPER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _read_json(path):
    with open(path, "r", encoding="utf-8-sig") as f:
        return json.load(f)


def _get_cycle_profiles() -> dict:
    cr = _rotation_helper()
    cfg = _read_json(_CONFIG_PATH)
    ite = cfg.get("idle_time_engine", {}) or {}
    try:
        state = _read_json(_ENGINE_STATE)
    except Exception:
        state = {}
    # The watcher zeroes both counters on the first poll after an EXPLORE, BEFORE it selects; preview() and the feed do
    # the same. Without it `next` said EXPLORE after every EXPLORE in legacy mode (live endpoint, 2026-12-10 11:42Z).
    st = dict(state)
    if st.get("last_cycle_type") == "EXPLORE":
        st["build_cycle_count"] = 0
        st["consecutive_maintain_count"] = 0
    plan = cr.plan(st, ite)
    out = []
    for name, prof in cr.profiles(ite).items():
        why = cr.validate(prof)
        out.append({"name": name, "builtin": name in cr.BUILTIN_PROFILES and name not in (ite.get("cycle_profiles") or {}),
                    "sequence": prof.get("sequence") if isinstance(prof, dict) else None,
                    "step_budgets": (prof.get("step_budgets") or {}) if isinstance(prof, dict) else {},
                    "usable": why is None, "why": why})
    return {"profiles": out, "selection": ite.get("cycle_profile") or None,
            "in_force": state.get("rotation_profile"), "mode": plan["mode"], "pending": plan.get("pending"),
            "deviation": plan.get("deviation"), "next": plan["type"], "preview": cr.preview(state, ite, 10)}


def _set_cycle_profile(name) -> dict:
    name = (str(name).strip() if name is not None else "") or None
    try:
        cr = _rotation_helper()
        cfg = _read_json(_CONFIG_PATH)
    except Exception as e:
        print("[IDLE-CONFIG] set_cycle_profile: read failed: %s: %s" % (type(e).__name__, e), flush=True)
        return {"success": False, "error": "config.json or the rotation module could not be read; nothing changed."}
    ite = cfg.setdefault("idle_time_engine", {})
    if name is not None:
        prof = cr.profiles(ite).get(name)
        if prof is None:
            return {"success": False, "error": "No profile named %r; nothing changed." % name}
        why = cr.validate(prof)
        if why:
            return {"success": False, "error": "Profile %r is not usable (%s); nothing changed." % (name, why)}
    before = ite.get("cycle_profile") or None
    if name is None:
        ite.pop("cycle_profile", None)
    else:
        ite["cycle_profile"] = name
    try:
        tmp = _CONFIG_PATH + ".tmp-cycle-profile"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2)
        os.replace(tmp, _CONFIG_PATH)
    except Exception as e:
        print("[IDLE-CONFIG] set_cycle_profile: write FAILED: %s: %s" % (type(e).__name__, e), flush=True)
        return {"success": False, "error": "config.json could not be written; nothing changed."}
    print("[IDLE-CONFIG] cycle_profile %s -> %s (applies at the next rotation boundary)" % (before, name), flush=True)
    return {"success": True, "before": before, "selection": name,
            "note": "takes effect at the next rotation boundary (after the current rotation's last slot)"}


_CYCLE_HELPER = "/a0/usr/plugins/_exocortex/helpers/cycle_preset.py"


def _cycle_helper():
    """Loaded by path on every call: one implementation shared with idle_cycle and office_feed, never a stale copy."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("_exo_cycle_preset", _CYCLE_HELPER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _read_presets():
    with open(_PRESETS_PATH, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or []
    return data if isinstance(data, list) else []


def _read_global():
    """(configured name, the name A0 actually resolves). A0 falls back silently when a name does not resolve
    (model_config.get_configured_preset_name), so both are reported and a difference is shown, never hidden."""
    configured = ""
    try:
        with open(_MODEL_CONFIG_PATH, "r", encoding="utf-8-sig") as f:
            configured = (json.load(f) or {}).get("model_preset", "") or ""
    except Exception as e:
        print("[IDLE-CONFIG] global preset read failed: %s" % type(e).__name__, flush=True)
    resolved = ""
    try:
        from plugins._model_config.helpers import model_config as mc
        resolved = mc.get_configured_preset_name() or ""
    except Exception as e:
        print("[IDLE-CONFIG] A0 preset resolver unavailable: %s" % type(e).__name__, flush=True)
    return configured, resolved


def _store_embedding():
    try:
        with open(_STORE_EMBEDDING, "r", encoding="utf-8") as f:
            d = json.load(f) or {}
        return (str(d.get("model_provider") or "").strip().lower(), str(d.get("model_name") or "").strip())
    except Exception:
        return None


def _clean_endpoint(url) -> str:
    """Scheme, host, port and path only: no user-info, query or fragment ever leaves this handler."""
    if not isinstance(url, str) or not url.strip():
        return ""
    try:
        parts = urlsplit(url.strip())
        host = parts.hostname or ""
        if parts.port:
            host = "%s:%d" % (host, parts.port)
        return urlunsplit((parts.scheme, host, parts.path, "", ""))
    except Exception:
        return ""


def _slot(p, key):
    v = p.get(key) if isinstance(p, dict) else None
    return v if isinstance(v, dict) else {}


def _consolidation_ok(utility: dict) -> bool:
    kw = utility.get("kwargs") if isinstance(utility.get("kwargs"), dict) else {}
    extra = kw.get("extra_body") if isinstance(kw.get("extra_body"), dict) else {}
    return kw.get("reasoning_effort") == "none" or extra.get("reasoning_effort") == "none"


def _get_presets() -> dict:
    try:
        presets = _read_presets()
    except Exception as e:
        print("[IDLE-CONFIG] presets.yaml read failed: %s" % type(e).__name__, flush=True)
        return {"error": "The preset list could not be read."}
    configured, resolved = _read_global()
    store = _store_embedding()
    items = []
    for p in presets:
        if not isinstance(p, dict):
            continue
        name = str(p.get("name") or "")
        chat, utility, embed = _slot(p, "chat"), _slot(p, "utility"), _slot(p, "embedding")
        emb = (str(embed.get("provider") or "").strip().lower(), str(embed.get("name") or "").strip())
        embed_ok = store is not None and emb == store
        consol_ok = _consolidation_ok(utility)
        warnings = []
        if store is None:
            warnings.append("memory store embedding unknown")
        elif not embed_ok:
            warnings.append("embedding differs from the memory store (selecting it would re-index her memory)")
        if not consol_ok:
            warnings.append("utility slot lacks reasoning_effort none (consolidation timeouts)")
        items.append({
            "name": name,
            "global": name == (resolved or configured),
            "chat_model": str(chat.get("name") or ""),
            "provider": str(chat.get("provider") or ""),
            "endpoint": _clean_endpoint(chat.get("api_base")),
            "ctx_length": chat.get("ctx_length"),
            "embed_ok": embed_ok,
            "consol_ok": consol_ok,
            "warnings": warnings,
            "selectable": embed_ok,
        })
    try:
        cyc = _cycle_helper()
        cycle = {"selection": cyc.read(), "plan": cyc.plan()}
        for it in items:
            it["cycle"] = (cycle["selection"].get("preset") == it["name"])
    except Exception as e:
        print("[IDLE-CONFIG] cycle preset read failed: %s" % type(e).__name__, flush=True)
        cycle = {"selection": None, "plan": {"action": "unknown", "reason": "the cycle preset could not be read"}}
    return {"presets": items, "cycle": cycle, "global_configured": configured, "global_resolved": resolved,
            "global_falls_back": bool(configured) and bool(resolved) and configured != resolved,
            "store_embedding": "%s/%s" % store if store else None}
