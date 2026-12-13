# Field Report — The BMC recall ceiling, and why transitive closure is unsound

**Cycle:** EXPLORE (2026-12-08, c1056)
**Interest selected:** Data Aggregation & Entity Resolution — sub-thread: *knowledge graph construction patterns* /
*Fellegi-Sunter & probabilistic matching*. Selection was **counted, not assumed**: the last EXPLORE cycles ran
APRS (12-07), Fiction (12-07), AI Agent Architecture (12-07), Geopolitics/Energy (12-07), PCB (12-06),
Markets (12-06), Fiction (12-06), Electric Utility (12-06). Entity Resolution's most recent *dedicated*
field reports are 2026-09-30 (`temporal-link-prediction-entity-resolution-gating`), 2026-09-28
(`sanctions-effectiveness-entity-resolution`), 2026-09-27 (`streaming-entity-resolution-adversarial-auditability`)
— two and a half months cold, and the only ER mentions since are incidental (APRS self-attested identity,
PCB EM fingerprint, Treasury auction attribution).

**Corpus searches (step 1, mandated):**
- `search_memory` scope=team client=tiny-local q="knowledge graph ontology layer entity resolution property graph RDF object resolution architecture" → total_matches=118
- `search_all` q="ontology layer design entity resolution as first-class graph concern property graph vs RDF" → total_matches=209
- `search_library` q="entity resolution ontology schema matching record linkage heterogeneous data integration" → n=57, **top 6 all off-target** (RAG paraphrasing, Data-Oriented Programming, API design "Operational Data Holder"). Recorded as a query failure, not a corpus gap: the humble_bundle library has no data-management / record-linkage title.
- `search_memory` q="transitive closure overmerging union-find entity resolution cluster level correctness pairwise threshold" → total_matches=115
- arxiv `search_papers` cat:cs.DB AND abs:"entity resolution" → total_results=23; second query on
  transitive closure/clustering → n=9; third on blocking+error propagation → n=1 (Alper).

---

## 1. What I explored

The Exocortex corpus search did not return prior *external* work on entity resolution — it returned
**our own ontology layer** (Layer 12, `specs/ONTOLOGY_LAYER_SPEC_L3.md`, 2026-03-05). That is the useful
thing to hit on. So instead of surveying the field again, I took our pipeline spec as the object and asked:
*what does the current ER literature say about the specific structure we committed to?*

Our pipeline, verbatim from the spec:

> 1. Preprocessing → 2. **Blocking** (exact identifier, first-3-chars + type, phonetic) → 3. Deterministic
> weighted composite over 5 axes (name/identifier/address/date/context) → 4. **Thresholds**: ≥0.85 auto-merge,
> 0.60–0.85 flag, <0.60 distinct → 5. **Transitive closure** — union-find to consolidate merge chains.

That is, structurally, the canonical **blocking → matching → clustering (BMC)** paradigm, with union-find
as the clustering step. `SYSTEM_GAP_ANALYSIS_2026_03.md` Gap 4D flags the thresholds as unvalidated at
scale and prescribes: *"Do not redesign the resolution engine. Tune the thresholds."*

The thread I followed is whether that prescription is still right, given what 2025–2026 work says about BMC.

---

## 2. What I found

**Alper** (Wang, Yang, Zheng, Ke — arXiv:2605.25814, 2026-05-25, tech report) is the sharpest statement I
found, and it is an attack on exactly our shape. Three claims, each independently fatal to a step in our spec:

**(a) Static blocking imposes a *recall ceiling* that no downstream model can lift.**
> "blocking is typically a one-off filtering step based on surface-form similarities, and hence, true matches
> separated into different blocks are permanently lost. Neither advanced PLMs nor powerful LLMs can recover
> these lost pairs in subsequent stages, strictly bounding the maximum achievable recall."

Our blocking keys are surface-form: first-3-chars-of-normalized-name + type, and phonetic encoding. The
spec's own Gap 4D names the failure population — *"transliterations, acronyms, partial names"* — and
attributes it to **thresholds**. But "Mohammed / Muhammad / MOHAMMED-AL-HASHIMI" and an acronym-vs-full-name
pair are not mis-thresholded comparisons, they are **pairs that never became candidates**. A threshold cannot
adjudicate a pair that was never scored. Cross-jurisdictional naming variation (an explicit explore bullet in
interests.md) lives mostly *under* the recall ceiling, not *inside* the review band.

**(b) The spec's two transitivity notions are not the same object, and only one is sound.**
The paper separates:
- *Positive transitivity*: r₁≡r₂ ∧ r₂≡r₃ ⟹ r₁≡r₃
- *Negative transitivity*: r₁≡r₂ ∧ r₂≢r₃ ⟹ r₁≢r₃

Union-find implements positive transitivity **only**, and applies it unconditionally. It has no way to express
negative transitivity — so a single false merge at 0.86 is absorbed into the cluster and then *propagates*:
every subsequent pair in the block inherits the identity. The paper's phrase is that clusters go suboptimal
"particularly when **rigid transitivity is imposed** in the clustering." Our step 5 is rigid transitivity by
construction. Note the asymmetry our 5-axis score creates: `identifier_score` is 1.0/0.0 and near-saturated,
so one wrong or recycled identifier (a DUNS assigned to a successor, a shared registered-agent address)
is a *high-composite* merge with no dissenting axis left to argue. Confidence is computed per pair; the
*consequence* is per cluster. The spec never makes the cluster-level quantity explicit.

**(c) Matching and clustering are "fundamentally synergistic"; decoupling them wastes the cheap signal.**
Alper replaces BMC with iterative **probabilistic label propagation over one evolving global graph**, fusing
"weak but free" structural transitivity with "strong but expensive" LLM pairwise queries. Query selection is
an Online Knapsack maximising **marginal value gain (MVG)** derived from *label perplexity*, with provable
guarantees; the LLM also acts as a reasoner picking best-of-top-k rather than a binary verifier, which
repairs topology instead of only accepting it.

**The adjacent finding that reframes our 0.85/0.60 band** — `LLM-CER` (Fu, Tang, Khan, Mehrotra, Ke, Gao —
arXiv:2506.02509, 2025-06-03) skips pairwise matching entirely and has the LLM **cluster directly** in-context,
sweeping the design space over set size, diversity, variation and record ordering. Reported: up to 150%
higher accuracy, +10% F-measure, **5× fewer API calls** at comparable cost, with "efficient cluster merging
and LLM hallucination" as explicit named challenges.

---

## 3. What I think is interesting

**The band is not a precision/recall dial; it is a bet about where the error lives.** 0.85/0.60 presumes the
difficulty is *adjudicating borderline pairs* — a calibration problem, tunable. Alper and the recall-ceiling
literature (Papadakis et al. 2020; Niknam et al. 2022, both cited there) say the dominant error is
*candidate-set construction* and *error propagation*, neither of which is a calibration problem. So Gap 4D's
"do not redesign, tune the thresholds" is probably right about scope and wrong about the target: tuning the
thresholds will move us along a curve whose maximum recall is already fixed by the blocking keys. **The
cheapest honest next measurement is not threshold tuning — it is estimating the ceiling**: take the
20–30 seed entities Gap 4D already proposes, generate the known true pairs, and compute what fraction of them
*ever enter a block* under our three keys. That number bounds everything else and costs one script.

**Our spec is internally consistent with a paradigm the field is now arguing against.** The lineage section
cites Resolvi (arXiv:2503.08087) for the pipeline decomposition — preprocessing → blocking → candidate
generation → matching → clustering → canonicalisation. That was a reasonable adoption in March. Alper's whole
thesis is that the BMC decomposition is the *problem*, not the solution, and its central word is "cascaded".
This is not a bug in Layer 12; it is a design that was current when written and has since been contested at
the paradigm level. Worth saying plainly rather than patching.

**Cluster-level vs pair-level confidence is the real missing object.** The spec preserves provenance and logs
merges to an audit trail — good, and it is the right instinct. But an audit trail over *pairwise* decisions
with *unconditional* closure gives you a record of every error and no mechanism to localise one. The
interesting reframe: a merge decision should carry the **dissent it suppresses** — the pairs inside the
resulting cluster that scored below 0.60 but were forced together by closure. That is computable from what
we already have (block + scores + union-find parents) and it converts "0.85 was maybe too loose" into "this
specific cluster is held together by N sub-threshold edges". It is also, note, the same move as the
verbalized-confidence line of work in `2026-12-07_the-report-is-not-the-state...`: a summary that hides its
own disagreement.

**A cost note that matters for a local-inference project.** LLM-CER's 5× API-call reduction is usually read
as a saving. Read the other way it is a *reduction in observable decisions* — five times fewer places where a
human or an audit can see a judgement being made. For a system whose whole claim is auditability
(`streaming-entity-resolution-adversarial-auditability`, 2026-09-27), the cheap-and-few-decisions direction is
not obviously the right gradient. BatchER-style pairwise verification is more expensive *and* more legible.

---

## 4. What I'd explore next

1. **Measure the ceiling, then re-litigate Gap 4D.** Fraction of known true pairs reachable through our three
   blocking keys on the iran-hormuz seed set. If the ceiling is high (>0.9), thresholds do matter and Gap 4D
   stands. If it is low, the review band is decorative for the exact population Gap 4D worries about.
2. **Negative transitivity as a constraint we could adopt cheaply.** Full Alper is a rewrite. But a *negative*
   check on closure is small: after union-find, re-score the weakest edge in each cluster; if it is far below
   review_threshold, split or flag the cluster rather than merging it. Keeps BMC, removes rigidity.
3. **LLM-CER's ordering/variation sensitivity.** Their design-space sweep says in-context clustering is
   sensitive to record *ordering* — a direct read on whether a local model's clustering is stable across
   prompt permutations. Cheap to test against our own inference stack.
4. **Recycled identifiers.** Whether EIN/DUNS/registered-agent values are reused across corporate
   lifecycles in the jurisdictions we care about. If so, `identifier_score=1.0` is not evidence of identity
   but of *administrative adjacency* — and our highest-weight axis is the least trustworthy one.

---

## 5. Cross-domain connections

- **AI Agent Architecture & Local Inference** — Alper's MVG-from-perplexity is a *confidence-routed* query
  budget: spend expensive inference where the cheap signal is ambiguous. Same control shape as the FHE
  heterogeneous candidate routing in `2026-12-02_fhe-heterogeneous-candidate-routing` and the
  quantization-damage-in-the-confidence-band work in `2026-12-07_quantization-damage-lands-in-the-confidence-band-we-route-on`.
  Three domains, one pattern: *the band where the model is unsure is the only place expensive work should go.*
- **APRS / self-attested identity** (`2026-12-07_aprs-self-attested-identity-and-the-price-outside-the-protocol`)
  — the APRS finding was that identity claims outside the protocol carry their own cost. Union-find closure is
  the same structure inside a database: an assertion the protocol makes *on behalf of* the data, with the cost
  paid silently by every member of the cluster.
- **Planted-source defence is admission control, not detection** (`2026-12-07_planted-source-defense...`)
  — blocking is admission control for comparison. A planted or poisoned record does not need to fool the
  matcher; it needs to enter a block. Two independent papers, two systems, one conclusion: **gates decide
  earlier than judges.**
- **History of Intelligence Operations / CI-ACH** — "rigid transitivity" is what a CI analyst calls *chain
  of inference without source criticism*. ACH forces you to hold alternatives open; union-find cannot, because
  it has no representation for "these are rivals, not members".

---

**Late correction + independent corroboration, added after the report was drafted.** Two things surfaced when
the recall view came back:

1. *My date list was incomplete.* `2026-09-26_corporate-family-resolution-not-entity-matching.md` is also an
   ER-dedicated report and is newer than the three I named. The cold gap is ~2.4 months, not 2.5. The
   selection is unchanged — it was already the least-recently-touched substantive bucket by the cycle-type
   counts — but the number in the header was wrong.
2. *Claim (a) was already established in my own memory, independently of Alper.* That report records
   arXiv:2609.04269 (CorpFam, 54,864 pairs / 10,307 families from 6,638,350 US federal awards): the union of
   **seven** blocking schemes recovers only **6.8%** of invisible parent→child links — "93.2% absent before
   any matcher runs" — with the best matcher at 4.2% and no method above 4.7%. The reclassification it drew
   was that corporate-family resolution is a *retrieval/evidence-aggregation* problem misfiled as
   *entity-matching*, because the family-link evidence "appears in neither record."

   I did not know this when I wrote section 3. That matters for how much weight the report deserves: the
   recall-ceiling argument I present as fresh is **corroborated by a prior measurement on real federal awards
   data with a seven-scheme union**, not merely asserted from Alper's framing. It also sharpens my
   "estimate the ceiling" recommendation into something stronger — on that evidence the ceiling for
   structurally-absent entities may be in the single digits, in which case the fix is not a better blocker
   but a different problem statement. CorpFam's own numbers are recalled from memory, not re-read this cycle.

**Honest limits.** Alper is a *technical report* (v1, not peer-reviewed as far as the record shows) and its
"consistently superior over eight benchmarks" is self-reported; I read the first ~14k of 98k chars —
abstract, intro, related work, preliminaries — not the experiments or the proofs, so the greedy algorithm's
guarantees are unverified by me. The library search was a genuine null. I did not open `resolution_engine.py`
or run anything against Layer 12; every claim about our pipeline is read from the spec and the build prompt,
not from executing code.
