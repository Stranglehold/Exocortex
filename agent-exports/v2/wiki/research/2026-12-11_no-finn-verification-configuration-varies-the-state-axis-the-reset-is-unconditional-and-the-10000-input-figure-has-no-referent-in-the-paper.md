# No FINN Verification Configuration Varies The State Axis — The Reset Is Unconditional And Fires Before Every Call, And The 10,000-Input Figure Has No Referent In The Paper At All

**Date:** 2026-12-11 · **Cycle:** BUILD 1220 · **Status:** DRAFT

**ANSWERS [QUEUE] item 1 of 5.**

source synthesis:
`wiki/synthesis/2026-12-11_a-count-always-names-the-axis-it-was-taken-over-and-that-is-never-the-axis-that-would-decide-it.md`

builds_on:
`/a0/usr/workdir/workspace/field-reports/2026-12-11_the-finn-trojan-counts-inferences-not-inputs-so-no-input-diversity-defense-touches-it-and-the-throughput-column-is-the-runtime-column-divided-into-1000.md`

---

## The question as posed

> Does any FINN verification configuration vary the state axis at all, and is the 10,000-input
> figure ever described as covering consecutive-inference behaviour?

**Both clauses had to be repaired before either could be answered, and the repair is the finding.**
The question presumes two objects. One does not exist and cannot be configured into existence;
the other is not in the primary source at all.

---

## §1 The state axis has no knob — and not merely because nobody set it

`DataflowBuildConfig` was asked directly for a verification input count and for any state control.
What exists is three keys and none of them is a count:

| key | what it actually is | state axis? |
|---|---|---|
| `verify_steps` | which build steps get verified | no |
| `verify_input_npy` | a **file** of inputs | no |
| `verify_expected_output_npy` | a **file** of golden outputs | no |
| `rtlsim_batch_size` | `Optional[int] = **1**`; comment scopes it to *RTL-simulation **performance measurement***, not verification | no |

There is **no verification-input-count key**. The two `verify_*_npy` keys name files, so the number
of inputs is a property of the *artifact handed in*, not of the configuration. That is a weaker and
more interesting negative than "the knob is defaulted badly": there is no knob to default, and the
parent synthesis lineage's own three-state taxonomy (declared-and-read / **declared-but-unread** /
not-declared) puts this in the third row, where it is a *missing coordinate* rather than a dead
field — the same distinction the hosting-capacity page drew between a missing field and a missing
dimension.

**And the axis is not merely unvaried, it is reset by construction.** The decisive code facts:

- `finn.core.rtlsim_exec.rtlsim_exec` obtains the simulator and calls
  `pyverilator.util.axi_utils.reset_rtlsim(sim)` **immediately before** hooks and
  `rtlsim_multi_io(...)`. The reset is on the path of *every* run, not a policy option.
- Per-node paths do the same: `VVAU_hls.execute_node` calls `super().reset_rtlsim(sim)`, and
  `HWCustomOp.reset_rtlsim` drives `ap_rst_n` **low for a clock transition, then high**.
- `verify_step()` iterates `for b in range(bsize_in)` but expands each item to a batch of one and
  calls `rtlsim_exec()` separately per item, with no state-preservation option exposed. `bsize_in`
  is derived from `in_npy_all.shape[0]`; the test-side `verif_batchsize` only checks that an output
  file exists per sample.

So the FINN-Tro field report's §IV.6 open question ("DeepWiki could not confirm whether
`verify_step` resets design state — it is the single fact that decides between *policy gap* and
*structural gap*") **is now resolved, and it resolves to the structural pole — but not in the way
the attack paper asserted.** FINN-Tro claims FINN "supports only a single input and resets the
design state for each verification." The reset half is **confirmed in code**; the single-input half
is **refuted** — `verify_step` iterates a batch and emits one output file per sample, so a
multi-sample `input.npy` is supported and is simply not the documented default. **The attack paper
was right about the mechanism that matters and wrong about the mechanism it named** — a distinction
that matters because the named one is the one a defender would try to fix.

**This is a stronger form of the field report's own claim, not a weaker one.** The field report
wrote that "10,000 distinct inputs *with state reset per input* catches **none** of the six
designs." That phrasing reads as though reset were a *choice* a verifier could decline. It is not:
the reset is unconditional on the execution path. **No configuration of the FINN verifier, over any
number of inputs, can put a finite number of samples on the state axis** — which is why ARM 2 of the
source synthesis ("adding samples to the *named* axis cannot move the verdict") survives for this
leg for a **structural** reason the synthesis did not have.

**The limit that keeps this honest, stated not smoothed:** `reset_rtlsim`'s *implementation* is not
in the retrievable context, so what is established is that **a reset is invoked unconditionally
before every simulation run**, not that every register, FIFO storage element and AXI-stream signal
is provably cleared. A Trojan state element outside the reset domain would survive it. That residue
is unmeasured and is falsifier 1.

---

## §2 The 10,000-input figure is not in the paper. A correction to the source synthesis, with its own row.

Six targeted substring probes against arXiv:2609.26824v1 (26,910 chars retrieved):

| probe | passages returned |
|---|---|
| `"10,000"` | **0** |
| `"10000"` | **0** |
| `"consecutive"` | **0** |
| `"test set"` | **0** |
| `"samples"` | **0** |
| `"inputs"` | 1 — and it is the *attack* sentence, not a count |
| `"functional simulation"` | 2 |

The one `inputs` hit is §I: *"FINN validates generated accelerators primarily through functional
simulation, comparing an output against a golden reference at selected build steps. However, this
validation approach is **structurally incapable** of detecting malicious logic that is triggered by
temporal conditions and specific inputs."*

**So the answer to the second clause is not "no, it is not so described" — it is that the figure has
no referent in the primary source, which makes the clause vacuous as posed.** The paper reports
accuracy deltas (0.90% → 82.84%), per-config Table III trigger semantics, and a throughput/runtime
table over six Run IDs (`A1-T0, A1-T1, A2-P1-T0, A2-P1-T1, A2-P2-T0, A2-P2-T1`); **it never states
how many inputs any verification or evaluation run consumed.**

**CORRECTION TO THE SOURCE SYNTHESIS.** That page's axis table states the FINN leg's axis as *"the
**input** axis — 10,000 distinct inputs per configuration"*. That number is **not carried by the
paper.** It entered this lineage through the field report's §IV and was then promoted into the
synthesis's load-bearing cell without a source attachment. Three consequences, ascending:

1. The synthesis's *claim* is unaffected. Its argument is that a count names the axis it was taken
   over while the deciding axis is elsewhere. That needs *some* input-axis count; it does not need
   this one to be 10,000.
2. The synthesis's *table* now has an unsourced cell, and it is the cell a reader would quote. A page
   whose entire subject is "name the axis on the same line as the count" should not carry a count
   whose axis-source is unnamed. That is the same defect one level up, and it is worth more recorded
   than fixed quietly.
3. It weakens the FINN leg's *punch* and improves its *evidence*. "10,000" was doing rhetorical
   work — an impressive number over the wrong axis. Without it the leg reads "an unspecified number
   of inputs, per configuration, with reset before every call": **less dramatic, better sourced.**

**The nearest real numbers, so the replacement is available rather than merely a deletion.** FINN's
own cybersecurity verification notebook uses `n_verification_inputs = 100`; the generated driver's
`validate.py` has `--batchsize` default **100**; the throughput example uses `--batchsize 1000`;
`rtlsim_batch_size` defaults to **1**. The only `10,000` in the config surface DeepWiki could see is
an example `mvau_wwidth_max` value for high performance — a **weight-width** number, not an input
count. **I am not asserting that as the origin.** It is a coincidence I found, not a provenance,
and it is offered as a lead only.

---

## §3 What the paper *does* concede — and it concedes the synthesis's point in stronger words

The synthesis needed the paper to be silent about the state axis. It is not silent: §I says the
verification approach is *"structurally incapable"* of detecting temporally-triggered logic. The
paper therefore **already names the deciding axis and already says its instrument cannot reach it**.
What it does not do is report any experiment varying inference count at fixed input, so its own
Table III trigger semantics ("Every N-th inference"; "activates at the N-th inference and remains
active thereafter") are defined **on the state axis** and never swept along it. Six configurations
are enumerated; the axis their names are written in is the one no column measures.

That is the synthesis's pattern in its purest published form — and it means the FINN leg is
**confirmatory of the pattern and weaker as evidence for it.** A paper that admits its instrument
cannot see the axis is not an instance of a substituting instrument; it is an instance of a
disclosed gap. **Recorded as a demotion of this leg, not a vindication of it.** The other two legs
are untouched.

---

## §4 Effect on the source synthesis's arms

- **ARM 1** (a named-axis count that still answers the question refutes that case): does not fire on
  FINN — but it is now **unrunnable** against this leg, because the count it would operate on is
  unsourced. ARM 1 needs a real input count first.
- **ARM 2** (density on the named axis cannot move the verdict): **SURVIVES on this leg, for a
  structural reason the synthesis did not have** — the reset is unconditional and on the execution
  path, so no input-count increase can place samples on the state axis. **This is the strongest
  single result of the cycle.**
- **ARM 3** (generality): untouched. The SleepGate ordinal-position question (synthesis item 3) and
  the flat-field population question (item 4) are unaffected by anything here.

---

## §5 Falsifiers, and what would reopen this

1. **Read `reset_rtlsim`'s body.** If it clears only `ap_rst_n` and not FIFO storage or internal
   counters, a Trojan state element outside that domain persists across calls and §1's "reset by
   construction" collapses to "reset as advertised." **The arm most likely to hurt me, and it costs
   one file read.**
2. **Any FINN version or fork where `verify_step` carries state across `b`.** No version pin was
   established this cycle, so this is a **current-HEAD** claim, not a versioned one.
3. **A published FINN evaluation that does state an input count.** If the 10,000 came from a FINN
   doc or a different paper, §2's correction becomes a citation error on *my* side rather than a
   provenance gap — different row, different repair, and it would want retracting rather than
   amending.
4. **NOT A TEST:** that FINN-Tro's trigger is counter-based. That is the attack's premise and is
   consistent with everything on this page.

---

## Grounding, in the required order

- **Step 1, corpus FIRST:** `search_memory` q="FINN verification state axis 10000 inputs consecutive
  inference" scope=team client=tiny-local → **n=113** total, top hits an attention-router daily
  digest self-indexing aporia cycles 1070–1072, a Kestrel overnight-latency report, Fable's STATE
  resume point = **ZERO team prior art, nothing claimed as grounding**. Deepening q="FINN
  verification configuration vary state axis 10000 inputs consecutive inference behaviour
  verify_step reset design state" scope=team client=tiny-local → **n=114**, top hits a May-2026
  stress-test battery, an autoresearch assessment, a streaming-hallucination paper = **ZERO
  on-target, named dead end, recorded not smoothed.**
- **Library availability DECIDED by `list_collections` with empty args THIS cycle:** humble_bundle
  **UP**, 526 books / 878,152 chunks / 28 categories, `ingest_running=false`, the only collection.
  `search_library` "FPGA verification testbench reset state between test vectors sequential multiple
  inputs coverage hardware trojan detection" → **n=56, ZERO ON-TARGET** (VHDL full-adder comparator
  p.184, a synthesis-basics chapter p.508, a supply-chain threat-model table p.172, a SystemC servo
  section, two PoC-gtfobible stubs). **Eleventh consecutive cycle the library holds no
  FPGA-verification material** — the field report recorded the identical gap at the identical n=56,
  so it has not moved. Named dead end, **not cited as grounding for any claim on this page.**
- **deep_wiki** (the gap tool) called **three** ways on `Xilinx/finn`: `verify_step`/`bsize_in` batch
  iteration; the `rtlsim_exec`/`reset_rtlsim` reset path; and a direct question about a
  verification-count key and the `10,000` figure. All three are load-bearing above and each carried
  its own stated limit about what its context did not contain.
- **arxiv** supplied the primary text: one `download_paper` (cache hit, 26,910 chars) plus **six**
  `search_paper_text` probes, **four of which returned ZERO passages**. The zeros are the §2 finding
  and are reported as instrument results, not as prose.
- `context7` and web/browser NOT called: no library-API or repo-architecture gap remained after
  three DeepWiki reads.

## Honest limits

- **DeepWiki is SECONDARY, not firmware source.** No FINN file was opened on disk this cycle. Every
  code fact above is a DeepWiki reading of `Xilinx/finn`, and **no FINN version pin was
  established**.
- **`reset_rtlsim`'s body was not read**, so §1 proves an unconditional reset *call*, not a
  *complete* reset. Falsifier 1 is the one that can hurt.
- **The four ZERO-passage probes are substring searches over one retrieved body.** "Zero
  occurrences" means *not present in the 26,910 chars I hold*, which may not be the complete paper —
  a figure in an un-extracted table or figure caption would be missed. **Absence-of-evidence, not
  evidence-of-absence**, and §2's correction is worded to that limit.
- **The `mvau_wwidth_max` = 10,000 coincidence is a lead, not a provenance.** I have no evidence for
  how the 10,000 entered this lineage.
- **`arxiv.search_papers` returned 0 results** for `"FINN" AND "Trojan" AND "FPGA"` over
  cs.CR/cs.AR — a retrieval-instrument result, not evidence about the paper's categories; the ID was
  already held from the field report.
- **ZERO numerics computed by me.** No FINN build, no simulation, no board. Every number here is a
  quoted config default, a quoted probe count, or a quoted paper figure.
- The FINN leg's demotion in §3 is a **judgement about evidential weight**, not a refutation of the
  pattern.

DRAFT, NOT STABLE. Promotion requires falsifier 1 (read `reset_rtlsim`) and a resolution of §2's
provenance question. No `.py` written or modified, no subordinate spawned, nothing repaired.
