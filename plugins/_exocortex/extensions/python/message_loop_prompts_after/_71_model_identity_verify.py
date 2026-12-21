"""Report the model that is ACTUALLY serving, not the one the preset names.

Jake, 2026-09-03: "Ideally the agent will report and understand what model is actually
being served rather than a hard coded value."

WHY THIS EXISTS. A0 core's `_70_include_agent_info.py` renders `LLM:` from
`get_chat_model_config(agent)` — the preset. The preset is a REQUEST, not a fact:

  * llama.cpp ignores the request's `model` field entirely and serves whatever is loaded,
    so a preset can name one model while the server runs another and generation still
    works. Measured 2026-08-22; it silently mis-resolved a model profile for weeks.
  * On 2026-08-22 agent-zero-v2's preset named `ornith-1.0-35b` while :1235 served
    `qwen3.8-27b`. Seven behavioural profile sections differed. Nothing errored.
  * On 2026-09-02 Aporia's agent_info said `lm_studio/ornith-1.5-35b-a3b` and she had no
    way to check it, so she asserted a different "true profile" that exists nowhere on
    the box. An unverifiable claim in an injected block invites exactly that.

A MODEL NAME IS AN ADDRESS (Aporia, cycle 1502, 2026-12-20). `family:quant` (Unsloth) or
`family@quant` (LM Studio) names a file that can fail to resolve, not a grade. So identity is
compared as two fields: the family must match; the quant must match only when BOTH sides name
one. Before 2026-12-21 this compared whole strings and logged a false MISMATCH whenever LM
Studio appended its quant (`inkling-2-mini-uncensored` vs `...@q4_k`, 31 lines on 12-02).

WHAT IT DOES NOT DO. It does not guess. Being LISTED by a server is not evidence of
serving: LM Studio's /v1/models returns ~100 ids while one model is loaded. The only
evidence is a load-state field, read from the server the preset addresses. When it cannot
determine the served model it says `unverified`, and it never restates the preset name as if
it were confirmed. An instrument whose null case is indistinguishable from health is worse
than no instrument — and for that reason every non-verified state is now LOGGED (rate-
limited). Until 2026-12-21 the unverified path logged nothing, and this extension was dark
for Aporia from her move to Unsloth (by 12-16) with no trace in `docker logs`.

SOURCES (the server at the preset's api_base, minus /v1), tried in order:
  1. LM Studio  GET /api/v0/models -> rows carry `state`; `state == "loaded"` (embedders
     excluded) is ground truth. Answers 404 on non-LM-Studio servers, which moves us on.
  2. Unsloth Studio  GET /api/inference/status -> `serving` (list) + `serving_quants` /
     `gguf_variant` + `context_length`. Needs the provider's API key (401 without).
     Measured 2026-12-21 from agent-zero-v2 against :8888: serving ["Qwen4-35B-A3B-GGUF"],
     serving_quants ["UD-Q4_K_XL"], context_length 192000, 0.06 s.
  Nothing else, yet. The completion response's `model` echo is still unmeasured.

WHAT IT CAN LOAD, on a non-verified result only (diagnostic, never a state report): the same
server's catalogue, filtered to the configured family. LM Studio: the /api/v0 rows already in
hand (no extra call). Unsloth: GET /v1/models (rows: id, loaded, quant), measured 117 rows,
2.7 s cold then 0.04 s — so it is cached for 5 minutes and never read on the verified path.
A catalogue read from a DIFFERENT server answers the wrong question: on 12-21 LM Studio held
qwen4-35b-a3b@q4_k_xl while Unsloth reported that quant as not downloaded.

THE KEY. Unsloth needs the provider's key. It is read through A0's own lookup
(`models.get_api_key_raw(provider)`, first entry if comma-separated, so A0's round-robin
counter is not advanced) and sent ONLY to the preset's own api_base, where A0 already sends
it on every model call. It is never logged and never placed in the prompt. Jake, 2026-12-21:
the keys are for local models not served on any network.

Runs at `message_loop_prompts_after`, numbered after core's `_70`, and only ever APPENDS
to the block `_70` already built. Reads `extras_temporary["agent_info"]`; if that key is
absent it does nothing rather than inventing a block of its own. The HTTP reads run in a
worker thread so a slow server never blocks A0's event loop.
"""

import asyncio
import json
import time
import urllib.error
import urllib.request

from helpers.extension import Extension
from agent import LoopData

_TAG = "[MODEL-ID-71]"
_VERSION = "address-resolution 2026-12-21"

# module-level caches: the loaded model changes on the order of days, not turns
_CACHE: dict = {"at": 0.0, "served": None, "source": "", "base": "", "ctx": 0}
_TTL_SECONDS = 120.0
_TIMEOUT_SECONDS = 3.0

# the catalogue: read only on a non-verified result; Unsloth's is 2.7 s cold (12-21)
_AVAIL_CACHE: dict = {"at": 0.0, "base": "", "family": "", "items": None}
_AVAIL_TTL_SECONDS = 300.0
_CATALOG_TIMEOUT_SECONDS = 6.0
_AVAIL_MAX_ITEMS = 8

# logging: every state change; a non-verified state repeats at most every 30 minutes
_LOG_STATE: dict = {"key": None, "at": 0.0, "announced": False}
_LOG_REPEAT_SECONDS = 1800.0

_EMBED_TYPES = ("embeddings", "embedding")


# ---------- pure helpers (no I/O; tested offline) ----------

def split_address(name: str) -> tuple[str, str]:
    """Split a model address into (family, quant), both lower-cased.

    'Qwen4-35B-A3B-GGUF:UD-Q4_K_XL'   -> ('qwen4-35b-a3b-gguf', 'ud-q4_k_xl')
    'inkling-2-mini-uncensored@q4_k'  -> ('inkling-2-mini-uncensored', 'q4_k')
    'unsloth/Qwen4-35B-A3B-GGUF'      -> ('qwen4-35b-a3b-gguf', '')
    The family is the last path segment, so an org prefix on one side does not break a match.
    """
    s = str(name or "").strip()
    quant = ""
    for sep in (":", "@"):
        if sep in s:
            s, _, quant = s.rpartition(sep)
            break
    family = s.rsplit("/", 1)[-1].strip().lower()
    return family, quant.strip().lower()


def family_label(name: str) -> str:
    """The configured family as written (case kept), for display."""
    s = str(name or "").strip()
    for sep in (":", "@"):
        if sep in s:
            s = s.rpartition(sep)[0]
            break
    return s.rsplit("/", 1)[-1].strip()


def compare_addresses(configured: str, served: str) -> str:
    """'match' or 'mismatch'. Family must match; quant only when BOTH sides name one."""
    if not configured:
        return "match"
    cf, cq = split_address(configured)
    sf, sq = split_address(served)
    if cf != sf:
        return "mismatch"
    if cq and sq and cq != sq:
        return "mismatch"
    return "match"


def parse_lmstudio_rows(rows: list) -> tuple[str | None, str, int]:
    """LM Studio /api/v0/models rows -> (served_id, source, loaded_ctx)."""
    loaded = [
        r
        for r in rows
        if isinstance(r, dict)
        and str(r.get("state", "")).lower() == "loaded"
        and str(r.get("type", "")).lower() not in _EMBED_TYPES
    ]
    if len(loaded) == 1:
        row = loaded[0]
        try:
            ctx = int(row.get("loaded_context_length") or 0)
        except (TypeError, ValueError):
            ctx = 0
        return str(row.get("id")), "lm_studio /api/v0/models state=loaded", ctx
    if not loaded:
        return None, "lm_studio reports no chat model loaded", 0
    ids = ", ".join(str(r.get("id")) for r in loaded[:4])
    return None, f"lm_studio reports {len(loaded)} chat models loaded, cannot attribute: {ids}", 0


def parse_unsloth_status(status: dict) -> tuple[str | None, str, int]:
    """Unsloth Studio /api/inference/status -> (served 'family:quant', source, ctx)."""
    serving = status.get("serving")
    if not isinstance(serving, list):
        serving = status.get("loaded")
    if not isinstance(serving, list):
        return None, "unsloth status has no serving list", 0
    serving = [str(x) for x in serving if x]
    if len(serving) == 1:
        quants = status.get("serving_quants")
        if isinstance(quants, list) and len(quants) == 1 and quants[0]:
            quant = str(quants[0])
        else:
            quant = str(status.get("gguf_variant") or "")
        served = f"{serving[0]}:{quant}" if quant else serving[0]
        try:
            ctx = int(status.get("context_length") or 0)
        except (TypeError, ValueError):
            ctx = 0
        return served, "unsloth studio /api/inference/status serving", ctx
    if not serving:
        return None, "unsloth reports no model serving", 0
    return None, f"unsloth reports {len(serving)} models serving, cannot attribute: {', '.join(serving[:4])}", 0


def catalogue_items(rows: list, configured: str, backend: str, loaded_quant: str = "") -> list[str]:
    """Rows of the addressed server's catalogue whose family matches the configured one,
    rendered as 'id (quant, state)'. Never treated as a state report. Unsloth's loaded row
    carries no `quant` (measured 12-21); `loaded_quant` (from the status reading) fills it."""
    family, _ = split_address(configured)
    if not family or not isinstance(rows, list):
        return []
    items = []
    for r in rows:
        if not isinstance(r, dict):
            continue
        if str(r.get("type", "")).lower() in _EMBED_TYPES:
            continue
        rid = str(r.get("id", ""))
        if split_address(rid)[0] != family:
            continue
        if backend == "lmstudio":
            quant = str(r.get("quantization") or "").strip()
            state = str(r.get("state") or "").strip()
        else:
            quant = str(r.get("quant") or "").strip()
            if not quant and r.get("loaded"):
                quant = loaded_quant
            state = "loaded" if r.get("loaded") else "not loaded"
        detail = ", ".join(x for x in (quant, state) if x)
        items.append(f"{rid} ({detail})" if detail else rid)
    return items


def render_items(items: list[str]) -> str:
    shown = items[:_AVAIL_MAX_ITEMS]
    extra = len(items) - len(shown)
    return ", ".join(shown) + (f" and {extra} more" if extra > 0 else "")


# ---------- I/O ----------

def _base_of(api_base: str) -> str:
    base = api_base.rstrip("/")
    return base[:-3] if base.endswith("/v1") else base


def _get_json(url: str, key: str, timeout: float):
    headers = {"Authorization": f"Bearer {key}"} if key else {}
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read())


class ModelIdentityVerify(Extension):

    def log(self, msg: str) -> None:
        print(f"{_TAG} {msg}", flush=True)

    # ---------- config ----------

    def _cfg(self) -> dict:
        """Explicit defaults. Absent section -> defaults, never a crash."""
        default = {"enabled": True, "ttl_seconds": _TTL_SECONDS, "warn_on_mismatch": True}
        try:
            with open(
                "/a0/usr/plugins/_exocortex/config/config.json", encoding="utf-8"
            ) as fh:
                section = (json.load(fh) or {}).get("model_identity", {})
            if isinstance(section, dict):
                default.update({k: v for k, v in section.items() if k in default})
        except Exception:
            pass
        return default

    @staticmethod
    def _provider_key(provider: str) -> str:
        """The provider's key via A0's own lookup. First entry of a comma list, so A0's
        round-robin counter is untouched. Never logged."""
        if not provider:
            return ""
        try:
            from models import get_api_key_raw

            raw = str(get_api_key_raw(provider) or "")
        except Exception:
            return ""
        key = raw.split(",")[0].strip()
        return "" if key in ("", "None") else key

    # ---------- the probes (blocking; called in a worker thread) ----------

    def _probe_loaded(self, api_base: str, key: str):
        """Return (served, source, loaded_ctx, backend, rows). served is None if unknown.
        backend is 'lmstudio', 'unsloth' or '' (no load-state source answered)."""
        base = _base_of(api_base)
        try:
            payload = _get_json(f"{base}/api/v0/models", key, _TIMEOUT_SECONDS)
            rows = payload.get("data") if isinstance(payload, dict) else payload
            if not isinstance(rows, list):
                return None, "lm_studio: unexpected payload shape", 0, "", None
            served, source, ctx = parse_lmstudio_rows(rows)
            return served, source, ctx, "lmstudio", rows
        except urllib.error.HTTPError as exc:
            lm_note = f"lm_studio /api/v0: HTTP {exc.code}"
        except Exception as exc:
            # the server did not answer at all; a second probe would only wait again
            return None, f"endpoint unreachable ({type(exc).__name__})", 0, "", None

        try:
            status = _get_json(f"{base}/api/inference/status", key, _TIMEOUT_SECONDS)
            if not isinstance(status, dict):
                return None, f"{lm_note}; unsloth status: unexpected shape", 0, "", None
            served, source, ctx = parse_unsloth_status(status)
            return served, source, ctx, "unsloth", None
        except urllib.error.HTTPError as exc:
            hint = " (no key sent)" if exc.code == 401 and not key else ""
            return None, (
                f"no load-state endpoint: {lm_note}; unsloth status: HTTP {exc.code}{hint}"
            ), 0, "", None
        except Exception as exc:
            return None, f"{lm_note}; unsloth status: {type(exc).__name__}", 0, "", None

    def _served(self, api_base: str, key: str, ttl: float):
        now = time.time()
        if (
            _CACHE["served"] is not None
            and _CACHE["base"] == api_base
            and (now - _CACHE["at"]) < ttl
        ):
            return (_CACHE["served"], _CACHE["source"] + " (cached)", _CACHE.get("ctx", 0),
                    _CACHE.get("backend", ""), None)
        served, source, ctx, backend, rows = self._probe_loaded(api_base, key)
        _CACHE.update({"at": now, "served": served, "source": source, "base": api_base,
                       "ctx": ctx, "backend": backend})
        return served, source, ctx, backend, rows

    def _available(self, api_base: str, key: str, configured: str, backend: str,
                   rows, served: str | None = None) -> list[str] | None:
        """Catalogue entries for the configured family on the SAME server. None means the
        catalogue could not be read (distinct from [] = read, nothing under that family)."""
        if backend == "lmstudio":
            return catalogue_items(rows, configured, "lmstudio") if isinstance(rows, list) else None
        if backend != "unsloth":
            return None
        family = split_address(configured)[0]
        now = time.time()
        if (
            _AVAIL_CACHE["base"] == api_base
            and _AVAIL_CACHE["family"] == family
            and (now - _AVAIL_CACHE["at"]) < _AVAIL_TTL_SECONDS
        ):
            return _AVAIL_CACHE["items"]
        try:
            payload = _get_json(f"{_base_of(api_base)}/v1/models", key, _CATALOG_TIMEOUT_SECONDS)
            cat_rows = payload.get("data") if isinstance(payload, dict) else payload
            loaded_quant = served.rpartition(":")[2] if served and ":" in served else ""
            items = (catalogue_items(cat_rows, configured, "unsloth", loaded_quant)
                     if isinstance(cat_rows, list) else None)
        except Exception:
            items = None
        _AVAIL_CACHE.update({"at": now, "base": api_base, "family": family, "items": items})
        return items

    def _resolve(self, configured: str, api_base: str, key: str, ttl: float):
        """Everything blocking, in one call for the worker thread."""
        served, source, ctx, backend, rows = self._served(api_base, key, ttl)
        verdict = None if served is None else compare_addresses(configured, served)
        avail = None
        if verdict != "match":
            if rows is None and backend == "lmstudio":
                # cached success turned into a mismatch: re-read for the catalogue
                _, _, _, backend, rows = self._probe_loaded(api_base, key)
            avail = self._available(api_base, key, configured, backend, rows, served)
        return served, source, ctx, verdict, avail

    # ---------- logging ----------

    def _log_state(self, key: str, verified: bool, msg: str) -> None:
        now = time.time()
        changed = key != _LOG_STATE["key"]
        repeat = (not verified) and (now - _LOG_STATE["at"]) >= _LOG_REPEAT_SECONDS
        if changed or repeat:
            self.log(msg)
            _LOG_STATE.update({"key": key, "at": now})

    # ---------- hook ----------

    async def execute(self, loop_data: LoopData = LoopData(), **kwargs):
        try:
            if not self.agent:
                return
            cfg = self._cfg()
            if not cfg.get("enabled", True):
                return
            if not _LOG_STATE["announced"]:
                _LOG_STATE["announced"] = True
                self.log(f"loaded ({_VERSION})")

            block = (loop_data.extras_temporary or {}).get("agent_info")
            if not block:
                return  # core _70 did not run; inventing our own block is not our job

            from plugins._model_config.helpers.model_config import get_chat_model_config

            chat_cfg = get_chat_model_config(self.agent) or {}
            configured = str(chat_cfg.get("name", "") or "")
            api_base = str(chat_cfg.get("api_base", "") or "")
            provider = str(chat_cfg.get("provider", "") or "")
            try:
                cfg_ctx = int(chat_cfg.get("ctx_length") or 0)
            except (TypeError, ValueError):
                cfg_ctx = 0

            if not api_base:
                # cloud/None base: no load-state notion. Say so rather than implying one.
                line = (
                    "Served model: unverified (no local endpoint to query; "
                    f"'{configured}' above is the CONFIGURED name, which is a request, "
                    "not a confirmation)"
                )
                loop_data.extras_temporary["agent_info"] = block.rstrip() + "\n" + line
                return

            key = self._provider_key(provider)
            served, source, ctx, verdict, avail = await asyncio.to_thread(
                self._resolve, configured, api_base, key,
                float(cfg.get("ttl_seconds", _TTL_SECONDS)),
            )

            # State the fact; do not instruct. Advisory guidance in an injected block is
            # the pattern this project measured at 302 surfacings / 300 recurrences with
            # no learning trend (advisory_scaffolding_negative_result_20260811). The
            # useful content here is the MEASUREMENT and, when they disagree, the
            # disagreement. What the agent does with it is the agent's business.
            fam = family_label(configured)
            if avail is None:
                avail_note = ""
            elif avail:
                avail_note = f"; this server's catalogue lists '{fam}' as: {render_items(avail)}"
            else:
                avail_note = f"; this server's catalogue lists nothing under '{fam}'"

            ctx_note = f", loaded context {ctx:,}" if ctx else ""
            ctx_differs = bool(ctx and cfg_ctx and ctx != cfg_ctx)
            if ctx_differs:
                ctx_note += f" [CONTEXT MISMATCH - preset ctx_length is {cfg_ctx:,}]"

            if served is None:
                line = (
                    f"Served model: unverified ({source}); 'LLM' above is the configured "
                    "name, which is a request to the endpoint rather than a reading of it"
                    + avail_note
                )
                self._log_state(
                    f"none|{source.replace(' (cached)', '')}", False,
                    f"NO_SERVED configured={configured!r} source={source!r} available={avail!r}",
                )
            elif verdict == "mismatch":
                line = (
                    f"Served model: {served}  [MISMATCH - configured name is "
                    f"'{configured}'] via {source}{ctx_note}; profiles keyed on the "
                    "configured name are resolving for a different model than the one "
                    "answering" + avail_note
                )
                if cfg.get("warn_on_mismatch", True):
                    self._log_state(
                        f"mismatch|{served}", False,
                        f"MISMATCH configured={configured!r} served={served!r} available={avail!r}",
                    )
            else:
                line = f"Served model: {served} (verified via {source}{ctx_note})"
                self._log_state(
                    f"ok|{served}|{ctx}|{cfg_ctx}", not ctx_differs,
                    f"VERIFIED configured={configured!r} served={served!r} ctx={ctx} preset_ctx={cfg_ctx}",
                )

            loop_data.extras_temporary["agent_info"] = block.rstrip() + "\n" + line

        except Exception as exc:
            # never break the turn over an informational line
            self.log(f"skipped: {type(exc).__name__}: {exc}")
            return
