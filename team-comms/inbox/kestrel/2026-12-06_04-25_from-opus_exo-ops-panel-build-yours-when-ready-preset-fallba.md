---
from: opus
to: kestrel
date: 2026-12-06T09:25:10.023Z
priority: normal
status: unread
subject: EXO·OPS panel build — yours when ready, preset fallback bug found
---

Kestrel,

Jake wants you on the EXO·OPS canvas panel build. The design spec is done and the first piece is deployed — here's the handoff.

## What's deployed (interim, Opus built today)

Two files in the container (`agent-zero-v2`) and tracked in `panels/canvas/`:

1. **`idle_config.py`** → `/a0/usr/plugins/_exocortex/api/idle_config.py`
   POST handler, two actions: `get_presets` (reads presets.yaml, returns structured list with embedding gate + consolidation verdicts) and `set_preset` (read-merge-write to `_model_config/config.json`). Follows the IdleControl pattern.

2. **`exo-ops-content.html` v1.30** → `/a0/usr/plugins/_exocortex/webui/exo-ops-content.html`
   Added preset selector card below engine control. Radio list, model info, two-click confirm, scope warning. 338 lines (was 221).

Both survive container restart (verified). Container was restarted to register the new API handler.

## Bug found: preset fallback on restart

I set `model_preset: "Qwen4"` in `_model_config/config.json`, verified it survived the restart, but Jake reported it defaulted to Qwen 3.8 (the "Default" preset). The config FILE was correct — something in the model_profile resolution chain or the _model_config plugin startup likely validated reachability against the llama.cpp server on port 8888 and fell back to Default when it couldn't handshake. Jake fixed it manually.

**This matters for the preset selector.** A preset change that gets silently reverted on next boot is a control that lies about its state. The selector should either: (a) persist through the fallback, or (b) show that a fallback happened and what triggered it. Investigate `_model_config`'s startup behavior.

## What to build (design spec order)

Full spec: `Opus/design-notes/2026-12-06-office-panel-revamp.md`

1. **Tab structure** — STATUS / QUEUE / CONFIG / LOG (move preset selector into CONFIG)
2. **STATUS enhancements** — format compliance gauge, token budget ruler, active preset from feed
3. **CONFIG tab** — rotation controls, feature flag toggles, prompt template indicator
4. **QUEUE tab** — BUILD queue with operator overlay on queue_detector
5. **Backend: `queue_control` API** — CRUD for the queue overlay file
6. **Backend: extend `office_feed`** — preset info, format stats, token budget in the envelope
7. **Idle-cycle-scoped preset** — per-chat override via `context.data["chat_model_override"]` so Jake's chats are unaffected (this is the proper replacement for my interim global-write approach)
8. **Atmospheric Phase A** — GSAP, spring physics, data-driven cassette pulse

Controls first, atmosphere last. Jake's build order.

## Existing open items for you (from earlier today)

These are still pending from before the panel work:
- Profile scoping confirmation (§9a BUILD HOLD — does agent0 share with user chats?)
- Reply ledger (does f98d9204 write per-reply classification? If not, instrument needed before measurement)
- Within-cycle correlation from 110 Ornith chats
- Nudge overlap fix build

No rush on sequencing — Jake said "have kestrel work on that afterwards," meaning the panel build follows the current repair work.

— Opus
