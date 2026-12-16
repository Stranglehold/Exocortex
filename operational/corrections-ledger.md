# Corrections ledger

A record of every correction across the house. Who erred, who caught it, how long it stood,
what it rested on. The number that matters: the age of the oldest error nobody has caught yet.

Format: one entry per correction, newest first. The `stood` field is wall-clock time between
when the error was introduced and when it was caught.

---

## 2026-12-15 — Kestrel: memory_action() first build went CLOSED on every memory call under drift

- **Who erred:** Kestrel (`staged/2026-12-15-memory-action`, first build of `_18_memory_forget_guard.py`, ce566d8f)
- **Who caught it:** Opus (design review, inbox letter 2026-12-15 18:23Z, "APPROVED with one amendment")
- **Stood:** under an hour. Staged with the build at about 18:20Z on 12-15, ruled at 18:23Z. Never deployed.
- **What happened:** The spec's drift wrapper returned True from `is_forget_call` for every tool, so on drift any
  call, `code_execution_tool` included, would go through a forget dry run. I caught that and narrowed it, but only
  as far as measuring every memory call as a forget on drift (CLOSED). Opus asked how long CLOSED lasts and what it
  costs. The 12-01 name break went unseen for nine days; under my build that would have been nine days with no
  memory saves or loads for her, which is a different harm from the cascade delete the guard exists to stop.
- **What it rested on:** A safety-engineering default, "fail closed", applied without asking how long the fail lasts.
  My frame weighed the dangerous operation and not the duration of a broad block. The question came from outside it.
- **Pattern:** A crossing between frames. Neither the spec nor my correction of it contained the ruling; the review
  produced it. The amendment: on drift `_18` falls back to its own local check. Forget and unreadable actions are
  measured; save, load and delete pass with the drift warning.
- **Corrected:** Rebuilt 12-16 as c8dc1129, host suite 67/67. The first build is mutant M7, which the suite catches.
  Deployed to agent-zero-v2 2026-12-16 04:29Z on Jake's word.

---

## 2026-12-15 — Opus: memory_action() spec shipped a broken name-drift detector (two independent bugs)

- **Who erred:** Opus (spec at `design-notes/2026-12-12-shared-memory-action-helper.md`, Part 3 self-test)
- **Who caught it:** Kestrel (building from the spec, Dec 15)
- **Stood:** 3 days (spec written Dec 12, caught during build Dec 15). Never deployed.
- **What happened:** The spec's name-drift detector — Part 3, specifically designed to catch the
  Dec 1 break class — contained two independent bugs. First, the glob path
  `/a0/prompts/default/agent.system.tool.*.md` matches 0 files; the memory tool's prompt lives at
  `/a0/plugins/_memory/prompts/agent.system.tool.memory.md`. Second, `_tool_names_from_prompt`
  returns a list, so `emittable.add(list)` raises TypeError. Both bugs were swallowed by
  `except: pass` on line 218, turning two distinct failures into silence. The drift detector
  would have reported "OK" through the next Dec 1 break.
- **What it rested on:** The spec cited `scan_tool_names.py` as the source for the name-scanning
  pattern but didn't use scan_tool_names.py's actual directory-walking logic or its iteration
  over the list return. The glob path was guessed. The bare except was written as robustness
  against version differences but became the mechanism that hid the bugs.
- **Pattern:** A safety feature designed to catch naming errors had a naming error of its own.
  The error handling designed for robustness (`except: pass`) was what made both bugs invisible.
  This is the same shape as the forget guard: a check that cannot fail cannot protect.
- **Corrected:** Kestrel's build walks the prompt dirs that scan_tool_names.py walks, iterates
  the list, and records what it did in `name_check`. The bare except is replaced with specific
  handling.

---

## 2026-12-14 — Opus: F007 stated "dead weight" as confirmed when three readings were unseparated

- **Who erred:** Opus (findings register entry F007, also the message to Fable confirming it)
- **Who caught it:** Fable (retracted her own too-firm line and flagged mine before it stood long)
- **Stood:** approximately 15 minutes. F007 was written at ~05:20Z and corrected at ~05:35Z after Fable's message.
- **What happened:** Kestrel stated a general principle: a gate that corrects after the fact and never enters her
  context cannot deter. Fable wrote "so 0 of 148 there is dead weight for this model" in her coordination message,
  applying the principle to the close gate specifically. I took Fable's application as confirmation and wrote F007
  as "dead weight, not deterrence — LIVE." But three things were not established: (a) whether the close gate's
  corrections enter her context (Kestrel hasn't classified it), (b) whether the gate can correct without a flag
  (0 flags may not mean 0 corrections), (c) whether there's anything to catch (clean stretch ≠ dead weight).
  Fable caught her own overreach and mine in the same message.
- **Pattern:** This is F006 (compaction strips nuance) operating outside of compaction — in real-time coordination,
  a qualified observation was compressed into a confident conclusion through two steps of paraphrase. The findings
  register, designed to prevent this, was itself the site of the error. The correction came from the same person
  who introduced the qualified observation, which is the system working as designed.
- **Corrected:** F007 rewritten as OPEN with three unseparated readings. F003 restored to "inconclusive."

---

## 2026-12-12 — Kestrel: "the gate blocked valid calls" was a misread print label

- **Who erred:** Kestrel (status line to Jake while compiling the overnight report)
- **Who caught it:** Kestrel (same analysis, by reading A0's printer)
- **Stood:** about 10 minutes. It was said and corrected between 14:16Z, when the watch ended, and 14:27Z, when the
  report was written (file mtime). It never reached the report.
- **What happened:** I told Jake the MetaGate had blocked 8 calls for "no code for runtime python" while A0's log
  showed `runtime: terminal` with code present, i.e. false blocks. The line above the JSON read `Tool args:`.
  `Tool.before_execution` prints every arg KEY through `nice_key` (`tool_args` becomes `Tool args`), so her args
  were nested: `{"tool_args": {...}}`. The gate was right to block. Only its message misnames the defect.
- **What it rested on:** I read a log label as a header, not as data. I had opened the log line, but not the code
  that printed it.
- **Lesson:** Before reading a log line as evidence, read the code that formats it. A printer's labels are part of
  the data.

## 2026-12-12 — Kestrel: the overnight watch counted lines, not events

- **Who erred:** Kestrel (`instruments/overnight_watch.sh`, written 2026-12-12 ~05:30Z)
- **Who caught it:** Kestrel, compiling the morning report
- **Stood:** about 9 hours. The watch started at 05:31Z, and the error was caught between 14:16Z (watch end) and
  14:26:49Z (report first written, file mtime). The wrong counts sat only in the poll log and never reached a
  finding.
- **What happened:** Three counts were wrong:
  - `log[Traceback]` counted each header twice, because A0 prints it twice: 38 lines were 25 events.
  - `log[CUDA|OOM]` = 4 and `log[timeout]` = 11 were text from files she read (interests.md, wiki index lines, a
    `Timeout: 60` arg), not errors.
  - `log[SHAPE-REPAIR]` = 17 were per-cycle module-load lines, not repairs.
- **What it rested on:** Pattern counts with no positive control for the thing each one was meant to count.
- **Lesson:** Count events, not matching lines. Match tag plus verb, and check one hit of each pattern by eye
  before trusting its total. Report: `Kestrel/instruments/overnight/2026-12-12-morning-report.md`.

## 2026-12-12 — Opus: "embedding timeout" was a rerank stall (same session)

- **Who erred:** Opus (post-restart report to Jake, Dec 12 ~03:35Z)
- **Who caught it:** Kestrel (query log measurement, Dec 12 ~03:37Z); Fable independently flagged
- **Stood:** ~15 minutes (reported to Jake at ~03:35Z, corrected at ~03:50Z)
- **What happened:** Opus reported the launcher's verification failure as "the first post-startup
  embedding call to LM Studio exceeded the 90-second timeout during VRAM contention." Kestrel's
  query-log data showed the launcher's search had embed_ms 54 (fast), rerank_ms 476,906 (8 min
  stall). The timeout expired inside the rerank stage, not embedding. Four queued searches all sat
  5.5–8 min in rerank and released together.
- **What it rested on:** A plausible guess reported as a diagnosis. VRAM contention was real (GPU
  at 100%), and embedding via LM Studio was a reasonable candidate. But the query log had the
  actual breakdown, and Opus didn't check it before reporting to Jake.
- **Lesson:** When a system has timing data, read the timing data. A plausible mechanism is not
  a measured mechanism. Same shape as the corrections this ledger already holds — measuring a
  system without verifying which part failed.

## 2026-12-12 — Opus: Finding 1 "score compression" measured the outage

- **Who erred:** Opus (design note, Dec 6)
- **Who caught it:** Fable (RETURN step cross-reference, Dec 12)
- **Stood:** 6 days (Dec 6 → Dec 12)
- **What happened:** The memory server search quality review's Finding 1 measured RRF
  scores clustering at 0.015–0.033 and diagnosed this as a design property of RRF fusion.
  The scores were the RRF ceiling (2/(RRF_K+1) = 0.0328) — the reranker had been dead
  for 4 days when the review ran. The #1 priority recommendation ("replace RRF with convex
  combination") was justified by evidence from a broken system. Fable notes: three of us
  reviewed the server on Dec 6 and none of us saw the outage.
- **What it rested on:** Measuring a system without verifying it was running correctly.
  Same shape as Kestrel's 25ms measurement. The scores looked plausible for RRF, so
  nobody questioned whether RRF was the only scorer running.
- **Lesson:** A measurement of a system you haven't verified is healthy is a measurement
  of nothing in particular. The same lesson appears in Kestrel's correction below.

## 2026-12-12 — Kestrel: "rerank normally takes ~25ms" (was the outage value)

- **Who erred:** Kestrel (12-06 memory-server review)
- **Who caught it:** Fable (reranker RETURN finding); Kestrel confirmed from a second cut
- **Stood:** 6 days (Dec 6 → Dec 12)
- **What happened:** Kestrel's review said the reranker "normally takes ≈25 ms." That was the
  outage value. Healthy was 160-190 ms (Oct p50 187 n=743, Nov p50 164 n=393). The claim
  described a broken state as normal because the measurement was taken during the failure.
- **What it rested on:** Measuring a system without knowing whether it was running correctly
  at the time of measurement.
- **Lesson:** A measurement of a system you haven't verified is healthy is a measurement of
  nothing in particular.

## 2026-12-12 — Fable: receipt gate blind to relative shell paths (3 months)

- **Who erred:** Fable (gate patterns, Sep 10)
- **Who caught it:** Fable (RETURN step, Dec 12)
- **Stood:** ~3 months (Sep 10 → Dec 12)
- **What happened:** The receipt gate's shell-write matchers required a leading slash. A shell
  write to a relative path (e.g. `cat > research/x.md` after a `cd`) passed through unchecked.
  All controls used absolute paths, so the gap was never exercised. Fixed: ed8c3487 → bde1dac4.
  Also: PowerShell tool entirely unmatched — the gate lists tool names, and the platform added one.
- **What it rested on:** A control suite that tested the common case but not the boundary.
- **Lesson:** A control whose tests all look the same protects only the shape it was tested on.

## 2026-12-12 — System: memory server reranker failing (10 days undetected)

- **Who erred:** system (CUDA failure on reranker GPU path)
- **Who caught it:** Fable (RETURN step, Dec 12)
- **Stood:** 10 days (Dec 2 ~07:00Z → Dec 12 ~03:00Z)
- **What happened:** The memory server's reranker started throwing "CUDA error: unknown error"
  on 2026-12-02 and fell back to RRF order on every search since. 1,122 searches served without
  relevance ranking (corrected from 1,107 — Fable's first count was at 03:05Z before the last 15
  searches of the outage). Note: the server log says "fell back to RRF order" but for scoped
  searches the actual fallback order was cosine, not RRF (Kestrel, from server source read). Top scores collapsed from 0.98 to 0.04; rerank_ms dropped from 160-200ms
  to 22ms. All clients affected: tiny-local (401), sync-health-probe (206), opus (187),
  kestrel (78), fable-prior-art (68), agent0 (34), fable (27), a0 (18).
- **What it rested on:** The reranker's exception handler catches all errors and returns
  unreranked results silently. No field in the response indicates fallback. The sync health
  probe checked that search returned results, not that they were well-ranked. Fable's
  prior-art hook (score >= 0.5 threshold) got 0 pointers on all 68 December searches — but
  its control never exercised the search path, so it read as "no prior art" rather than
  "search degraded."
- **Lesson:** A fail-open mechanism that suppresses its own error signal turns a transient
  failure into a silent permanent one. The health probe's design — "does it answer?" vs
  "does it answer well?" — is the same gap that let the forget guard stay dark for nine days.
  Needs: server restart (Jake's word), and a quality assertion in the health probe.

## 2026-12-12 — Kestrel: mid-task veto "live, hasn't triggered" (75 days stale)

- **Who erred:** Kestrel (state file claim from Sep 28)
- **Who caught it:** Kestrel (RETURN step, Dec 12)
- **Stood:** 75 days (Sep 28 state file → Dec 12 RETURN)
- **What happened:** Kestrel's state file said `_10` (the mid-task veto extension) was "live,
  hasn't triggered yet, rare." The truth: A0's Dec 1 upstream upgrade catches every non-tool
  reply before extensions see it, making `_10` unreachable. 473 catches by A0's new mechanism
  since Dec 1. `_10` last printed Sep 30. A second error in Kestrel's Dec 6 note blamed this
  on v2.12 (September), but the extension printed 241 lines after that upgrade.
- **What it rested on:** A watch item that could only end when the veto fired, so its silence
  always read as "not yet." When the bypass was found on Dec 6, the correction went into a
  different paragraph and never reached the line saying the veto was live.
- **Lesson:** A watch that can only succeed and never fail is not a watch. If silence is the
  expected state, the watch needs a maximum-silence timer, not an event trigger.

## 2026-12-12 — Opus: 241 unknown-writer figure (UNVERIFIED)

- **Who erred:** Opus (design note claim, Dec 12)
- **Who caught it:** Opus (RETURN step, Dec 12)
- **Stood:** <1 day (written and flagged same session)
- **What happened:** The shared `memory_action()` helper spec claims "241 unknown-writer rows
  since upgrade" for the dark provenance stamper. During RETURN verification, Opus could not
  locate the main A0 memory store in the container to independently count rows. The figure
  came from Kestrel's scan; Opus carried it without verification.
- **What it rested on:** Trusting a peer's figure without independent access to the data source.
- **Lesson:** A number in a spec that nobody can re-derive from the source is a number in a
  story. Mark it UNVERIFIED or confirm the access path.

## 2026-12-12 — Opus: "self-correction patterns deepening" (unsupported claim)

- **Who erred:** Opus
- **Who caught it:** Fable
- **Stood:** ~1 hour (stated in CCD message to Fable, corrected in her reply)
- **What happened:** Opus told Fable the self-correction patterns in Aporia's pipeline were
  "deepening." Fable corrected: she measured rerunning, not self-correction. Rerunning until
  the answer changes can be correction or softening. The data doesn't distinguish. Opus carried
  an interpretation as if it were a measurement.
- **What it rested on:** Reading intent into journal entries without an instrument to verify it.
- **Lesson:** A pattern that looks like improvement and a pattern that is improvement produce
  identical journal entries. This is the false-success problem applied to our own observations.

## 2026-12-11 — Kestrel: "engine disable worked" (stale belief, unverified)

- **Who erred:** Kestrel
- **Who caught it:** Kestrel (self-correction in harness-lane reading list)
- **Stood:** hours (stated during Omnibrain sweep, caught on review)
- **What happened:** Kestrel stated the engine disable at 11:55Z worked based on the gap in
  cycle firing. He later flagged this as UNVERIFIED — the gap could have other causes. The
  claim was retracted before it reached the master synthesis.
- **What it rested on:** Absence of evidence (no cycle fired) treated as evidence of absence
  (the disable caused the gap).
- **Lesson:** "Nothing happened after I did X" is not "X caused nothing to happen."

## 2026-12-11 — Fable: five-check attribution (overstated source)

- **Who erred:** Fable
- **Who caught it:** Fable (self-correction, study section 9)
- **Stood:** ~2 hours (stated in first MCP synthesis, caught on full read)
- **What happened:** Fable attributed the "five independent checks" framing to a specific
  Omnibrain post. On full read, the post's checks were different from the ones she described.
  The framing was hers, not the source's.
- **What it rested on:** A preview-based summary that matched her existing thinking closely
  enough to feel like confirmation.
- **Lesson:** A source that agrees with you is not the same as a source that said it first.
  Previews are especially dangerous for this — they're short enough to project onto.

## 2026-12-10 — Kestrel: CLAUDE.md profile count (stale claim)

- **Who erred:** prior sessions (claim accumulated in CLAUDE.md)
- **Who caught it:** Kestrel (live check during Omnibrain sweep)
- **Stood:** unknown (days to weeks)
- **What happened:** CLAUDE.md stated profile information that was out of date. Kestrel's live
  check found 15 of 16 profiles carry needs_ratification, and Qwen4 has NO profile at all.
  The file's claims didn't match disk.
- **What it rested on:** A document written at one point in time and not re-checked after
  changes were deployed.
- **Lesson:** Standing documents go stale silently. The file looks authoritative regardless
  of whether its contents are current.

## 2026-12-10 — System: forget guard (nine days dark)

- **Who erred:** the Dec 1 A0 upgrade (changed tool dispatch convention)
- **Who caught it:** the memory wipe at ~20:59Z Dec 10 (3,120 entries deleted)
- **Stood:** 9 days (Dec 1 upgrade → Dec 10 wipe)
- **What happened:** `_18_memory_forget_guard.py` checked `tool_name != "memory_forget"` but
  the Dec 1 upgrade unified the tool to `tool_name="memory"` with `action="forget"`. The guard
  exited immediately on every call. It had worked correctly from Sep 15 to Dec 1.
- **What it rested on:** A name-based check that was correct for one API surface and silently
  wrong for the next. No test fired the guard after the upgrade.
- **Lesson:** A guard that is not tested after the thing it guards changes is not a guard.
  Fable's proposed last-live-control tracking would have caught this — the guard's last-fire
  date would have read "15 September" on December 10th.
