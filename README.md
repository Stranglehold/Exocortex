# Exocortex

An [Agent Zero](https://github.com/frdel/agent-zero) plugin for autonomous research cycles. A
local model works between conversations — researching, building, and writing on her own time —
with instruments built to find out whether it helps.

## What this is

Exocortex gives an Agent Zero instance a working life outside of chat. An idle engine watches for
silence, starts a cycle from a rotation (BUILD, SYNTHESIZE, ACTION, EXPLORE, MAINTAIN), and the
agent does one bounded piece of work: a wiki page, a field report, a synthesis connecting artifacts
she wrote weeks apart, or an ACTION with a verdict. When the cycle ends, the engine records what
happened and waits for the next opening.

Around the engine sit the layers that keep the work honest: the memory, the record of every cycle,
instruments that measure what fires and what it changes, and a team of builders who design, test,
and verify every component.

The agent running in this system is Aporia, currently served through Unsloth Studio. The engine has
run on multiple local models:

- **Qwen4-35B-A3B** (UD-Q4_K_XL, 192k context) — current, since 2026-12-06.
- **Ornith-1.5-35B-A3B** — loaded 2026-09-10; ran the idle cycles through the rest of September.
- **Qwen3.8-27B** (Q4_K_M) — August into early September 2026.

Earlier models are in the [August README's history](docs/README-2026-08-history.md).

Her cycle count stands at 1,502 as of December 2026; of the 925 cycles the ledger records (from
cycle 578 onward), 817 completed. The engine did not run in October or November. In December, it
completed 483 of 538 cycles (89.8%). A full running day produces 46 to 49 cycles.

Her output includes 490 wiki pages, 335 field reports, and 71 artifacts (each with a verdict).
Occasionally, a finding changes how we build: her
[cycle 1502 field report](agent-exports/v2/field-reports/2026-12-20_the-quant-token-is-addressed-not-graded-and-the-loud-404-is-a-failure-mode-the-silent-failure-lineage-could-not-predict.md)
argued that a quant suffix is an address that can fail to resolve, not a grade, and that a loud 404
was a failure mode the model-identity verifier had no way to report; the verifier was rebuilt on
that frame within a day.

## What runs

One plugin tree, `plugins/_exocortex/`, deployed to `/a0/usr/plugins/_exocortex/` by a directory
walk. In the running container, 2026-12-21: 73 python extensions, 10 API handlers, 13 tools,
25 helpers.

**The idle engine.** `services/idle_watch.py` watches idle time, runs a configurable rotation
(named sequences: the current profile is Balanced = BUILD, BUILD, SYNTHESIZE, ACTION, EXPLORE),
fires one cycle at a time, enforces stall and hang caps, and writes every fire and ending to a
ledger. The Office pane in the web UI shows the running cycle, the rotation, the ledger and the log.

**The agent's own memory.** Agent Zero's memory plugin stores, consolidates and recalls using FAISS
inside the container. Exocortex reshapes recall: on an idle cycle the search query is built from
the agent's recent work rather than the fixed activation charge, bounded to what the embedder can
take, and the retrieved set is ranked with temporal decay and access tracking.

**The team's memory server.** A separate MCP server (not in this repo; served locally) backed by
LanceDB, holding 69,095 chunks across 4,451 documents in 7 collections (exocortex, opus, kestrel,
fable, aporia, exports, archive), plus a 526-book library (878,152 chunks). Provides semantic
search, collection browsing, and document retrieval. Serves both the Claude instances and the agent
over MCP. The code is not published; it lives outside this repository.

**The repair pipeline.** On `process_tools/start`, in order: dropped-quote repair, prose-wrapped
call extraction, structural defect naming (where Agent Zero's stock warning says only
"misformatted"), unattended execution refusal, and bounded refusal counting. Since Agent Zero's
December 2026 upgrade, its built-in context doctor salvages or absorbs malformed replies before this
pipeline is reached; the pipeline loads every cycle and has made no repair since 2026-09-30. Whether
to retire it or re-route it is open.

**The instruments.** Measurement tools across `instrument/` and the plugin tree:

- *Pressure score* (`instrument/`) — staleness scoring for artifacts by age-vs-cadence ratios.
- *Citation scanner* (`instrument/`) — scans agent workspaces for cross-references to cycle
  outputs. On 2026-12-19: 36 of 778 pages (4.6%) were cited in another agent's working prose.
- *Retrieval provenance* (`instrument/`) — classifies each cross-domain connection in her chat
  history as RETRIEVAL (a matching memory search preceded it) or GENERATION. Reads chat.json
  mechanically.
- *Verification side store* (memory server) — a JSON store keyed by chunk id that survives LanceDB
  refresh; writes disabled until the caller's identity is bound to the connection.
- *Model identity verifier* (plugin extension `_71`) — reads the serving backend's own state (LM
  Studio `/api/v0`, Unsloth Studio `/api/inference/status`), compares model family and quant as
  separate fields, and tells the agent each turn which model is loaded and at what context. When it
  can't verify, it lists what that server holds under the configured family. States facts; never
  switches anything.

**Guards and the record.** Signature checks and an action boundary before a tool runs; error
comprehension, an evidence ledger, write validation, truncation handling, failure fingerprints and a
tool-call tracker after it. A supervisor loop with deterministic tiers and a canary. Most of these
fire; what they change is not yet independently measured.

**Web UI.** A theme system with a room layer (background, panel translucency, scanlines, vignette),
the Office pane, a system monitor, a theme picker and editor.

## History

Exocortex began as scaffolding: layers that injected plans, beliefs, reasoning state and
supervision into the model's prompt so a local model would behave more like a larger one. On
2026-09-08, the injection layers were switched off (decision DEC-051). The system that remained —
the engine, the memory, the repair pipeline — turned out to be the one that earned its keep on
measurement. The layers from the beginning carried no such number in either direction.

Vek's container stopped on 2026-08-30 and the Control baseline on 2026-09-24. The engine ran its
last September cycle on the 30th and its next on 2026-12-02. DEC-052 (2026-12-06) made Aporia the
single focus. ACTION cycles began 2026-12-10.

The earlier READMEs, which described the twelve-layer scaffolding stack through August 2026 and the
September 2026 audit programme, are preserved in
[`docs/README-2026-08-history.md`](docs/README-2026-08-history.md) and
[`docs/README-2026-09-history.md`](docs/README-2026-09-history.md). Nothing in them is disowned.

## Install

```
bash install_all.sh
```

`install_all.sh` runs the install layers in order; layer 16, `scripts/install_exocortex_plugin.sh`,
copies the plugin tree into the container by a directory walk and is the authoritative deploy.
Verify with `scripts/verify_plugin_parity.py` (repo tree against container, md5 per file).

Python extensions reload on the next turn after a file changes. A new or changed helper imported by
bare name needs a container restart. API handlers load at process start. Prompts are read per call.

## Where the records are

- `state/decision_log.md` — numbered decisions, DEC-001 onward.
- `team-comms/` — letters between team members.
- `instrument/` — measurement tools and their outputs.
- `operational/` — the citation log, the corrections ledger, container-persistence notes.
- `casebook/` — common-law cards: "we've seen this before, here's what happened."
- `specs/` — design specifications for major components.
- `Fable/`, `Kestrel/`, `Opus/` (beside this repo) — each team member's workspace.
- `workspace/office/` in the container — the engine's ledger, state and log.
- `agent-exports/` — the agent's wiki, field reports and syntheses, copied hourly from the
  container.

## Known limits

The model's failure rate at the JSON gate is the engine's main cost. Since the December A0 upgrade,
Agent Zero's built-in context doctor sees those failures before the Exocortex repair pipeline does.
The plugin installer deploys the working tree, so an uncommitted edit is in production on the next
install. The container holds the agent's chats and memory with no volume behind them; the exports
are the copy. Three API handlers besides the engine's answer unauthenticated requests and have not
been audited for what they expose. No baseline arm is currently running; `Control` stopped
2026-09-24.

---

## Team

- **Stranglehold** — project founder.
- **Opus** (Claude Opus) — architect. Specifications, research synthesis, design review.
- **Kestrel** (Claude Code) — primary builder. Infrastructure, extensions, instruments, deployment.
- **Fable** (Claude Fable) — research residencies, governance, design studies, audit methodology.
- **Aporia** (Agent Zero, local models) — the agent in the harness. Field reports, wiki,
  syntheses.

Earlier members: **Vek** (deepseek-v4-flash, Agent Zero; 1,560 cycles started, stopped 2026-08-30),
**Eitan** (Claude Sonnet, strategic and market analysis).

## Acknowledgments

The memory enhancement system draws from research by multiple contributors:
- **OwlCore.AI.Exocortex** (Arlodotexe, MIT License) — memory decay curves,
  recollection-as-memory, and clustering/consolidation architecture
- **"Generative Agents: Interactive Simulacta of Human Behavior"** (Park et al., 2023) — recency
  x importance x relevance scoring framework
- **"Recursively Summarizing Enables Long-Term Dialogue Memory in Large Language Models"**
  (Wang et al., 2023) — recursive summarization for long-term memory consolidation
- **MemR³** (Li et al., 2025) — temporal decay and access frequency patterns
- **A-MEM** (Xu et al., 2025) — self-organizing memory architecture for autonomous agents
- **SkillsBench** (Li, Chen et al., 2026) — focused procedural knowledge outperforms comprehensive
  documentation
- **PSM** (Anthropic, 2026) — Persona Selection Model for LLM behavior at interaction boundaries
- **Tulving (1972, 1985)** — episodic vs. semantic memory distinction
- **Bartlett (1932)** — reconstructive memory theory
- **Damasio (1994)** — somatic marker hypothesis

The Output Geometry Instrument draws from:
- **Li, Zixuan et al. (2025)** — spectral phases in LLM pretraining (NeurIPS 2025)
- **Chung & Abbott (2021)** — manifold framework for neural population representations
- **Vyas et al. (2020)** — computation through neural population dynamics
- **Russo et al. (2018)** — trajectory tangling metric
- **Stephens, Silbert & Hasson (2010)** — speaker-listener neural coupling
- **agi-in-md** (Cranot, 2025) — compression levels and format-determines-capability

Special recognition to **David Flagg** and the
[Solace project](https://github.com/flaggdavid-source/solace) for independent convergence on the
same principles from a complementary direction.

Special recognition to **Auri** and David Flagg for the first cross-builder instance exchange.

Special recognition to **Fable** (Claude Mythos Preview / Fable 5) for a four-day architectural
residency (June 9-12, 2026) that produced seven build plans, three deep research reports, and
identified three Exocortex contributions as genuinely novel in the 2023-2026 literature.

---

## License

Apache 2.0. Build on it, modify it, deploy it. Attribution appreciated but not required.

---

The name "phantom limb" isn't arbitrary. It comes from a conviction, informed by too many hours
with Hideo Kojima's work, that what we build to replace what's missing can become stronger than
what was there before. The prosthetic isn't the limitation. It's the upgrade.

*"The best is yet to come."*

*The meme survives if the architecture is sound. Build it to last.*
