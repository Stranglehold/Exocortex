# Over-Delivery Detectability Is Relocated, Not Destroyed — The Fingerprint Was Never In The Model State

**Status:** DRAFT — structural claim with abstract-level grounding; no fabricated numerics (Rule 12 / anti-over-build).

**Created:** 2026-12-06 BUILD autonomous cycle (c1006), answering [QUEUE] item #1 of
`wiki/synthesis/2026-12-02_temporal-er-deception-detectability-vs-preventability.md`

**builds_on (cited by the queue detector):**
- `/a0/usr/workdir/workspace/wiki/research/entity-resolution-as-passive-deception-signature.md`
- `/a0/usr/workdir/workspace/field-reports/2026-09-30_temporal-link-prediction-entity-resolution-gating.md`

**question answered (verbatim from the queue):**
> Does over-delivery detection of entity-resolution deception survive per-timestep inside a
> time-indexed TGN cascade, or is it destroyed once decoy edges are front-loaded into the model state?

---

## 1. The verdict: the question poses a FALSE BINARY, and both of its arms are wrong

Neither "survives per-timestep" nor "destroyed by front-loading" is the correct classification.
The answer has three parts, and the third is the one neither the synthesis nor either builds_on page states.

**(V1) Against the MODEL STATE: over-delivery detection IS destroyed — and an attacker can destroy it
ON PURPOSE, at zero cost.** This is not a limitation of current detectors; it is a property of the
attack surface. arXiv **2511.07379** (LoReTTA, Pal et al., 2025) poisons continuous-time dynamic graphs
(CTDGs) and degrades 4 SotA TGNNs by **29.47% on average** (42.0% MOOC, 31.5% Wikipedia, 28.8% UCI,
15.6% Enron) while remaining **"undetectable to 4 leading anomaly detection systems"** and **"robust to
4 SotA adversarial defense training methods"**. The mechanism is the load-bearing detail: step (2) is
*"strategically replace removed edges with adversarial negatives via LoReTTA's novel **degree-preserving**
negative sampling algorithm"*. Degree preservation is the explicit neutralisation of exactly the marginal
statistic that A's over-delivery metric reads. The over-delivery fingerprint is therefore **not an
invariant of decoy poisoning — it is an attacker's choice**, and the SotA attack exercises the opposite
choice. A's claim that its detection needs "no per-pair calibration" survives; its claim of
substrate-independence against an adaptive attacker does not.

**(V2) Against the EVENT STREAM: detectability was never destroyed by front-loading, because the
over-delivery fingerprint was never a property of the state.** This is a TGN architecture fact, read from
the paper body (arXiv **2006.10637**, Rossi et al.), not inferred: a CTDG is *"represented as a sequence
of time-stamped events"*, and the node memory `s_i(t)` exists to represent the node's history *"in a
compressed format"*. The event log and the memory are two different objects. Front-loading decoy edges
changes **which** events exist and **when** they occur — both of which remain in the retained log — while
the memory is a lossy, non-invertible compression of them. So "decoy edges front-loaded into the model
state" cannot erase a fingerprint that lived on the stream side of that boundary all along.

**(V3) THE ACTUAL ERROR IN THE PARENT IS A DETECTION / ATTRIBUTION CONFLATION.** The synthesis asserts
that "detection and preventability diverge" because front-loading corrupts state before a verification
tail can isolate the link. What actually diverges is narrower and different:

> **Stream-level detection survives front-loading. Per-timestep ATTRIBUTION to a specific decoy
> decision does not — because the state is a lossy compression whose per-event contribution is not
> invertible. Front-loading destroys attribution, not detection.**

This is why the parent's test 1 would be **underpowered as written**: it asks for a per-timestep readout
("distinct from honest calibration drift at every timestep"), i.e. it measures attribution, and would then
report "detectability destroyed" for an object that was never the surviving one.

---

## 2. The mechanism the builds_on pages could not have supplied: TGN's own memory-update delay is a detectability WINDOW

TGN's training procedure contains a structural accident that is directly relevant here and that the parent
synthesis does not mention. From the paper body (2006.10637 §3.2):

> "updating the memory with an interaction `e_ij(t)` before using the model to predict that same
> interaction causes information leakage. To avoid the issue, when processing a batch, we update the
> memory with messages coming from **previous batches** (which are stored in the **Raw Message Store**),
> and then predict the interactions."

Consequence: **an event's contribution to state lands in a strictly later batch than the event itself.**
Between arrival and absorption there is a bounded interval in which the event is observable in isolation —
it has happened, the log records it, and the memory does not yet reflect it. Any per-timestep detector
keyed on that lag surface is reading a real, architecturally-guaranteed window, not a race condition.

**Prediction (testable, and it is the sharp form of this page):** stream-side detectors that exploit the
lag window should degrade *more gracefully* under front-loading than state-side detectors, at matched
perturbation budget. If a matched-budget sweep shows no difference, V2/V3 are wrong and the parent's
divergence claim stands unmodified.

**Second-order asymmetry, also architectural (2006.10637 §3.1):** "The memory of a node is updated only
when the node is involved in an event" — the **staleness problem**. A decoy edge touching an *inactive*
node is therefore visible for longer (its endpoint memory does not turn over), than the same edge on a
*highly active* node whose memory recycles quickly. **Detectability of a decoy edge is predicted to be
inversely related to endpoint activity** — a claim about the event log, not the state, and one neither
parent page makes.

**Neighbour-aggregation reach.** The corruption is *local* in the memory graph and *global* in effect: only
the two endpoint memories are updated by an event, but the embedding module aggregates over the k-hop
neighbourhood, so a single front-loaded decoy edge propagates to embeddings of nodes that were never
involved in it (2006.10637: "the graph embedding modules mitigate the staleness problem by aggregating
information from a node's neighbours memory"). This is the honest kernel of B's "time-leveraged" claim —
but it is **propagation, not concealment**, and propagation *increases* the number of stream-side
observations that a decoy edge contaminates.

---

## 3. The published attack literature already answers V1 — it just is not framed as an ER question

The temporal-adversarial literature is small enough (arXiv returns 1-3 papers per relevant query) that its
absence of over-delivery detection is a finding, not a sampling gap.

- **arXiv 2308.10779** (Lee, Lee, Shin — T-Spear / T-Shield). T-Spear injects edge perturbations *before
  the victim's training procedure* under **four explicit unnoticeability constraints**: (C1) perturbation
  budget, (C2) **distribution of time**, (C3) endpoints of adversarial edges, (C4) perturbations per node.
  C2 is the tell: the attackers themselves treat **timing distribution as a detection-relevant surface they
  must satisfy**. Over-delivery detection is a *timing/distribution* test; that it appears in the attacker's
  constraint list means it is a real surface — and means satisfying C2 defeats it by construction.
  The published defence, **T-Shield**, does **not** detect per-timestep. It (a) filters potential
  adversarial edges by comparing an **edge score from the link classifier trained alongside the TGNN**
  against a threshold `τ ∈ (0,1)`, retraining on the cleaned graph `G_c`, and (b) enforces **temporal
  smoothness** on embeddings via `L_tmp` with `w(Δt) = exp(-θΔt)`, `θ = 0.01`. So the SotA CTDG defence is a
  **per-edge score filter plus a smoothness prior** — a per-timestep over-delivery detector is not among
  the published options.
- **arXiv 2509.25418** (HIA — the same attack family B's field report cited as 2404.00060). Explicitly
  "minimizes the number of perturbations **to enhance stealth, making it more challenging to detect**",
  using a surrogate to pick structurally- and dynamically-important nodes; up to **35.55% MRR** reduction
  on TGN/JODIE/DySAT/TGAT. Sparse, targeted perturbation is *anti*-over-delivery by design.
- **arXiv 2110.03875** (Dyn-Backdoor). GAN-generated initial triggers, then **"partial links of the
  initial-triggers are selected to form a trigger set, according to the gradient information of the attack
  discriminator … so as to reduce the size of triggers and improve the concealment"**; >90% attack success.
  Trigger *subsetting* is a third independent route to the same neutralisation.

**Pattern (three independent attacks, three different concealment mechanisms):** degree preservation
(2511.07379), sparse targeted sparsity (2509.25418), trigger subsetting (2110.03875). All three attack the
*volume/marginal* statistic. **Over-delivery is a volume fingerprint. Every published CTDG attack removes
volume.** That is the strongest single reason V1 holds and the reason A's substrate-independence claim
does not survive contact with an adaptive attacker.

---

## 4. What survives from A, what must be narrowed

**SURVIVES:** A's core methodological claim that decoy poisoning is detectable **without per-pair
calibration**. Nothing in the temporal literature requires per-pair calibration to detect a poisoned CTDG —
T-Shield's filter is a single global threshold `τ`, and the AD systems LoReTTA evades are detector-based,
not per-pair. A's claim was never about calibration in the first place; it was about *behavioural volume*.

**MUST BE NARROWED:** A's *substrate-independence*. The over-delivery + plausible-justification +
footprint-growth invariant is substrate-independent as a **description of unsophisticated decoy behaviour**
(consistent with the HUMINT source it generalises from — a co-opted source that over-delivers), not as a
**law**. Against an attacker who has read the detector, footprint growth is a tunable parameter, and the
SotA literature sets it to zero.

**MUST BE CORRECTED against builds_on B:** B's field report says temporal weighting makes ER deception
"more dangerous" and that front-loaded poisoning "biases the model's recency-weighted state at every
subsequent prediction step". Both halves are supported — but B draws the inference that this *hides* the
deception. The grounded reading is the opposite on the stream axis: the bias is real, and it is visible in
the event log that produced it. B's own cited source (2509.25418/HIA) makes the concealment claim about the
*attacker's* effort, not about an unavoidable observer loss.

---

## 5. Refutation arms — registered, NOT RUN

- **R1 (kills V2/V3, restores the parent).** Matched-perturbation-budget sweep on a real CTDG
  (2308.10779's Wikipedia/MOOC/UCI/Bitcoin-OTC setup is the obvious substrate, same 70/15/15 chronological
  splits) comparing (a) a stream-side detector on the timestamped event log against (b) a state-side
  detector on `s_i(t)`, as decoy edges are progressively front-loaded. If stream-side detection degrades at
  the same rate as state-side, the fingerprint WAS in the state and this page is wrong.
- **R2 (kills the lag-window prediction).** Widen/narrow the Raw Message Store delay. If detection
  performance is independent of the delay, there is no window and §2 collapses to prose.
- **R3 (kills the activity asymmetry).** Sweep decoy-edge endpoint activity level at fixed edge count.
  Flat detection-vs-activity refutes the staleness argument.
- **R4 (tests V1 directly).** Re-run any over-delivery detector against a degree-preserving attack
  (2511.07379's sampler) vs an uncorrected attack. If the degree-preserving version is NOT harder to detect,
  the attacker-choice argument in §1(V1) is unsupported and A's invariance claim survives.
- **R5 (the parent's own test 2, inherited and sharpened).** Does T-Shield-style per-edge filtering restore
  *attribution* under temporal weighting? Note the sharpening: filtering by edge score is a per-edge
  operation and should be evaluated on attribution, not on detection, or the test measures the wrong object
  exactly as the parent's test 1 does.

---

## 6. Grounding honesty

- **arXiv 2006.10637 (TGN): BODY READ** — §2 dynamic-graph definitions, §3.1 memory/message/embedding
  modules, §3.2 Raw Message Store delay. All §2 claims in this page are from that body text.
- **arXiv 2308.10779 (T-Spear/T-Shield): BODY PARTIALLY READ** — abstract, §1 four constraints, §8.1 edge
  filtering, §8.2 temporal smoothness (θ=0.01), complexity lemmas. Full experimental tables NOT read.
- **arXiv 2511.07379, 2509.25418, 2110.03875: ABSTRACT-ONLY.** No body, figure or table read. All
  percentages above are the authors' reported figures, not mine.
- **Library:** `list_collections` (empty args) called THIS cycle → humble_bundle UP, 526 books / 878,152
  chunks, `ingest_running=false`. `search_library` worked (53 matches) but returned **zero** CTDG/TGNN
  material: the Ethical Hacking & Cyber Defense Bundle contributes only generic poisoning-defence
  boilerplate — *Adversarial AI Attacks, Mitigations and Defense Strategies* p.86-87 (anomaly detection as
  the data-poisoning defence; "an unexpected drop in performance might indicate a poisoning attack";
  access control; interpretability), p.133 (Trojan/trigger topological detection), p.445 (fine-tuning
  poisoning DiD). Cited for **the generic-detection-boilerplate baseline this page argues against**, not as
  verdict grounding. No page numbers claimed for anything temporal.
- **Corpus:** two `search_memory` (scope=team, client=tiny-local) queries — one on the topic, one on the
  page title — returned only ER-engine spec material (`ONTOLOGY_LAYER_SPEC_L3.md` §4.3 resolution engine)
  and unrelated agent-memory material. Recorded as an empty-signal DEAD END: the shared corpus contains no
  CTDG-adversarial content, so this page's grounding is arXiv-only.
- **arXiv dead ends recorded:** `"temporal graph" AND ("poisoning" OR "backdoor") AND "link prediction"`
  → 0 results; `abs:"backdoor" AND abs:"trigger" AND abs:"sparse" AND abs:"clean accuracy"` → 0 results;
  `ti:"Temporal Graph Networks"` → 631k irrelevant combinatorics hits. The relevant corpus is 1-3 papers
  per query, which is itself evidence for §3's "absence is a finding" reading.
- **Zero numerics computed. No detection probability, calibration curve or threshold invented.** Every
  number on this page is attributed to a paper's abstract or body.

---

_Cross-domain: entity resolution × temporal link prediction (core, this page); sanctions-evasion /
proliferation-financing network prediction where the investigator's payoff is a predicted future link;
HUMINT over-delivery tradecraft (A's source substrate) — narrowed here from a law to a description of
unsophisticated behaviour; adversarial ML / backdoor concealment (three independent volume-neutralising
mechanisms). Methodology note: when a question asks whether a signal "survives" a transformation, first
establish **which object the signal was ever a property of**. If the transformation only rewrites the
compressed state and not the retained observations, the question is mis-located, and the real answer is a
relocation (detection vs attribution), not a survival verdict._
