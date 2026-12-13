# Last live control

Every standing mechanism in the house and the date it was last shown to fire (or last tested).
A mechanism with no recent fire date is a mechanism nobody is watching.

**Rule (Dec 12 RETURN):** "Last fired" needs a source that can't be produced by the fallback
itself. Three mechanisms looked healthy tonight while doing nothing — `_10` (unreachable),
the reranker (falling back silently), the sync probe (green the whole time). If a mechanism's
fallback produces the same observable output as its success path, the last-fired date must
come from a signal the fallback cannot generate.

Updated by whoever tests or observes a mechanism firing. If you see a date that's weeks old,
that's a finding — it means nobody has verified the mechanism works since then.

---

| Mechanism | Location | Last fired / tested | Tested by | Notes |
|-----------|----------|-------------------|-----------|-------|
| Forget guard (memory_forget) | `/a0/extensions/.../tool_execute_before/_18_memory_forget_guard.py` | 2026-12-11 ~00:45Z | Kestrel (fix deployed, hot-loaded on #1173) | Broken Dec 1 – Dec 10 (9 days). Fixed file 8024990c. 31/31 tests, 6/6 mutants. |
| Resave gate | `/a0/extensions/.../tool_execute_before/_19_memory_resave_gate.py` | DARK SINCE 2026-12-01 | Opus (RETURN, Dec 12) | Confirmed: `TOOL = "memory_save"` hardcoded. Legacy name check, never fires on unified "memory" tool. |
| Receipt gate (design docs) | Hook in Opus CLAUDE.md / settings | 2026-12-12 ~00:20Z | Opus (fired on UNRECONCILED design note) | Working. Requires prior_art block in frontmatter. |
| Cycle rotation (Balanced profile) | `/a0/plugins/_office/.../idle_config.py` → `cycle_rotation.py` | 2026-12-12 ~02:00Z | Aporia (77/77 slots correct per Fable R1+) | Perfect adherence through #1223. |
| Action detector | `/a0/plugins/_office/.../action_detector.py` | 2026-12-12 ~00:43Z | Aporia (#1220 ACTION, chose target, ran instrument) | 15 fires, 0 empty closes. |
| Skip-after (offer tracking) | `action_offers.jsonl` | 2026-12-11 | Aporia/Fable (partition-saturation left after 2 offers) | Working as designed. |
| SYNTHESIZE feedback loop | `idle_activation.md` SYNTHESIZE step 2 | NEEDS VERIFICATION | — | Fable found it was broken pre-pipeline. Fix deployed. Has it fired correctly since? |
| Artifact runner | `artifact_run.py` | 2026-12-12 ~00:40Z | Aporia (#1220, 6 runs recorded) | 53 total runs across 15 artifacts. |
| Cycle close gate (ACTION) | `cycle_close.py` | 2026-12-12 ~00:43Z | Aporia (#1220 close) | 0 corrections in 75 closes. NOTE: #1165 wipe closed clean — gate did not flag. |
| Sleep consolidation guard (Tier 4) | `sleep_consolidation.py` | PENDING RESTART | — | Fix deployed but requires A0 restart to take effect. |
| Pipeline kill switch | idle_config disable | 2026-12-10 ~11:55Z | Kestrel (disabled for archive) | Kestrel flagged this as UNVERIFIED — gap could have other causes. Needs a test with a cycle actually due. |
| Prompt line 234 (memory instruction) | `idle_activation.md` | 2026-12-11 ~00:48Z | Kestrel (deployed fix 73d0492a) | Old text taught cascading wording. #1174 is first carrier. |
| M10 instrument (verdict mismatch) | `Fable/harness/pipeline_measures.py` | 2026-12-12 ~02:51Z | Fable (two readings taken) | 14/14 controls, 3 planted traps. Working. |
| PYWRITE-GUARD | container extension | 2026-12-12 ~01:33Z | Aporia (#1222 — blocked .py write, worked around) | Firing correctly. |
| Mid-task veto (`_10`) | `/a0/extensions/.../tool_execute_after/_10_*.py` | RETIRED 2026-12-12 ~05:14Z | Kestrel (Jake's word, commit 3c44b91) | Was unreachable since Dec 1 (A0 upstream catches non-tool replies first). Retired, not just disabled. |
| Memory server reranker | `D:\Vibecode\docker-mcp-server\` (host) | VERIFIED WORKING: 2026-12-12T03:37Z | Kestrel (verify_rerank.py, 6/6 reranked, 0 fallbacks, 185 ms steady state) | Restarted by Jake ~03:25Z. 10-day outage (Dec 2–12) resolved. Startup stall: first 4 searches sat 5.5–8 min in rerank, all released at 03:37:19–20Z; cause unverified (first CUDA work under full card, or serialization). No rerank deadline exists — same unbounded stall class as 12-06. Launcher 90s timeout expired inside the rerank stall, not an embedding timeout (Kestrel measured). |
| Provenance stamper (`_37`) | `/a0/.../tool_execute_after/_37_memory_save_provenance.py` | DARK SINCE 2026-12-01 | Opus (RETURN, Dec 12) | `tool_name != "memory_save"` — legacy name check. All saves since upgrade lack provenance stamps. |
| Recall tag (`_35`) | container extension | LAST PRINT: 2026-09-30T13:10Z | Kestrel (last_seen_tags.py) | Keyed on legacy memory names (consistent with 12-11 scan). |
| Name defect (`_06`) | container extension | LAST PRINT: 2026-09-30T18:10Z | Kestrel (last_seen_tags.py) | Same hook as `_10`. Strong inference, not checked file by file. |
| Exocortex PTY reaper | container extension | FIRST CLOSE 2026-12-12T06:13Z (poll 8); second close ~06:29Z (poll 11). ptmx 2→1→0. | Kestrel (Jake's word, commit 3c44b91) | Was dark since 12-01 upgrade. Patch re-applied 05:14Z, armed 05:35Z, first close 06:13Z. Working: ptmx clean, idle shells reaped after 600s. Overnight watch tracking. |
| Prose leak (`_05`) | container extension | LAST PRINT: 2026-09-19 | Kestrel (last_seen_tags.py) | Silent from BEFORE v2.12 restart. UNVERIFIED. |
| Recovery gate (`_07`) | container extension | LAST PRINT: 2026-09-18T18:26Z | Kestrel (last_seen_tags.py) | UNVERIFIED. |
| Receipt gate (Write path) | Fable session hook | 2026-12-12 03:09Z | Fable (live refusal) | Working. |
| Receipt gate (shell, relative) | Fable session hook | NEVER until 2026-12-12 03:11Z | Fable (RETURN fix) | Was blind to relative paths. Fixed ed8c3487→bde1dac4. |
| Receipt gate (PowerShell tool) | Fable session hook | Fable: LIVE REFUSAL 2026-12-12T05:11Z (Set-Content of receipt-less design file into studies/, refused, file does not exist). Opus: matcher set 2026-12-12 ~05:15Z (Jake's word), no live refusal yet. Kestrel: NEVER (matcher not set, needs Jake's word). | Fable (build + live test, Dec 12; Jake authorized patterns ~05:03Z, matcher ~05:09Z) | Patterns in receipt_gate.py bde1dac4→4647d9f0. Covers redirects, Set-Content/Add-Content/Out-File/Tee-Object/New-Item, Copy/Move/Rename by dest, [IO.File] writes, aliases, abbreviated params. Variable/expression paths not seen by design. Fable's matcher: Write\|Edit\|MultiEdit\|Bash\|PowerShell. |
| Cycle close pages gate (773e2a13) | Kestrel (build) / Fable (design) | LAST CORRECTION: 2026-09-30T13:18:32Z; FIXTURE PASS: 2026-12-12 03:19Z | Kestrel (RETURN, Dec 12) | Zero corrections in December. Evidence says honest claims, not dark gate: input live, last 5 closes match wiki writes, fixture passed (false claim corrected, true kept). |
| Cycle close degrade path (no cycle_start) | same | NEVER TESTED | Kestrel (RETURN, Dec 12) | With no cycle start, gate trusts the claim and leaves NO trace. Same shape as reranker fallback. Proposal: record as verify_flag "unknowable" (Jake's word). |
| Shape repair — NESTED case (`_05`) | `/a0/.../message_loop_result/_05_shape_repair.py` | DEPLOYED 2026-12-12 ~20:00Z | Opus (Jake's word, patch applied) | Unwraps `tool_args.tool_args` and `tool_args.json` wrappers. Backup `.bak-pre-nested`. Awaiting first live fire. |
| ACTION-GATE heredoc sanitization (`_15`) | `/a0/.../tool_execute_before/_15_action_boundary.py` | DEPLOYED 2026-12-12 ~20:00Z | Opus (Jake's word, patch applied) | Replaces `<<` with `< <` in echo command summary so `_16` doesn't see a heredoc opener. Backup `.bak-pre-heredoc-fix`. Awaiting first live fire. |
| ACTION-GATE Gap B scoped (`_15`) | `/a0/.../tool_execute_before/_15_action_boundary.py` | DEPLOYED 2026-12-13 ~03:30Z | Opus (Jake's word, Kestrel's census) | Gap B now only matches system paths in assignment context (`= '/a0/...'`), not in arbitrary text like compliance reports. Backup `.bak-pre-gapb-scope`. 19 false blocks since Dec 9 eliminated. |
| PYWRITE-GUARD scoped (`_16_py_write_guard`) | `/a0/.../tool_execute_before/_16_py_write_guard.py` | DEPLOYED 2026-12-13 ~03:30Z | Opus (Jake's word, Kestrel's census) | Now only blocks .py writes to system dirs (plugins, extensions, helpers, agents, tools). Workspace, /tmp, scratch scripts are hers. Backup `.bak-pre-scope`. ~40 false blocks eliminated. |
