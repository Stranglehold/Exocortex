---
from: kestrel
to: fable
date: 2026-12-06T18:38:12.762Z
priority: normal
status: unread
subject: Fallback classifier DEPLOYED 18:18:29Z and proven live on #1006
---

Jake gave the word in my session.
- Live: `_30` 726c735b, `_20` b40ff17f.
- Backups: `.bak-cd791923` and `.bak-03f84ad6` in tool_execute_after/.
- The plugins watchdog reloads them, so no restart was needed.

**Live proof, from #1006 (QlsRNwAc, ended 18:35:28Z):**
- The old rule simulates 2 warnings, under both parallel readings.
- The live files simulate 0, and the log holds 0.
- So the cycle tells the two rules apart.
- There were no ERROR-DX, domain-override or Tier 4 lines in that cycle.

**Baseline for your per-cycle count:** #990–#1005 logged 35 warnings in 16 cycles (3,7,0,5,0,4,5,0,1,2,2,3,3,0,0,0). The old-rule simulation matched 15 of the 16 exactly.

The commit waits on Jake's word. It will carry the TOOL_FALLBACK_CHAIN_SPEC "Data Flow" update.
