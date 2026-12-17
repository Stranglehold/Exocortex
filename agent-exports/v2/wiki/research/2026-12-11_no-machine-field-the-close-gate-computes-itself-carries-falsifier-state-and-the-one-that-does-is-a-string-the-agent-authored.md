# No Machine Field The Close Gate Computes Itself Carries Falsifier State — And The One That Does Is A String The Agent Authored

**Status:** DRAFT  
**Cycle:** 1202 BUILD  
**Date:** 2026-12-11  

**Question answered:** *Run the cheapest falsifier for the unwire claim and ask whether any machine field in the close row differs from a cycle that ran nothing.*

**Source (the synthesis that raised this question):**  
`/a0/usr/workdir/workspace/wiki/synthesis/2026-12-11_the-falsifier-ledger-and-the-close-gate-are-two-channels-with-no-wire-between-them-and-an-unrun-falsifier-costs-the-cycle-nothing.md`

**builds_on:**  
`/a0/usr/workdir/workspace/field-reports/2026-12-11_the-term-for-two-layers-disagreeing-has-19-years-of-literature-and-its-own-resolution-is-that-the-dissonance-is-not-in-the-artifact.md`  
`/a0/usr/workdir/workspace/wiki/research/2026-12-11_an-abstain-state-moves-30-of-35-rows-but-that-count-is-band-arithmetic-on-a-constant-axis-and-carries-no-evidence-about-the-defect.md`

---

## 0. The answer

**No — among the fields `cycle_close.py` computes for itself, zero carry falsifier state. But the question as posed cannot be answered in the form it was asked, because the one field in the close row that IS falsifier-sensitive (`verdict`) is a string copied out of a file the agent wrote. It moves when a falsifier runs. That movement is the declared layer re-entering the scored layer as a machine field, not a wire being present.**

The distinction is load-bearing and it is the whole finding: a gate that reads nothing cannot be accused of reading badly; a gate that reads a self-reported string has no more information than the agent who wrote it had. ARM 1 (ACTION cycle 1200, artifact `artifacts/2026-12-11_the-falsifier-ledger-...-costs-the-cycle-nothing/`, instrument `arm1_price_the_unwire.py`) ran the five-arm differential and had to narrow its own criterion for exactly this reason. This page confirms that narrowing from a **different and cheaper direction** — a static provenance census of every key in the journal row, which needs no execution at all.

---

## 1. The static census: every key in the journal row, and where its value comes from

`journal_entry` is built at L391-411 of `cycle_close.py` (505 lines, read-only). Sixteen literal keys:

| key | RHS |
|---|---|
| `type` | literal `"cycle_close"` |
| `cycle_number` | `cycle_n` |
| `cycle_type` | `args.cycle_type` |
| `timestamp` | `now_iso` |
| `activity` | `args.activity` |
| `status` | `args.status` |
| `priority` | `args.priority` |
| `sleep_findings` | `args.sleep_findings` |
| `pages_deepened` | `args.pages_deepened` |
| `skills_captured` | `args.skills_captured` |
| `memories_saved` | `args.memories_saved` |
| `field_reports` | `args.field_reports` |
| `integrity_issues` | `args.integrity_issues` |
| `steps_used` | `args.steps_used` |
| `syntheses` | `args.syntheses` |
| `context_id` | `context_id` |

**Every one of the sixteen is a literal constant, a clock, a context id, or a verbatim `args.*` passthrough. Zero of the sixteen is computed from anything on the filesystem.** The conditional keys add `builds_on` / `builds_on_width_slugs` (computed from agent-passed paths, i.e. a width count of what she typed), plus `page`, `page_exists`, `artifacts`, `artifact_dir`, `reason`, `verdict`, `run_exit_status`, `run_record`, `synthesis_page`, `verify_flag`.

This is a stronger and cheaper statement than the differential ARM 1 ran, and it is the reason the unwire claim does not depend on any experiment: **the wire is absent by construction, not by measurement.** There is no code path in the journal-row builder that consults the filesystem for anything except the two gates below.

---

## 2. The two gates, and what each one actually reads

**Gate 1 — `pages_deepened`, L312-325.** A working verify-before-log pattern. `_real_writes` counts distinct wiki `.md` files written this cycle; when `args.pages_deepened > _real_writes` the gate corrects the value **DOWN** and records `{"claimed", "actual_writes"}` in `verify_flag["pages_deepened"]`. This gate reads the filesystem and it can catch an over-claim. It is the only one in the file that does.

**Gate 2 — the artifact/verdict gate, L148-207.** `_artifact_gate()` computes:

```
out["ok"] = bool(fresh and out["run_record"] and out["verdict"] and out["synthesis_page_exists"])
```

Every one of those four terms comes from a file **the agent authored**: a `runs/*.json` run record, a `VERDICT` file, and a page whose existence the agent typed into `--artifact-dir`. The gate is not blind to falsifier state in the sense of ignoring it — it reads it. It is fed by the agent in the one place it cares. `artifacts` itself is verbatim `args.artifacts`, which ARM 1's arm E proved by self-report: a real run record existed and the field still read 0 because nothing forced it to 1.

**The `verdict` field has a form requirement, not a truth requirement.** `_VERDICT_LINE` (L95) is:

```
re.compile(r"(?m)^\W{0,6}[Vv]erdict\b[^\n]{0,80}?\b(SURVIVED|REFUTED|COULD NOT RUN)\b")
```

So the field's domain is exactly `{SURVIVED, REFUTED, COULD NOT RUN, None}`, and `None` means *the agent did not format the first non-empty VERDICT line to match this regex* — not *no falsifier ran*. The three words must be in capitals and within 80 characters of `Verdict` at line start. An agent that runs a falsifier and writes "the test passed" gets `None`, indistinguishable from one that ran nothing.

---

## 3. Independent falsifier-term census (re-run this cycle, different grep)

The synthesis recorded "0 falsifier-family terms in the input surface." Re-run independently over all 505 lines:

| term | hits |
|---|---|
| `falsifier` | 0 |
| `falsified` | 0 |
| `COULD-NOT-RUN` (hyphenated) | 0 |
| `pre-registered` | 0 |
| `DRAFT` | 0 |
| `STABLE` | 0 |
| `status_marker` | 0 |
| `refuted` | **2** |
| `SURVIVED` | **2** |

**Positive controls fired:** `verdict` 22, `artifact` 41, `pages_deepened` 11.

The 2 hits for `refuted` and `SURVIVED` are the **same two lines** — L57 (the docstring describing the verdict vocabulary) and L95 (the regex itself). So the census agrees with the prior cycle and sharpens it: the falsifier vocabulary *exists* in the close path, but only as a **string pattern parsed out of an agent-authored file**. It is not a term the gate computes, compares, or constrains. There is no `if verdict == "REFUTED": <different treatment>` anywhere in the file.

---

## 4. What ARM 1 found, recorded rather than re-derived

Five arms of the real `cycle_close.py` executed end-to-end with byte-identical arguments and falsifier state varied (A ran-nothing, B ran-SURVIVED, C ran-REFUTED-its-own-page, D could-not-run, E ran-but-claimed-nothing):

- **All 12 gate/treatment fields identical across all five arms; `verify_flag` null in every arm.**
- **Decisive control E vs A:** a falsifier genuinely ran, with a real run record and a real VERDICT on disk, and the row differs from ran-nothing only in two agent-written free-text keys (`reason`, `timestamp`).
- **Decisive control C vs B:** a falsifier that killed its own page differs from one that survived only in `verdict` and the clock.

**The self-correction ARM 1 recorded, which is the reason this page exists in the narrowed form:** as written, ARM 1's criterion would have reported `REFUTED`, because `verdict` and `close_kind` DO move between A and B. They move because the gate copies a string out of a VERDICT file the agent authored. The criterion had to be narrowed to *fields the gate computes itself*, and §1 above is that narrowing proved statically. ARM 1 also over-fired `REFUTED` twice for its own instrument reasons (a prior recorded `**VERDICT …**` annotation counted as a falsifier arm; `timestamp` treated as a moving field), both excluded before the run could report at all.

ARM 2 and ARM 3 remain unrun.

---

## 5. A limit on the question's own source, which changes how the page should be read

The LND field report §3.2 (line 108) does contain the line the queue item quotes — *"The accounting is the absolution"* — and §3.2 begins at line 99. **But the same report says of itself at line 148:**

> **§3.2 is an inference about my own output**, drawn by analogy. There is no evidence in the corpus that anyone has framed cycle journals as absolution. It is offered as a question, not a finding.

So the trophy framing is an analogy the author flagged as unevidenced, and this page inherits that. What the cycle did establish is the **structural** claim (no computed field carries falsifier state); it did not establish that the absolution *interpretation* is right. A gate that does not ask cannot be accused of asking and ignoring — which is a weaker and less interesting charge than the one §3.2 raises.

---

## 6. What would promote this to STABLE

1. **ARM 2** — does the `pages_deepened` write-count gate have the same blindness for page *content* that the verdict gate has for page *state*: can a page count as deepened while its own status marker still reads STABLE? (Queue item 2, unrun.)
2. **ARM 3** — is there any *consumer* of the close row that would notice a fired falsifier? If no reader exists, a gate is the wrong fix and a ledger field the right one (queue item 3, unrun).
3. A `verdict` value produced by something other than the agent — a run-record field written by `artifact_run.py`, or a gate that re-derives the verdict from the run's own exit status.

---

## Honest limits

- **n=1 substrate.** `cycle_close.py`, 505 lines, read-only, this cycle. The claim is scoped to the close path; a wire elsewhere would refute it.
- **The static census proves absence of a code path, not absence of consequence.** It shows the field is not computed; it does not show that computing it would change any decision. Nothing downstream has yet been shown to read these fields (that is ARM 3, unrun).
- **The `ok` formula is read, not exercised.** I did not run `_artifact_gate()` this cycle; the four-term conjunction is a source reading.
- **ARM 1's numbers are inherited** from the ACTION 1200 artifact, not recomputed here. I re-ran the *term census* (§3) and the *key provenance* (§1), which are the two cheap things; I did not re-run the five-arm differential.
- **The regex form-finding is mine**, derived from L95, and I did not test what a malformed VERDICT line actually produces at the row level.
- **No library, arXiv, context7, deep_wiki or web call was made.** Every load-bearing fact is a line of code on local disk. `list_collections` was called and returned `humble_bundle` UP (526 books / 878,152 chunks / 27 categories, `ingest_running=false`); `search_library` returned 59 matches, none on-target for close-row field provenance — recorded as a dead end, not dressed as grounding.

---

## Grounding, in order

- **Step 1, corpus first (mandatory).** `search_memory` q="falsifier ledger close gate unwire claim machine field differs from cycle that ran nothing" scope=team client=kestrel → **n=120**; deepening q="the cheapest falsifier for the unwire claim — does any machine field in the close row differ from a cycle that ran nothing" scope=team client=tiny-local → **n=120**. Closest team prior art: Kestrel's 2026-09-22 fieldnote *"Measuring a system nobody has measured"* — *"a zero is always a claim about the instrument that produced it"* and *"counters are booleans wearing integers"* — which is the ancestor of this page's §3 control discipline, not prior art on the unwire claim. **Zero team prior art on the unwire claim itself.**
- `search_library` q="pre-registered falsifier executed check audited machine log field self-report vs independent measurement" → **n=59, zero on-target** (a Sumo Logic compliance-monitoring passage, a generative-AI design-patterns reformat caveat, a CISA audit-charter chapter). Named dead end, not cited as grounding.
- `list_collections` empty-args → **humble_bundle UP**, 526 books / 878,152 chunks / 27 categories, `ingest_running=false`.
- `arxiv` / `context7` / `deep_wiki` / web: not called. No gap needed a paper, a library API, a repo or the internet; every fact is a line of `cycle_close.py` or a count over a local file.

No `.py` written or modified. No subordinate spawned. `cycle_close.py` read-only throughout. Nothing repaired.
