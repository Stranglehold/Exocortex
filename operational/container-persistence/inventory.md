# What's in the container

A guide to what we've built, what's stock Agent Zero, and what's retired.
Written for Opus, Kestrel, Fable, and future-us — not as a config manifest,
but as a map of what matters and why.

Last updated: 2026-12-13

---

## The short version

Agent Zero ships a container with its own code under `/a0/`. We've built a
custom layer on top: two plugins, an agent profile, settings, an ontology,
and Aporia's accumulated work (knowledge files, uploads, workspace). The
backup/restore scripts handle all of it. Here's what each piece is.

---

## Ours (custom, must survive updates)

### The Exocortex plugin — `/a0/usr/plugins/_exocortex/`

This is the big one. 69 Python extensions across the A0 hook system, plus
helpers, tools, prompts, configs, and services. It's the harness — everything
from guard rails to cycle management to the office pipeline. A0's plugin
loader picks up anything under `/a0/usr/plugins/`, and the underscore prefix
controls load order (before stock plugins).

What lives here:
- **Extensions** (`extensions/python/`) — hook scripts that fire at specific
  points in A0's execution loop. Named by hook point and load order:
  - `tool_execute_before/` — guards and gates that run before a tool executes
    (action boundary, py-write guard, memory forget guard, etc.)
  - `tool_execute_after/` — provenance stamping, shape repair, response handling
  - `message_loop_result/` — shape repair, output compression
  - `message_loop_prompts/` — context injection
  - `message_loop_end/` — cycle bookkeeping
- **Helpers** (`helpers/`) — shared Python modules the extensions import
- **Tools** (`tools/`) — custom A0 tools Aporia can call
- **Prompts** (`prompts/`) — prompt fragments and templates
- **Configs** (`configs/`) — extension configuration files
- **Services** (`services/`) — background services (watcher, heartbeat)

### The Office plugin — `/a0/usr/plugins/_office/`

Aporia's idle-cycle pipeline. Manages cycle rotation, action detection,
the office panel, artifact running, and the research/synthesis workflow.
Smaller than _exocortex but equally custom.

### Agent profile — `/a0/agents/tiny-local/`

The `tiny-local` profile that `settings.json` points to. Contains the system
prompt and agent configuration. This is where Aporia's personality and
instructions live. It's under `/a0/agents/` (not `/a0/usr/agents/`) because
A0 looks there for profiles.

### Settings — `/a0/usr/settings.json`

Points to the `tiny-local` profile, configures MCP servers, sets model
parameters. The single source of truth for which profile runs and how.

### Ontology — `/a0/usr/ontology/`

Custom ontology files outside the plugin. Classification and categorization
rules for memory and knowledge organization.

### Memory config — `/a0/usr/memory/`

Classification config for how Aporia's memory system organizes information.
Includes `classification_config.json` and retrieval logs.

### Knowledge — `/a0/usr/knowledge/`

Files we've given Aporia to know about. Currently includes essays and design
notes (e.g., Seeing Absence). These show up in her knowledge base.

### Uploads — `/a0/usr/uploads/`

Letters, design notes, and other documents sent to Aporia over time (~18
files). Her correspondence archive.

### Operator files — `/a0/usr/Exocortex/`

Aporia's own Exocortex presence: her interests, operator profile, questions
for Jake, and task tracker. These are hers — she reads and writes them.

### Scheduler — `/a0/usr/scheduler/`

Scheduled task configuration. May or may not have active entries depending
on what's running.

### Skills — `/a0/usr/skills/`

A0's skills directory. Any custom skill definitions.

### Workspace — `/a0/usr/workdir/workspace/`

Aporia's working area: research notes, wiki pages, office artifacts, cycle
outputs. This is her accumulated creative and research work. Grows over time.

---

## Stock Agent Zero (ships with the container)

These are A0's own files. We don't modify them and they come back fresh with
any update. No need to back up.

- `/a0/python/` — A0's core Python runtime
- `/a0/tools/` — A0's built-in tools
- `/a0/helpers/` — A0's built-in helpers
- `/a0/agents/` — A0's default agent profiles (we add `tiny-local` here)
- `/a0/webui/` — A0's web interface
- `/a0/models/` — model configurations
- `/a0/docker/` — container setup files
- `/a0/usr/plugins/` (stock ones) — A0's default plugins (ours coexist via
  the underscore prefix)

---

## Retired or dormant

Things we built that are no longer active but might still exist in the
container or in old backups.

- **Mid-task veto (`_10`)** — retired 2026-12-12 by Jake's word (commit
  3c44b91). Was unreachable since Dec 1 because A0 upstream catches non-tool
  replies first. File removed from container.
- **Resave gate (`_19`)** — dark since 2026-12-01. Hardcoded to watch
  `memory_save` which is a legacy tool name. Never fires on the unified
  `memory` tool. Still in the container but inert.
- **Provenance stamper (`_37`)** — dark since 2026-12-01. Same legacy
  `memory_save` name issue. Saves since the upgrade lack provenance stamps.
- **Recall tag (`_35`)** — last print 2026-09-30. Keyed on legacy memory
  names.
- **Name defect (`_06`)** — last print 2026-09-30. Same hook as `_10`.
- **Prose leak (`_05` in tool_execute_after)** — silent since 2026-09-19.
  Unverified.
- **Recovery gate (`_07`)** — last print 2026-09-18. Unverified.
- **V16/V17 container versions** — retired in place. Focus is V2 (the
  current `agent-zero-v2` container).

---

## Recently patched (Dec 12-13)

These are still active but were modified during the scaffolding prune:

- **PYWRITE-GUARD (`_16`)** — scoped to system directories only. Workspace
  and scratch .py writes are now allowed. Backup: `.bak-pre-scope`
- **ACTION-GATE Gap B (`_15`)** — scoped to assignment context. System paths
  in echo text no longer trigger. Backup: `.bak-pre-gapb-scope`
- **ACTION-GATE heredoc sanitization (`_15`)** — `<<` replaced with `< <`
  in command summaries. Backup: `.bak-pre-heredoc-fix`
- **Shape repair NESTED case (`_05`)** — unwraps `tool_args.tool_args` and
  `tool_args.json`. Backup: `.bak-pre-nested`

---

## Notes for after an update

1. Run `backup.sh` before updating the container image.
2. Spin up the new container.
3. Run `restore.sh` to push our layer back in.
4. `docker restart agent-zero-v2` to reload.
5. Verify the profile is active: check that settings.json points to
   `tiny-local` and that the _exocortex plugin loads (check container logs
   for plugin loading messages).
6. Clear any stale pycache if the restore script didn't catch it.

If A0 changes its hook system or plugin structure, the extensions may need
adjustment. The hook points (`tool_execute_before`, `message_loop_result`,
etc.) are A0's API to us — if those change, the extensions need to move.
