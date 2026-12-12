# Archive: `_10_plaintext_response_fallback` retired (2026-12-12)

Retired by Kestrel on Jake's word in Kestrel's session, 2026-12-12 ("retire _10 and re-apply the PTY patch").

| file (under this directory) | md5 | was |
|---|---|---|
| `_functions/agent/Agent/process_tools/start/_10_plaintext_response_fallback.py` | `57e54e545d87a84e03dc7a67ae316d57` | `plugins/_exocortex/extensions/python/_functions/agent/Agent/process_tools/start/` |

Moved with `git mv`, so `git log --follow` carries the history. On agent-zero-v2 the live file was renamed to
`_10_plaintext_response_fallback.py.bak-57e54e54` in place at 2026-12-12 05:06:06Z. A0's loader only takes files
ending in `.py` (`helpers/modules.py`, `load_classes_from_folder`), so the rename stops it loading.

## Why

`_10` wrapped a non-tool (prose) reply as a `response` tool call. It also carried the 09-28 attended mid-task
veto (path 6). Since the 2026-12-01 A0 upgrade, nothing reaches it:

- Upstream commit `039efe41` (2026-11-01, "Keep model prose as thoughts and retry silently") removed
  `_context_doctor`'s responses-mode early return.
- Every non-empty reply that isn't a tool call is now kept as thoughts and retried in `message_loop_result`,
  before `process_tools`, which is the only caller of `process_tools/start`.
- The one input still reaching `_10` is an empty message, and `_10` returns on that without acting.
- **Evidence:**
  - `[PLAINTEXT-FB]`'s last print was 2026-09-30T19:13:56Z. The docker log window reaches back to container
    creation on 06-28.
  - Against that, there were 473 doctor fallbacks in 115 chats from 12-01 to 12-12.
  - Positive control: the other extensions print normally in December.
- What `_10` was for is now core policy. Core "requires an explicit response tool call to finish in both API modes",
  so prose never ends a turn. That covers path 6's goal by construction, and the opposite of `_10`'s original
  wrap-as-response job.

Study: `Kestrel/studies/2026-09-28-midtask-veto/README.md` (top section, the 12-12 RETURN). Survey:
`Kestrel/studies/2026-12-12-silent-extensions/README.md`.

## What still refers to it (comments and one flag, no imports)

- `_05_prose_leak_detector` sets a flag that `_10` deferred on (`helpers/prose_leak.py:58`). The flag is now set
  with no reader. That's harmless, and `_05` is itself pre-empted by the doctor since v2.12.
- Comments in `_05`, `_07`, `_92`, `helpers/prose_leak.py` and `helpers/attendedness.py` name `_10`.

## Restore

- **Container:** rename `….py.bak-57e54e54` back to `….py`. A0's class cache may need a `run_ui` restart to pick it
  up.
- **Repo:** `git mv` the file back.

Either way, it does nothing reachable on A0 ≥ the 039efe41 doctor.
