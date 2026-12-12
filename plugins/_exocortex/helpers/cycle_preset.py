"""
cycle_preset.py — the idle-cycle model selection (Office panel, step 2). One place for where it is stored, whether a
name is usable, and how a fire applies it. Loaded BY PATH on every call (idle_cycle, idle_config, office_feed), so an
edit here is live at the next call without a module-cache reload.

Jake, 2026-12-06 (Kestrel's session): "I'd like the office panel to be the place where you set the model for the idle
cycles, I know there is a place inside of agent zero to set the default model so we should try to work with the
existing places for setting the default model rather than making our own path and reinventing the wheel."

So:
  - the selection is a preset NAME from A0's own presets.yaml (never a raw model dict, which A0 would persist into the
    chat file with its keys);
  - a fire applies it through A0's own per-chat override, context.data["chat_model_override"] = {"preset_name": name},
    the mechanism A0's model switcher uses (plugins/_model_config/api/model_presets.py). Nothing writes A0's global
    model selection; the default model stays in A0's settings;
  - no selection stored = cycles follow the global preset, said in so many words wherever it is shown.

Guards, each applied at selection AND again at fire (the file can change between the two; Jake ruled Aporia may edit
operator files herself):
  - the name must exist in presets.yaml and resolve through A0's resolve_preset (A0 falls back to Default silently
    when a name does not resolve);
  - the preset's embedding slot must equal the memory store's own embedding.json. A different embedder makes A0
    re-index her whole store the first time a context on it initialises memory (plugins/_memory/helpers/memory.py,
    the embedding.json comparison).
Nothing here instantiates an agent, a context or a Memory object: names are compared, nothing is resolved by running.
"""

import hashlib
import json
import os
from datetime import datetime, timezone

STATE = "/a0/usr/plugins/_exocortex/state/cycle_preset.json"
LEDGER = "/a0/usr/plugins/_exocortex/state/operator_ledger.jsonl"
PRESETS = "/a0/usr/plugins/_model_config/presets.yaml"
STORE_EMBEDDING = "/a0/usr/memory/default/embedding.json"


def _now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _md5(path):
    try:
        with open(path, "rb") as f:
            return hashlib.md5(f.read()).hexdigest()[:8]
    except OSError:
        return None


def presets() -> list:
    import yaml
    with open(PRESETS, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or []
    return [p for p in data if isinstance(p, dict)] if isinstance(data, list) else []


def store_embedding():
    try:
        with open(STORE_EMBEDDING, "r", encoding="utf-8") as f:
            d = json.load(f) or {}
        return (str(d.get("model_provider") or "").strip().lower(), str(d.get("model_name") or "").strip())
    except Exception:
        return None


def _a0_resolves(name: str):
    """True/False from A0's own resolver; None when the resolver cannot be imported (reported, not assumed)."""
    try:
        from plugins._model_config.helpers import model_config as mc
        return bool(mc.resolve_preset(name))
    except Exception:
        return None


def _global_name():
    """The global preset as A0 resolves it; None if A0's resolver is unavailable (then it cannot be checked)."""
    try:
        from plugins._model_config.helpers import model_config as mc
        return mc.get_configured_preset_name() or None
    except Exception:
        return None


def check(name: str) -> dict:
    """Is this preset usable for idle cycles? Names only; nothing is instantiated."""
    if not isinstance(name, str) or not name.strip():
        return {"ok": False, "reason": "no preset name"}
    name = name.strip()
    try:
        plist = presets()
    except Exception as e:
        return {"ok": False, "reason": "the preset list could not be read (%s)" % type(e).__name__}
    p = next((x for x in plist if str(x.get("name") or "") == name), None)
    if p is None:
        return {"ok": False, "reason": "%r is not in Agent Zero's preset list" % name}
    resolves = _a0_resolves(name)
    if resolves is False:
        return {"ok": False, "reason": "Agent Zero does not resolve %r (it would fall back to Default)" % name}
    chat = p.get("chat") if isinstance(p.get("chat"), dict) else {}
    emb = p.get("embedding") if isinstance(p.get("embedding"), dict) else {}
    store = store_embedding()
    if store is None:
        return {"ok": False, "reason": "the memory store's embedding record could not be read, so the embedder check "
                                       "cannot run"}
    mine = (str(emb.get("provider") or "").strip().lower(), str(emb.get("name") or "").strip())
    if mine != store:
        return {"ok": False, "reason": "%r embeds with %s/%s; her memory store was built with %s/%s, and a cycle on it "
                                       "would re-index the whole store" % (name, mine[0], mine[1], store[0], store[1])}
    return {"ok": True, "reason": "", "chat_model": str(chat.get("name") or ""), "provider": str(chat.get("provider") or ""),
            "resolver": "a0" if resolves else "unavailable (name found in presets.yaml)"}


def read() -> dict:
    """The stored selection. {"preset": None} when nothing is stored: cycles follow the global preset."""
    try:
        with open(STATE, "r", encoding="utf-8-sig") as f:
            d = json.load(f) or {}
    except FileNotFoundError:
        return {"preset": None, "md5": None}
    except Exception as e:
        return {"preset": None, "md5": _md5(STATE), "error": "unreadable (%s)" % type(e).__name__}
    name = d.get("preset")
    return {"preset": name.strip() if isinstance(name, str) and name.strip() else None,
            "set_at": d.get("set_at"), "by": d.get("by"), "md5": _md5(STATE)}


def last_ledger_md5():
    """md5 the console recorded after its last write; a different file md5 means it changed outside the console."""
    last = None
    try:
        with open(LEDGER, "r", encoding="utf-8") as f:
            for line in f:
                try:
                    r = json.loads(line)
                except ValueError:
                    continue
                if r.get("file") == "cycle_preset.json":
                    last = r.get("md5_after")
    except FileNotFoundError:
        return None
    return last


def write(name, by: str = "console") -> dict:
    """Store a selection (a checked preset name) or clear it (name None/"" -> follow the global preset)."""
    name = name.strip() if isinstance(name, str) else None
    if name:
        c = check(name)
        if not c["ok"]:
            return {"success": False, "error": c["reason"]}
    before = read().get("preset")
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    body = {"preset": name or None, "set_at": _now(), "by": by}
    tmp = STATE + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(body, f, indent=2)
    os.replace(tmp, STATE)
    md5 = _md5(STATE)
    with open(LEDGER, "a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps({"at": body["set_at"], "by": by, "file": "cycle_preset.json", "action": "set" if name else "clear",
                            "before": before, "after": name or None, "md5_after": md5}) + "\n")
    return {"success": True, "preset": name or None, "before": before, "md5": md5}


def plan() -> dict:
    """What the next fire will do, without doing it: follow the global preset, apply a valid selection, or refuse."""
    sel = read()
    if sel.get("error"):
        return {"action": "refuse", "preset": None, "reason": "cycle_preset.json is " + sel["error"]}
    if not sel.get("preset"):
        # Following the global preset is still OUR unattended cycle, so the same embedder guard applies to it
        # (Fable's build review §11): a global preset that would re-index her memory refuses the cycle, while
        # Jake's own chats on it remain A0's business.
        g = _global_name()
        if g:
            c = check(g)
            if not c["ok"]:
                return {"action": "refuse", "preset": g, "reason": "cycles follow the global preset, and it cannot be "
                                                                   "used for them: " + c["reason"]}
        return {"action": "follow_global", "preset": None, "reason": "no cycle preset is set; cycles follow the global preset"}
    c = check(sel["preset"])
    if not c["ok"]:
        return {"action": "refuse", "preset": sel["preset"], "reason": c["reason"]}
    return {"action": "apply", "preset": sel["preset"], "chat_model": c.get("chat_model"), "provider": c.get("provider"),
            "reason": ""}


def apply(context, p=None) -> dict:
    """Apply a plan to a just-created cycle context, BEFORE communicate(). Only a preset name is ever stored."""
    p = p or plan()
    if p["action"] == "apply":
        context.set_data("chat_model_override", {"preset_name": p["preset"]})
    return p
