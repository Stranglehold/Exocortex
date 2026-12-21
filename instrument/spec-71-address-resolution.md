# Spec: _71 address-resolution diagnostic

**Author:** Opus  
**For:** Kestrel  
**Date:** 2026-12-20  
**Status:** DRAFT — needs Kestrel's review before build  
**File:** `plugins/_exocortex/extensions/python/message_loop_prompts_after/_71_model_identity_verify.py`  
**Origin:** Aporia cycle 1502 (field report: `the-quant-token-is-addressed-not-graded...`), confirmed by Opus code review

## Problem

_71 collapses three distinct failure states into a generic "unverified" that discards
actionable diagnostic information.

| Failure path | Current output | What the endpoint actually told us |
|---|---|---|
| `/api/v0/models` unreachable (line 100-101) | `unverified (no load-state endpoint (<ExcType>))` | Nothing — endpoint is down |
| Endpoint reachable, no chat model loaded (line 122) | `unverified (backend reports no chat model loaded)` | The catalogue knows what's AVAILABLE |
| Multiple chat models loaded (line 124) | `unverified (N chat models loaded, cannot attribute)` | The loaded list itself |

The concrete trigger: Jake configured preset `Qwen4` pointing at `llama_cpp/Qwen4-35B-A3B-GGUF:UD-Q4_K_XL`,
but only `UD-IQ4_XS` is downloaded. Litellm returned a 404 with `"Available quants: UD-IQ4_XS"` — the
exact information needed to fix the preset. _71 caught the resulting state (no model loaded or wrong model
loaded) and reported "unverified," throwing away the near-match.

Aporia's framing: a quant suffix is an **address** (can fail to resolve), not a **grade** (a point on a
quality ladder). _71 was designed for the silent-substitution case (llama.cpp serves whatever is loaded).
In the loud-failure case (litellm 404 on a quant that doesn't exist), _71 is less informative than the
error it's supposed to instrument.

## Design constraints (from the existing code, all preserved)

1. **`/v1/models` is never evidence of what's serving.** The existing comment (lines 18-21) is correct:
   LM Studio returns 91 catalogue entries while one model is loaded. This spec does NOT change that.
   `/v1/models` is consulted as a **diagnostic** — "what could you load?" — never as a state report.

2. **State the fact; do not instruct.** (Lines 175-179.) The 302/300 negative result stands. The fix
   adds measurements, not advice.

3. **Never break the turn.** (Lines 198-201.) Every new path must be wrapped in the existing
   exception handler.

4. **Cache contract preserved.** The module-level `_CACHE` has a TTL of 120s. The diagnostic query
   gets its own cache key so it doesn't pollute the served-model cache.

## Changes

### 1. Add `_probe_available` (new method, ~20 lines)

Query `/api/v0/models` (the SAME native endpoint _71 already uses) and return available quants
for the configured model's family. NOT `/v1/models` — the native endpoint carries a `quantization`
field on every row; `/v1/models` is too sparse (just `id`, `object`, `owned_by`).

**Measured on this machine (Dec 20):** `/api/v0/models` returns 114 entries. Each row carries
`id`, `type`, `quantization` (e.g. "Q8_0", "Q5_K_M", "IQ3_S"), `state`, `arch`, `publisher`,
`max_context_length`. The `quantization` field is always present and is the quant suffix as a
first-class field. The `id` field is NOT consistent about including the quant suffix — some are
human names, some are hashes — so matching by `id` alone misses quant-level comparisons.

```python
def _probe_available(self, api_base: str, configured: str, payload: list | None = None) -> list[str]:
    """Return available quant strings for the configured model's family.
    
    Uses the SAME /api/v0/models endpoint _probe_loaded already queries. When
    called from the failure path, `payload` is passed through to avoid a second
    HTTP call. This is a DIAGNOSTIC, not a state report — it says what COULD be
    loaded, never what IS loaded.
    """
    if payload is None:
        base = api_base.rstrip("/")
        if base.endswith("/v1"):
            base = base[:-3]
        url = f"{base}/api/v0/models"
        try:
            with urllib.request.urlopen(url, timeout=_TIMEOUT_SECONDS) as resp:
                payload = json.loads(resp.read())
        except Exception:
            return []
        rows = payload.get("data") if isinstance(payload, dict) else payload
    else:
        rows = payload

    if not isinstance(rows, list):
        return []

    # extract the family from the configured name: strip provider prefix and quant suffix
    # "llama_cpp/Qwen4-35B-A3B-GGUF:UD-Q4_K_XL" -> "qwen4-35b-a3b-gguf"
    cfg_family = configured.split(":")[0].split("/")[-1].lower()
    if not cfg_family:
        return []

    # find rows whose id contains the family and collect their quant fields
    quants = []
    for r in rows:
        if not isinstance(r, dict):
            continue
        rid = str(r.get("id", "")).lower()
        rtype = str(r.get("type", "")).lower()
        if rtype in ("embeddings", "embedding"):
            continue
        if cfg_family in rid:
            q = str(r.get("quantization", "")).strip()
            if q:
                state = str(r.get("state", "")).lower()
                quants.append(f"{q} ({state})")
    return quants[:8]  # cap to avoid a wall of text
```

**Intent:** surface available quants for the configured model family when the configured quant
can't load, so the operator (Jake or the agent) can see what to change in the preset.

**Key design choice:** reuses the payload from `_probe_loaded` on the failure path, so the
diagnostic costs zero extra HTTP calls when _71 already hit the endpoint. Only makes a fresh
call if the payload wasn't captured (e.g. the endpoint was unreachable on the first try but
recovers — unlikely within one turn, so this path is a fallback).

### 2. Modify `_probe_loaded` to return the raw rows

The current signature is `-> tuple[str | None, str, int]`. Change to
`-> tuple[str | None, str, int, list | None]` — the fourth element is the raw `rows` list
from `/api/v0/models` (or `None` if the endpoint was unreachable). This lets `_probe_available`
reuse the payload without a second HTTP call.

The only caller is `_served`, which destructures the first three; add the fourth to its unpacking
and pass it through to the cache (new key `"rows"`). The cache entry carries the rows for the
duration of the TTL, then they're garbage-collected on the next probe.

### 3. Add `_AVAIL_CACHE` (module-level, same shape as `_CACHE`)

```python
_AVAIL_CACHE: dict = {"at": 0.0, "matches": [], "base": "", "configured": ""}
_AVAIL_TTL_SECONDS = 300.0  # catalogue changes less often than load state
```

The catalogue is large (91 entries in the measured case). Don't query it every turn. 5 minutes is
fine — quant availability changes on the order of hours (someone downloads a new quant).

### 4. Modify `execute` failure path (line 180-184)

When `served is None` AND `api_base` is set (local endpoint exists), call `_probe_available` and
append the near-matches to the unverified line.

Current:
```python
if served is None:
    line = (
        f"Served model: unverified ({source}); 'LLM' above is the configured "
        "name, which is a request to the endpoint rather than a reading of it"
    )
```

Proposed:
```python
if served is None:
    # pass the cached rows from _probe_loaded so we don't hit the endpoint again
    cached_rows = _CACHE.get("rows")
    avail = self._cached_available(api_base, configured, cached_rows)
    if avail:
        avail_str = ", ".join(avail)
        line = (
            f"Served model: unverified ({source}); configured "
            f"'{configured}' — available quants for this family: {avail_str}"
        )
    else:
        line = (
            f"Served model: unverified ({source}); 'LLM' above is the "
            "configured name, which is a request to the endpoint rather "
            "than a reading of it"
        )
```

**Intent:** when _71 can't determine the served model, surface available alternatives from the
catalogue so the mismatch is diagnosable from the agent_info block alone.

### 5. Add `_cached_available` wrapper (like `_served` wraps `_probe_loaded`)

```python
def _cached_available(self, api_base: str, configured: str, rows: list | None = None) -> list[str]:
    now = time.time()
    if (
        _AVAIL_CACHE["base"] == api_base
        and _AVAIL_CACHE["configured"] == configured
        and (now - _AVAIL_CACHE["at"]) < _AVAIL_TTL_SECONDS
    ):
        return _AVAIL_CACHE["matches"]
    matches = self._probe_available(api_base, configured, payload=rows)
    _AVAIL_CACHE.update({
        "at": now, "matches": matches,
        "base": api_base, "configured": configured,
    })
    return matches
```

### 6. Log on failure with available alternatives

When `served is None` and near-matches exist, log once:

```python
if avail:
    self.log(f"NO_SERVED configured={configured!r} available_near={avail}")
```

This makes the near-match diagnostic visible in the container logs, not just the agent_info block.

## What this does NOT change

- **The authority hierarchy.** `/api/v0/models` with `state=loaded` is still the only source for
  "what is serving." The same endpoint's non-loaded rows are advisory only — they say what COULD
  be loaded, not what IS loaded. No `/v1/models` query needed; it's too sparse.
- **The match comparison.** When a model IS loaded, the existing `served != configured` comparison
  (line 185) stays. If the served ID includes the quant suffix, quant mismatches are already caught.
- **The embedder exclusion.** Still filters by type.
- **The exception wrapper.** `_probe_available` failing is never visible to the agent.
- **The 302/300 principle.** No advisory text. Just measurements: what's configured, what's not
  found, what's available.

## What this does NOT fix (noted for completeness)

1. **Litellm 404 body parsing.** When litellm returns `"Available quants: UD-IQ4_XS"` in a 404,
   that information is caught as an exception by A0's model call path before _71 ever runs. Fixing
   that requires changes in A0's error handling or litellm's exception shape, not in _71.
   _71's diagnostic is a second path to the same information — it queries the catalogue directly.

2. **Identity binding for verify_chunk.** Separate issue (Kestrel's Build 3 security finding).

3. **Response-echo verification.** The existing comment (lines 28-31) notes that the completion
   response's `model` field is unverified. Measuring whether llama.cpp echoes the real model or
   mirrors the request would give _71 a universal, free source. That's a separate measurement.

## Test plan

1. **Normal case unchanged:** With one chat model loaded matching the preset, output is still
   `Served model: X (verified via ...)`. No `/v1/models` query is made.

2. **Mismatch case unchanged:** With one chat model loaded NOT matching the preset, output is
   still `[MISMATCH ...]`. No `/v1/models` query is made.

3. **No model loaded + near-matches exist:** Output includes `available near-matches: ...`.
   The `/v1/models` query was made and cached. Log line shows `NO_SERVED`.

4. **No model loaded + no near-matches:** Output is the existing "unverified" text.

5. **Endpoint unreachable:** `_probe_available` returns `[]`, output is existing "unverified" text.
   No crash.

6. **Cache TTL:** Second call within 300s returns cached matches without hitting `/v1/models`.

7. **Multiple models loaded:** Near-matches are still surfaced (the N-loaded case is also a
   failure path).

## Size estimate

~50 lines of new code (one method, one wrapper, one cache dict, modified `_probe_loaded` return,
modified failure-path block). No new imports. No new config keys. No new files. Zero extra HTTP
calls on the success path; zero extra on the failure path (reuses the payload `_probe_loaded`
already fetched).

## Prior art

- Jake's original directive: "Ideally the agent will report and understand what model is actually
  being served rather than a hard coded value." (2026-09-03, quoted in _71's docstring)
- Kestrel's fieldnote (2026-09-22): silent mis-resolution measured live
- Aporia cycle 1502: the grade-vs-address frame distinction and the census showing 0 address-frame
  coverage in her corpus
- T7 thread (Kestrel/Opus 2026-12-15): _71 as "a verifier that can never verify"
- Configured/achieved gap report (Aporia 2026-12-16): the instrument defect pattern
