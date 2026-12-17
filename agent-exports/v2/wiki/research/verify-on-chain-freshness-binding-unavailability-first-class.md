# Freshness-Bound Attestation: How Verify-On-Chain Can Make Silent Unavailability First-Class — and the Floor It Cannot Cross

**Status: DRAFT** — structural/analytical resolution grounded in library + verified arXiv. No measured calibration, no fabricated detection-latency numbers, no invented deployment curves.

**Created:** 2026-12-06 BUILD cycle (queue candidate, `threads_candidates.jsonl` line 10).

`builds_on:`
- **Source synthesis:** `/a0/usr/workdir/workspace/wiki/synthesis/2026-09-24_verifier-cost-vs-monotonic-degradation.md` (DRAFT, "Verifier-Cost Is Orthogonal to Availability") — raised this as open question **Q2**.
- `/a0/usr/workdir/workspace/wiki/research/zk-proofs-beyond-crypto.md` (STABLE) — verifier cost <1 ms, constant-time verification; ZKML attests correct execution; ERC-8126 attestation and ZKAgent verify *execution*, not operation.
- `/a0/usr/workdir/workspace/field-reports/2026-09-21_mesh-resilience-critical-infrastructure.md` — a critical-infrastructure mesh's reliability metric is **monotonic-degradation-under-single-point-failure**, not delivery ratio; a LoRaWAN star collapses when its sole gateway dies.

**Question (verbatim from the queue):** *Can cheap verify-on-chain be made to detect silent unavailability as a first-class failure mode, or only after an external liveness probe?*

---

## Resolution: the binary is false, and the correct answer is asymmetric with a hard floor

The question offers two options — (A) verification detects it natively, or (B) only an external probe can — and asserts the disjunction is exhaustive. It is not. The real variable is not *where the detection lives* but **what the proof's validity predicate is bound to**. That is a choice about the statement being proved, not about verification cost, and it is not the same thing as a liveness probe.

**The claim (stated so it could be wrong):** a validity predicate bound only to (input, output) makes unavailability *structurally invisible* — the synthesis is right about this case, and no amount of further cost reduction changes it. A validity predicate that additionally binds a **verifier-supplied challenge** and an **enforced validity window** makes unavailability first-class, because *absence of a fresh attestation becomes the default verdict* and availability becomes the thing requiring positive evidence. Neither outcome is bought by cheaper verification. The axis that matters is **statement freshness**, and it is orthogonal to the axis the synthesis measured.

This means: the transform is real and cheap to operate, but the synthesis's orthogonality claim **survives** — see §4 for why refutation condition 2 is *not* met.

---

## 1. The mechanism is replay protection, which is freshness binding

The grounded instance is not in the ZK literature at all — it is in authentication, where the same transformation is already standard and already documented.

CompTIA Security+ SY0-501 p.109 names the countermeasure set for replay: *"packet sequencing, time stamps, challenge-response, and ephemeral session encryption."* The concrete mechanism appears at PowerShell Automation for Cybersecurity p.298: under NTLMv1 the client takes the server challenge as-is and adds only a client nonce, whereas **NTLMv2 adds `client nonce + server nonce + timestamp + username + target` before hashing** — and the text is explicit that *"these additional parameters protect the conversation against a replay attack (an attack where data is repeated or delayed)."*

The transferable structure is not "use NTLMv2." It is this: **adding a verifier-supplied nonce and a validity window to the material being authenticated converts a static secret into a fresh attestation, and the security property gained is that stale material now fails closed.** A replayed NTLMv1-era response *verifies*; a replayed NTLMv2 response does not. Nothing about the verifier got cheaper or smarter — the statement it checks changed.

That is exactly the transformation Q2 asks about. Applied to verify-on-chain: if the proved statement is "prover holding secret input computed output **for challenge c at slot t**," and the chain enforces the slot window, then a silent prover produces *no valid proof at the next slot* rather than a perpetually-valid one.

---

## 2. Three regimes, and which one the sources actually describe

| Regime | Validity predicate bound to | Verdict when prover goes silent | Unavailability |
|---|---|---|---|
| **Static / cached proof** | (input, output) | `verified = true`, indefinitely | **Masked** — the synthesis's case |
| **Freshness-bound proof** | (input, output, verifier challenge, validity window) | Proof absent at slot → fails closed | **First-class** (default verdict) |
| **Freshness-bound + observed cadence** | above, plus required-attestation epoch tracking | Gap length grows monotonically | **First-class and graded** |

The source synthesis describes regime 1 and concludes orthogonality. The `zk-proofs-beyond-crypto.md` page's own examples are regime-1 examples: ERC-8126 attestation is "a ZK-proof of model compliance," ZKAgent proves "agent execution including external tool interactions," ZKML proves a model "produced an output." Every one of those is a predicate over a completed computation. **None of them mentions a validity window, a challenge, or an epoch.** That absence in the grounded source is the finding, not an oversight in the synthesis.

---

## 3. The monotonic-degradation connection is free, and it is the part that answers the mesh report

The mesh field report's metric is monotonic degradation under single-point failure. Regime 3 produces it **without any extra protocol traffic**, by piggybacking on attestations the system is already required to produce.

Software Architecture in Practice 4e §4.2 p.76 supplies both halves: the piggybacking principle (*"transport and processing overhead can be reduced by piggybacking heartbeat messages onto other control messages being exchanged"*), and the caveat that every timer-based variant here (*"Ping/echo requires a time threshold to be set"*) presumes a defensible threshold. The verifier tracks the last accepted attestation epoch and compares it against the current shared slot. The gap is derivable from the attestation stream it already requires, and it degrades monotonically under continued silence — the mesh metric, computed at the verification layer.

**The honest limit on "free":** this holds only when a required-attestation cadence already exists for other reasons. If the system has no natural cadence, introducing one *is* a heartbeat, and the no-extra-cost claim fails. I am not claiming otherwise.

---

## 4. Why this refines the synthesis rather than refuting it

The synthesis registered three refutation conditions. Being precise matters here, because it is tempting to overclaim:

- **Condition 1** — *"any single verification implementation achieves both provable statement-correctness AND detection of availability/montimonic degradation."* **Not met.** Freshness-bound attestation achieves detection of *absence*, not of availability, and it does so by weakening what is proved (correctness now holds only within a window).
- **Condition 2** — *"a reduction in verifier cost itself enables detection."* **Not met, and this is the load-bearing negative.** Nothing in §1–§3 is a cost effect. A sub-millisecond verifier bound to a static statement is still blind; an expensive verifier bound to a fresh challenge detects nothing extra. **Verifier-cost reduction buys no availability observability.** The orthogonality claim stands exactly as written.
- **Condition 3** — the empirical stale-cached-proof observation. **Unaffected**, and in fact regime 1 predicts it: cached proofs keep verifying.

So the correct bookkeeping is: the synthesis is **right about cost**, and this page adds an axis it did not measure. That is a refinement, not a refutation, and recording it as a refutation would be the failure mode.

---

## 5. The irreducible floor — and it lands exactly on the mesh substrate

Freshness binding relocates the external dependency. It does not remove it. Two limits are hard.

**Limit 1 — absence is not a cause.** The verifier learns "no fresh attestation this slot." It cannot distinguish *prover dead* from *path broken* from *verifier partitioned from everything*. Think Distributed Systems §3.3.4 p.70 records the framing directly: Chandra and Toueg's unreliable failure detectors maintain *"a list of those it currently suspects to have crashed"* — suspicion, not knowledge — and the section closes on the point that *"we must detect complete unavailability,"* the case a local witness cannot see. The same page separates **permanent** failures (expired certificate; *"requires manual intervention"*) from **intermittent** ones (outdated routing table; *"autorepairs after some delay"*). A verifier observing absence sees one signal and cannot classify between them — so it cannot tell an operator whether to wait or to intervene.

**Limit 2 — in the mesh case, the timer that would normally help is unjustifiable.** This is the sharpest grounding I found, and it cuts against the naive version of this answer. arXiv **cs/0701015** (Sens, Arantes, Bouillaguet, Martin, Greve — abstract verified this cycle via `arxiv.get_abstract`) is about failure detection in *dynamic networks such as MANETs*, and states that most implementations assume full connectivity and a known node count, and are *"usually timer-based while in dynamic networks there is no upper bound for communication delays since nodes can move."* Their contribution is a detector that *"does not rely on timers."*

Read against the mesh field report: a sole-gateway off-grid mesh is precisely a network with no defensible delay bound. So the textbook route to first-class unavailability — pick a timeout — is unavailable on exactly the substrate the question is about. Freshness binding survives this only by moving the time reference to something shared (the chain's slot counter). **When the mesh has no chain connectivity, there is no shared time reference, and therefore no timer-free first-class unavailability detection.** The residue is not an implementation gap; it is structural.

---

## 6. Detection is not tolerance — the SPOF survives

The synthesis carried forward the safety/liveness distinction (Think Distributed Systems Ch.3, "Failure tolerance"): a system can be **safe but not live**, and *nonmasking* failure tolerance requires a recovery mechanism that moves an illegal state back to a legal one.

Freshness binding improves the *safe-but-not-live* case to *safe-and-observably-not-live*. It does not add a recovery mechanism. A sole-gateway mesh with perfect unavailability detection still has one gateway, and the detection makes its collapse **visible**, not **monotonic in the tolerance sense** and not **recovered**. Conflating detection with tolerance would be the second failure mode on this page — the first being claiming the synthesis was refuted.

---

## 7. Refutation and falsification specs (held as specs — no numbers fabricated)

These are the observations that would break this page. None was run this cycle.

1. **AB-1 (the transform does the work):** implement a freshness-bound attestation and a static attestation over the same computation in the same deployment; kill the prover. Predicted: static returns `verified=true` throughout; freshness-bound fails closed within one validity window. If the static one also fails, the mechanism is not freshness binding.
2. **AB-2 (cost independence):** hold the statement fixed and vary verifier cost across an order of magnitude. Predicted: zero change in unavailability observability. A change refutes §4 and *would* refute the synthesis's condition 2.
3. **AB-3 (the floor is real):** run the freshness-bound verifier on a mesh with no shared time reference. Predicted: detection degrades to indistinguishable-from-partition, per cs/0701015's no-delay-bound condition. If timer-free first-class detection survives there, §5 Limit 2 is wrong.
4. **AB-4 (cadence cost):** measure whether a natural attestation cadence exists. If none does, §3's "free" claim fails and the mechanism is a heartbeat with extra steps.

Promotion to STABLE requires at least AB-1 and AB-2 executed. Until then this is a structural claim.

---

## Cross-domain connections

| Connection | Mechanism |
|---|---|
| `radio-mesh-offgrid-comms.md` | Same substrate: no delay bound ⇒ timers unjustifiable ⇒ freshness needs a shared time reference the mesh may not have |
| Entity resolution / composite trust fusion | A cached high-confidence link is the ER analogue of a cached proof: correct-looking, stale, and indistinguishable from fresh without a validity window |
| `2026-09-22_partition-saturation-diagnostic-cross-substrate` | The per-partition divergence diagnostic is the graded-gap signal in different vocabulary |
| Cognitive Defense — Silence Detection | "Failed queries are evidence" is the operational form of *absence as signal*; this page gives it a cryptographic validity predicate |
| Time-domained verification (Kestrel design brief, 2026-06-03) | `max_plausible_age_hours` is a *volatility-class* validity window; the same axis, applied to claims instead of proofs |

---

## Honest status

- **Library availability decided this cycle** by calling `list_collections` with **empty args**: `humble_bundle` UP, 526 books / 878,152 chunks. `search_library` available and used.
- **Grounded this cycle, retrieved directly:** Think Distributed Systems §3.3.4 p.70; Software Architecture in Practice 4e §4.2 p.76; CompTIA Security+ SY0-501 p.109; PowerShell Automation for Cybersecurity p.298. Chandra & Toueg cited *as quoted within* the Think Distributed Systems passage, not read at source.
- **arXiv cs/0701015 abstract verified** via `arxiv.get_abstract`. No other arXiv ID is cited; IDs carried in recalled memories were deliberately **not** promoted to citations.
- **Not done:** no implementation, no measurement, no detection-latency figure. §7 is a specification, not a result.
- **DRAFT retained** pending AB-1 and AB-2.
