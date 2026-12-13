"""
Idle Config API Handler
=======================
Route (auto-registered): POST /api/plugins/_exocortex/idle_config

Actions:
  get_presets  — available model presets with compatibility verdicts
  set_preset   — change the active model preset (global — all chats)

The preset write targets _model_config/config.json directly. This is the global
path (changes all chats). The design spec calls for idle-cycle-scoped presets via
context.data["chat_model_override"], but that requires Kestrel to wire the
override chain. This handler is the interim console surface.

Author: Opus, December 6, 2026 (design-notes/2026-12-06-office-panel-revamp.md §CONFIG)
"""

import json
import os

import yaml

from helpers.api import ApiHandler, Request, Response

_PRESETS_PATH = "/a0/usr/plugins/_model_config/presets.yaml"
_MODEL_CONFIG_PATH = "/a0/usr/plugins/_model_config/config.json"
_KNOWN_EMBED = "text-embedding-nomic-embed-text-v1.5"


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
        elif action == "set_preset":
            preset = (input.get("preset") or "").strip()
            if not preset:
                return {"error": "preset name required"}
            return _set_preset(preset)
        else:
            return {"error": "Unknown action %r. Use 'get_presets' or 'set_preset'." % action}


def _read_presets():
    with open(_PRESETS_PATH, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or []


def _read_current():
    try:
        with open(_MODEL_CONFIG_PATH, "r", encoding="utf-8") as f:
            return json.load(f).get("model_preset", "")
    except Exception:
        return ""


def _get_presets() -> dict:
    try:
        presets = _read_presets()
    except Exception as e:
        return {"error": "Cannot read presets.yaml: %s" % e}

    current = _read_current()
    items = []
    for p in presets:
        name = p.get("name", "")
        chat = p.get("chat", {})
        utility = p.get("utility", {})
        embed = p.get("embedding", {})

        embed_ok = embed.get("name", "") == _KNOWN_EMBED
        util_kw = utility.get("kwargs", {})
        util_extra = util_kw.get("extra_body", {})
        consol_ok = (
            util_kw.get("reasoning_effort") == "none"
            or util_extra.get("reasoning_effort") == "none"
        )

        warnings = []
        if not embed_ok:
            warnings.append("embedding mismatch")
        if not consol_ok:
            warnings.append("consolidation risk")

        items.append({
            "name": name,
            "active": name == current,
            "chat_model": chat.get("name", ""),
            "provider": chat.get("provider", ""),
            "api_base": chat.get("api_base", ""),
            "ctx_length": chat.get("ctx_length"),
            "embed_ok": embed_ok,
            "consol_ok": consol_ok,
            "warnings": warnings,
            "selectable": embed_ok,
        })

    return {"presets": items, "current": current}


def _set_preset(name: str) -> dict:
    try:
        presets = _read_presets()
    except Exception as e:
        return {"error": "Cannot read presets.yaml: %s" % e}

    names = [p.get("name", "") for p in presets]
    if name not in names:
        return {"error": "Preset %r not found. Available: %s" % (name, names)}

    for p in presets:
        if p.get("name") == name:
            embed = p.get("embedding", {})
            if embed.get("name", "") != _KNOWN_EMBED:
                return {"error": "Preset %r uses a different embedding model" % name}
            break

    try:
        cfg = {}
        if os.path.exists(_MODEL_CONFIG_PATH):
            with open(_MODEL_CONFIG_PATH, "r", encoding="utf-8") as f:
                cfg = json.load(f)
        old = cfg.get("model_preset", "")
        cfg["model_preset"] = name
        tmp = _MODEL_CONFIG_PATH + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2)
        os.replace(tmp, _MODEL_CONFIG_PATH)
        return {"success": True, "old": old, "new": name, "scope": "global"}
    except Exception as e:
        return {"success": False, "error": "Write failed: %s" % e}
