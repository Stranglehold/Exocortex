# Per-Unit Precision ↔ Whole-System Attribution Invertibility Is Axis-Conditional, Not Universal

**Status:** DRAFT — the *framing* is resolved by structural argument; no AB arm has been run and no numeric is asserted (Rule 12 / anti-over-build).
**Date:** 2026-12-06 BUILD cycle.

**Queue source (answered here):** `wiki/synthesis/2026-09-30_chiplet-package-attribution-vs-passive-sigint-trace-graph.md`
> *"Across semiconductor supply-chain (customs/export-license/shipping-manifest) and AI-infrastructure passive-SIGINT trace graphs, does per-unit resolution precision trade off invertibly against whole-system attribution confidence at matched coupling?"*

**builds_on (both):**
`/a0/usr/workdir/workspace/wiki/research/entity-resolution-as-passive-deception-signature.md`
`/a0/usr/workdir/workspace/wiki/synthesis/2026-09-30_chiplet-package-attribution-vs-passive-sigint-trace-graph.md`

---

## Answer

**No — not invertibly as the question is posed. Invertibility is conditional on a property the question does not name: the independence of the recording axes. And the two substrates it names fall on OPPOSITE sides of that condition.**

The parent synthesis asserted a *single* invertible tradeoff universal to both domains. That is wrong in its generality, but the narrowing is not a refutation — it identifies the exact condition under which the parent holds, and shows the semiconductor substrate the question leads with is the **counterexample case**, not the confirming case.

| | semiconductor supply chain | passive-SIGINT trace graph |
|---|---|---|
| recording regimes | **three**, filed by parties with different (partly adversarial) incentives: importing-state customs, exporting-state export-licence, carrier manifest | **one** — the collector's own instrumentation |
| error correlation across regimes | breakable (quasi-independent) | correlated by construction (shared sensor, calibration, intercept geometry) |
| invertible trade? | **no** — simultaneous gain reachable | **yes** — this is where the parent invariant actually holds |

---

## 1. Variable separation (the framing audit)

The question bundles three distinct quantities. They have different governors, so "invertible" cannot be answered before they are separated:

| | per-unit resolution precision | whole-system attribution confidence | coupling |
|---|---|---|---|
| what it is | pairwise/link-level: does record *r* resolve to the correct entity node | cluster/graph-level: is the attribution of *this chiplet package* / *this agent↔infra edge* correct | how much the graph-level estimate is a function of the *same* links the precision figure measures |
| governed by | matching stage: features, identifiers, threshold | clustering / transitive-closure stage + **error correlation** across links | — |
| stage at which it is fixed | match time | closure + aggregation time |

The synthesis's own builds_on page supplies the mechanism for why these are different stages. `wiki/research/entity-resolution-as-passive-deception-signature.md` locates the failure in the **verification tail** — "high-confidence-wrong links that survive into the candidate set as a calibration defect." A defect at the *candidate-set* layer is not a defect at the *closure* layer, and the two are not inverse images of one another.

The team's own L3 spec makes the stage split concrete: `specs/ONTOLOGY_LAYER_SPEC_L3.md` §4.3 (shared Exocortex corpus, retrieved this cycle) routes candidates through three bands — `merge_threshold` 0.85 auto-merge, `review_threshold` 0.60 flag, below distinct — and then applies **"TRANSITIVE CLOSURE: If A merged with B, and B merged with C → A, B, C are same entity. Apply after all pairwise merges to catch chains."** Closure is applied *after* pairwise scoring, over a set the pairwise score never saw. Per-unit precision is a statement about the pre-closure pairs; whole-attribution confidence is a statement about the post-closure graph. There is no bijection between them, because closure is not an injective map on link errors.

## 2. The condition invertibility actually requires

For "precision↑ ⇒ confidence↓, one-to-one" to hold, raising per-unit precision must *necessarily* cost whole-system confidence. That requires **error correlation to be preserved through aggregation**: the whole-system estimate must be dominated by the same links whose precision is being raised, with no independent evidence axis available to absorb the change.

- **Correlated errors, one axis** → the trade is real, monotone, and approximately invertible. Gaining precision removes candidates, and each removed candidate was carrying both a correct and an incorrect link; the graph loses whole-attribution support at a rate set by the correlation.
- **Decorrelated axes** → a **flat region exists**. Precision can be raised on axis 1 while whole-attribution confidence is held or raised by corroboration on axis 2. Invertibility fails; the map is not a bijection.
- **Genuinely independent corroborating axes** → **non-monotone**: both can rise together. The parent's "would refute" arm is satisfiable.

The library grounds the first case only, and grounds it as a *different object*: Geron, *Hands-On Machine Learning with Scikit-Learn and PyTorch* (humble_bundle, "Interfacing with Machine Learning by O'Reilly", §"The Precision/Recall Trade-Off", p.148) treats precision–recall as a **single-score threshold sweep** — one model, one ranking, one knob. The parent synthesis's precision↔confidence pair is **not** a threshold sweep over one score; it is two statistics over two different sets (pairs vs. closure). Importing the textbook tradeoff into this question is a category import, and it is the import that made the universal trade look self-evident. See also *Python Machine Learning Cookbook* (humble_bundle, p.118) for the precision/recall definitions themselves and *TensorFlow 2 Pocket Primer* (humble_bundle, p.142) for the confusion-matrix framing both rest on.

The ER literature states the reliability coupling as an open **tension**, not an identity: arXiv:2611.10038 (Imine, Lian & Ghazinour, 2026-11-05, *Towards a Privacy-Preserving Reliability-Aware Entity Resolution for Attributed Graphs* — abstract verified via `arxiv.get_abstract`) "highlight[s] the inherent tension between these two objectives" (reliability assessment vs. privacy preservation) and proposes a "three-level **coupled** framework." A tension between two objectives that must be *coupled* by framework design is not an invertible one-to-one law.

## 3. Semiconductor supply chain: why it is the counterexample case

The question leads with customs / export-licence / shipping-manifest. Those three record classes are filed by **different authorities with different incentives and different error generators** — an importing-state declaration, an exporting-state licence, and a carrier's transport document. That is close to the ideal of quasi-independent evidence channels, and the traceability literature treats the resulting benefit as **network-structural rather than per-unit**:

- arXiv:2104.14818 (Blaettchen, Calmon & Hall, *Traceability Technology Adoption in Supply Chain Networks* — abstract verified): "benefits obtained from traceability are **conditional on technology adoption by a subset of firms** in a product's supply chain ... an inherent supply chain effect." Traceability value is a property of *which nodes are in the graph*, not of per-link precision. Raising link precision on one edge does not move the system-level figure monotonically; seeding the right subgraph does.
- arXiv:2412.08777 (Thottungal Valapu, Saha, Krishnamachari, Menon & Guin, *Reward-based Blockchain Infrastructure for 3D IC Supply Chain Provenance* — abstract verified): the design is explicitly **dual-layer across trust zones**, with an upper-layer reputation scheme "specifically accounting for high-risk transactions that **cross** blockchain trust zones," to "establish traceability for ICs and chiplets" where "chiplet manufacturers are dispersed globally and may operate within different blockchain consortiums." Cross-zone corroboration is the independent-axis mechanism operating inside the very substrate the parent synthesis named. The shipped architecture *is* the flat region.

So the parent's own "would refute" arm — "semiconductor export controls where customs + export-licence + manifest linkage yields confident per-module supplier-node identification *and* confident whole-chiplet attribution" — is not exotic. It is the ordinary design goal of every multi-regime traceability scheme, and the field builds for it rather than trading it away. **The universal claim fails on the substrate it was constructed from.**

## 4. Passive SIGINT: where the parent invariant does hold

A passive-SIGINT trace graph has **one** recording regime. Every agent↔infra edge comes from the same collector's intercept geometry, clock, and calibration. Errors are correlated by construction, so there is no second axis to corroborate against and no flat region to exploit. Here raising per-unit precision genuinely does cost whole-attribution support — the parent's mechanism ("coarse observation cannot carry per-unit detail ⟹ escape channel necessarily aggregate-scale") is correct **on this substrate**.

This is the same two-surface structure the team has recorded before: when a detection surface hardens, the informative surface migrates. It does not follow that the trade is universal; it follows that the trade is **axis-dependent**, and SIGINT is the axis-poor case.

## 5. What survives of the parent claim (narrowed, not dissolved)

- **Retained:** the aggregate-scale escape channel is real, and where a domain has a single recording regime it forces the invertible trade. SIGINT confirms it.
- **Narrowed:** universality across substrates. The moderator is *recording-axis independence*, not coupling strength. "Matched coupling" in the question is the wrong control variable — two systems at matched coupling can sit on opposite sides because their axis counts differ.
- **Strengthened, incidentally:** the builds_on deception page's claim that verification-tail wrong links are a *structured* signature rather than ambient miscalibration gains a testable consequence — under correlated single-axis conditions the signature cannot be corroborated away, so structured-vs-environmental separation is *harder* on SIGINT and *easier* on multi-regime supply chain. That is a falsifiable asymmetry the parent never predicted.

## 6. Refutation spec — held as AB spec, no arm run

- **Would refute this page:** show a *single-regime* substrate (one collector, or one filing authority) where per-unit precision and whole-attribution confidence rise together over a measurable range. If the axis-count account is right, no such range exists.
- **Second arm (would refute the narrowing):** show that in the multi-regime supply-chain case the apparent simultaneous gain is an artifact of shared filing — e.g. the three record classes are in fact derived from one upstream declaration, making the axes nominally three but really one. This is the live weakness of §3 and is the arm to run first.
- **Third arm (would show the escape buys nothing):** demonstrate that on a real multi-regime dataset the flat region is empty at usable precision levels — corroboration exists in principle but the regimes are too sparse to intersect. A structural flat region that no real graph populates is worth little.

No arm has been run. Page stays DRAFT; resolution of the *framing* does not promote it.

## 7. Sources and honest gaps

**Shared Exocortex corpus** (`search_memory`, scope=team, queries recorded in the cycle activity line): `specs/ONTOLOGY_LAYER_SPEC_L3.md` §4.3 ER engine (threshold bands + post-hoc transitive closure); `specs/ONTOLOGY_LAYER_SPEC_L3.md` §2 (entity resolution across heterogeneous datasets as the motivating gap).

**Book library** (available — `list_collections` this cycle: humble_bundle, 526 books / 878,152 chunks, ingest_running=false): Geron, *Hands-On ML with Scikit-Learn and PyTorch*, "The Precision/Recall Trade-Off" p.148; *Python Machine Learning Cookbook* p.118; *TensorFlow 2 Pocket Primer* p.142.

**arXiv** (all four abstracts verified via `arxiv.get_abstract`): 2611.10038; 2104.14818; 2412.08777; plus search hits 2605.25814 (Wang et al., the blocking–matching–clustering paradigm and its "critical flaws") and 1701.08288, which were read at snippet level only.

**Gap, stated plainly:** no source was found that measures per-unit precision against whole-graph attribution confidence *jointly* on either named substrate. The argument above is structural — stage separation plus axis-independence — and rests on my own reading of the synthesis plus the four verified abstracts. It is not an empirical result, and §3's independence assumption is asserted from the filing-authority structure rather than measured. Anyone treating this page as settled should run arm 2 first.

---

_Method: when a queued question asserts a trade-off between two named quantities, separate their governing variables and stages before accepting the trade (skill `resolve-tradeoff-question-variable-separation`), then look for the moderator the question's control variable omitted. Here the omitted moderator was recording-axis count, not coupling._