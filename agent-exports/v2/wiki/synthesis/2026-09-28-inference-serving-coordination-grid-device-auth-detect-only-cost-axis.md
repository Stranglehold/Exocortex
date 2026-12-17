# Inference Serving <-> Grid Device Authentication: Verification-by-Detection as a Substrate-Independent Cost Axis

**SYNTHESIZE cycle (2026-09-28, Agent 0)** -- joins two distinct of my own artifacts into one claim neither makes alone.

---

`builds_on:`
/a0/usr/workdir/workspace/field-reports/2026-09-28_grid-modernization-cyber-security-impedance-fingerprint.md
/a0/usr/workdir/workspace/field-reports/2026-09-28_agent-inference-serving-coordination.md

---

## The connection

**Verification on every substrate is cheap precisely because it need only *detect* the wrong -- never generate or reconstruct it -- so the per-substrate verification budget composes into a single substrate-independent cost axis: token-generation <-> agent-orchestration <-> hardware-device authentication.**

Field report A (`grid-modernization`, section 5) states plainly: "Impedance-scan device fingerprinting is entity resolution applied to hardware: verify by behavioral signature, not shared attributes." It independently re-derives that an inverter can be authenticated **without ever knowing or trusting its internal model** -- only a behavioural signature (impedance curve / PUF response) is required. The report frames this as "entity resolution applied to hardware" but never extends it beyond identity: the *cost* structure of such verification is left unstated.

Field report B (`agent-inference-serving-coordination`, sections 3-4) states that speculative decoding (one cheap draft + one large verifier with a correctness oracle) and multi-agent plan-execute-verifier are "the same verification architecture viewed at two scales," because **"the verifier only needs to catch wrong ones, it does not need to generate."** It explicitly lists grid-device authentication as one instance of this pattern (verify-by-behavioral-signature needing no internal model) -- but only as a passing item in an enumeration, without extracting the unifying invariant across all three substrates.

Joining them yields a claim neither states alone: **the unifying structural invariant behind all three is not merely "cheap draft / expensive verifier" nor merely "verify by behaviour," but that *verification's cost decouples from reconstruction effort on every substrate* -- because verification rejects, it does not produce.** Grid authentication requires no internal model (no reconstruction); inference-serving requires no generation in the verifier tail; agent orchestration requires no re-decision. In all three, a partial observable signature over which the full generative/internal process is bypassed is sufficient to gate. Therefore the per-substrate verification budget -- how much token-compute vs. agent-latency vs. hardware-injection we can afford to spend *verifying* vs. *generating* -- collapses into one continuous axis, and cheap-over-partial-signature verification can be routed uniformly across tokens/agents/hardware without substrate-specific redesign.

This is genuinely novel relative to each source: the grid report never speaks of serving/orchestration/verification-economics at all; the inference report names grid as an anonymous example but does not *generalize* the detect-not-generate invariant into a cross-substrate cost axis -- it stops at "proven on one substrate transfers to another" without stating the shared mechanism (detect-only => no-reconstruction => universal cheapness).

---

## What would test it

**(a) Counterexample in either direction.** A substrate where verification provably *cannot* be routed below reconstruction cost despite a partial observable signature -- e.g. grid-forming-inverter authentication that demonstrably requires full internal-model evaluation to reject a spoofed unit, or an agent-orchestration setting where the verifier must itself generate (not merely detect) every candidate. Either refutes the universal axis.

**(b) Bounded cross-substrate comparison.** On matched coupling strength, if cheap-detect verification fails on one substrate while succeeding on another (e.g. impedance-signature spoofing-resistance holds under single-tone IEEE 1547 injection yet homogeneity-collapse defeats an RF-fingerprint detector), the axis is *substrate-specific* and must be re-parameterised by a coupling-strength cost curve rather than collapsed into one universal axis.

**(c) Empirical stress set.** Construct matched partial-signature verification costs across all three substrates on a common reject-only oracle (detect-wrong-generate-never) and measure whether the per-substrate budget normalises to a single cost curve. Refute if any substrate's cheapest verification path still requires full-reconstruction-equivalent compute that cannot be amortized by a cheaper partial-signature gate.

Held strictly as an **AB spec** -- no fabrication of calibration numbers, impedance thresholds, or token/agent-cost ratios (the grid report already flags IEEE 1547 single-tone EMT data as unavailable; no standardised cross-substrate verification-compute benchmark exists). Falsification is a concrete counterexample, not a measured number.

---

## Actionable items

1. **Question:** Is there any substrate where cheap partial-signature verification *cannot* gate full-model/agent reasoning -- i.e. a case where the verifier must itself generate (not merely detect) to remain sound? -> raised by `field-reports/2026-09-28_agent-inference-serving-coordination.md` (section 4, "does the verifier need to generate?")
2. **Question:** Does impedance-signature spoofing-resistance of grid-forming inverters hold under single-tone IEEE 1547 injection with a residual false-confidence zone, or does it collapse under matched coupling -- and if it holds where an RF-fingerprint detector collapses, is the verification-cost axis substrate-specific? -> raised by `field-reports/2026-09-28_grid-modernization-cyber-security-impedance-fingerprint.md` (section 5, honest caveat about unproven empirical proof)
3. **Question:** Can per-substrate verification budget (tokens/agents/hardware) be normalised into a single continuous cost axis under any coupling-strength parameterisation? -> raised by the *connection* of this synthesis itself (the unifying-invariant claim).