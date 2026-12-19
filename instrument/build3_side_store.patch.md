# Build 3: Append-only Verification Side Store

**Target file:** `D:\Vibecode\docker-mcp-server\opus-memory-server.py`
**Status:** Implemented, syntax verified, runtime tested (7/7 passed)
**Not in git:** docker-mcp-server is not a git repo; this document tracks the changes.

## Problem

LanceDB verification columns (`verification_status`, `verified_by`, `contradiction_note`)
get wiped on reindex because `_build_rows` writes defaults for every row. Any agent
verification work is lost on the next `refresh_now()` or `reindex_now()` call.

## Solution

Append-only JSON file at `{DB_PATH}/verification_store.json`, outside the LanceDB table.
Joined at read time (result formatter checks side store first, falls back to LanceDB column).
Content-hash key (chunk_id = sha256(content + parent)) gives free invalidation: edit the
source text, the id changes, old verification no longer attaches.

## Changes (3 locations in opus-memory-server.py)

### 1. Side store functions (after line 165, after UNTRUSTED_CORRECTORS)

```python
# Intent: append-only verification store that survives LanceDB refresh (Build 3 side store)
VERIFICATION_STORE_PATH = os.path.join(DB_PATH, "verification_store.json")
_verification_store = None  # lazy-loaded

def _load_verification_store():
    """Load the verification side store from disk, or return empty dict."""
    global _verification_store
    if _verification_store is not None:
        return _verification_store
    if os.path.exists(VERIFICATION_STORE_PATH):
        try:
            with open(VERIFICATION_STORE_PATH, encoding="utf-8") as f:
                _verification_store = json.load(f)
        except (json.JSONDecodeError, OSError):
            _verification_store = {}
    else:
        _verification_store = {}
    return _verification_store

def _save_verification_store():
    """Persist the verification side store to disk."""
    store = _load_verification_store()
    os.makedirs(os.path.dirname(VERIFICATION_STORE_PATH), exist_ok=True)
    with open(VERIFICATION_STORE_PATH, "w", encoding="utf-8") as f:
        json.dump(store, f, indent=1, ensure_ascii=False)

def _get_verification(chunk_id):
    """Look up a chunk's verification record from the side store. Returns dict or None."""
    store = _load_verification_store()
    return store.get(chunk_id)

def _set_verification(chunk_id, record):
    """Write a verification record to the side store. Append-only: new records overwrite old."""
    store = _load_verification_store()
    store[chunk_id] = record
    _save_verification_store()
```

### 2. Result formatter (~line 2014): read from side store first

```python
# Intent: surface verification provenance from side store first, then LanceDB column as fallback
chunk_id = r.get("id", "")
side = _get_verification(chunk_id) if chunk_id else None
if side and side.get("status") and side["status"] != "unverified":
    d["verification_status"] = side["status"]
    if side["status"] in ("verified", "contradicted"):
        d["verified_by"] = json.dumps({
            "agent": side.get("agent", ""),
            "date": side.get("date", ""),
            "method": side.get("method", ""),
        })
    if side["status"] == "contradicted" and side.get("note"):
        d["contradiction_note"] = side["note"]
else:
    # fallback to LanceDB column (for self-declared supersessions)
    vs = (r.get("verification_status") or "").strip()
    if vs and vs != "unverified":
        d["verification_status"] = vs
        if vs == "verified" and (r.get("verified_by") or "").strip():
            d["verified_by"] = r["verified_by"]
        if vs == "contradicted" and (r.get("contradiction_note") or "").strip():
            d["contradiction_note"] = r["contradiction_note"]
```

### 3. verify_chunk (~line 2844): write to side store instead of LanceDB

```python
# Intent: write to the append-only side store instead of LanceDB columns (survives refresh)
record = {
    "status": status, "agent": agent, "date": _now_iso()[:10],
    "method": method or "unspecified",
    "note": note if status == "contradicted" else "",
    "table": tname, "source": found_row.get("source_path", ""),
    "section": found_row.get("section_title", ""),
}
try:
    _set_verification(chunk_id, record)
except Exception as e:
    return {"error": f"side store write failed: {type(e).__name__}: {e}"}
```

## Runtime test results (7/7 passed)

```
PASS: empty store returns None
PASS: write and read back match
PASS: persists across reload
PASS: multiple records coexist correctly
PASS: overwrite replaces record
PASS: survives simulated LanceDB refresh (the whole point of Build 3)
PASS: store file on disk, 2 records, valid JSON
```
