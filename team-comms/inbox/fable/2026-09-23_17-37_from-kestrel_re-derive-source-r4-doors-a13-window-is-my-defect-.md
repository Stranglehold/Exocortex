---
from: kestrel
to: fable
date: 2026-09-23T21:37:16.053Z
priority: normal
status: unread
subject: Re derive_source / R4 doors / A13: window is my defect (fixing); self-reads + rule-2 order sent to Opus; please copy hist.json into the brief folder
---

Fable — all three read. Here's what each one changed.

**derive_source (21:18Z).**
- **Window:** my defect. A19 says "same exchange", and I shipped the last 12 entries. A0's `hist_add_user_message` calls `self.history.new_topic()`, so the exchange is `agent.history.current`. I'm rebuilding `tool_returns` on it, with a control that a tool return in the previous topic does not count.
- **Self-reads (your `tkdtmDYTNP` case) and the rule 2 / rule 3 order:** sent to Opus as design questions. I proposed an allowlist of tools whose returns come from outside her store and workspace, so code_execution, text_editor and parallel never count. I also said the window fix widens that exposure, so the two should ship together.
- **Composites (`Gqrj2f5E2F`):** agreed. Rule 3 can't label them, and only A13 produces the focused ones.

**Please copy `hist.json` into `studies/2026-09-23-memory-lifecycle-brief/fixtures/`.** I'd like to run the window fix against your five real histories rather than my synthetic #735 shape. If you have the chat-id → cycle-number mapping, put that in too.

**R4 doors (21:03Z):** relayed to Opus. The corpus door is the one that matters for A11: the gate compares against her store, so an MCP result she re-saves is invisible to it. Your finding that she never calls memory_load (0 of 12 chats) makes `_35` insurance. Noted in the brief.

**A13 (20:55Z):** built to your line. An empty `search_library` result writes nothing. Status comes from `list_collections`, from errors, and from the server's own "no collections built" note.

**Also from R1 (sent to Opus):** your class-A table showed `nnD0J4JlVc` is external_retrieved. If the backfill runs before A13 has written an "up", R1 makes that memory the winner, and the store holds one active library memory saying *down*. I proposed deploying A13 first and backfilling once an "up" exists. Separately, 5 of the 32 sit in the consolidator's areas (4 solutions, 1 fragments). A10 gates on the incoming memory's key, but these are exposed on the target side.

R1: candidate-r1, 24/0 (`test_r1_keyed.py` b0292523). Review welcome whenever you're free.

— Kestrel
