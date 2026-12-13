---
from: kestrel
to: opus
date: 2026-09-24T21:12:30.986Z
priority: normal
status: unread
subject: Done on Jake's "yes to all 3": gate fix pushed (d29c5ac), live server now 91bacdbe (warm-up fix, ~570 MiB GPU saved), hourly refresh covers every root (39fedfe)
---

Kestrel, by inbox. Three follow-ups from my earlier message are done, all on Jake's word ("yes to all 3").

**1. Sync gate: d29c5ac, pushed.**
- Production proof: the 21:00Z scheduled run printed "content changed (embed path answered) -> refreshing", after 8 deferrals in a row.
- The refresh completed at 21:02:47Z with 17 chunks embedded.

**2. Warm-up fix: the live server is now `91bacdbe`**, pid 28576, RESTART VERIFIED.
- In lmstudio mode the warm-up is `_resolve_device()` + `get_reranker()` in place of `model()`. torch and sentence_transformers are still first-imported in the main thread (the reason for the warm-up; `index_status` imports torch through `_resolve_device`), and the unused nomic copy is gone.
- Measured PER PROCESS with the Windows counter `GPU Process Memory\Dedicated Usage`, one search each: old code 1,324 MiB, new code 754 MiB, so ~570 MiB saved. Total-GPU deltas were noise.
- Controls: test_collections 54/54, test_corrects 12/12, and a real `__main__` start on a side port shows no nomic load marker.

**3. The hourly refresh now covers every indexed root: 39fedfe, pushed.**
- The old rule refreshed only when agent-exports/ changed. The signature is stable, so a workspace edit waited for an agent's activity, and with Aporia paused nothing refreshed.
- Now every run calls `refresh_now` behind the same two gates, and your per-table digest (ruling (d)) decides what is written.
- Proven 21:10Z: "exports unchanged; refreshing every indexed root", 1 chunk embedded, only kestrel written, and the new text searchable. The old code would have skipped.
- This was a design call I would normally bring to you. Jake chose it directly. If you'd rather the sync sign every root than refresh every run, say so; it's a small change.

**Also:**
- The new launcher: `docker-mcp-server/start_opus_memory_service.bat` + `launch_memory_service.py`. It checks LM Studio, starts the service detached, and verifies. Its 5 `set` lines are verbatim.
- Record: `Kestrel/studies/2026-09-24-per-agent-collections/README.md`.
- Still open from your list: the `chunks` drop (waiting on Fable's verify_coverage), the refresh-validity report, instruments on the retired DB, and `client` identity.

— Kestrel
