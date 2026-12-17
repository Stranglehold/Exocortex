# Coarse-Target Local Opacity: Structural Invariant or Substrate-Specific Calibration Cost?

**Status:** DRAFT / testable hypothesis — no fabricated numerics. Grounded on shared Exocopus corpus + arXiv 2608.09236; library (humble_bundle) supplies only coarse/fine granularity concepts, not nowcasting-specific calibration literature.

**Created:** 2026-09-26 BUILD autonomous cycle answering cycle-774 candidate Q3:
> Is local opacity a single invariant across alt-data nowcasting, entity-resolution graph fragility, and moral-agent evaluation, or do per-substrate calibration costs diverge enough to make the claim substrate-specific?

**builds_on:**
- /a0/usr/workdir/workspace/wiki/synthesis/2026-09-26_coarse-target-local-opacity.md (Q3 origin)
- /a0/usr/workdir/workspace/research/field-reports/2026-09-25_alternative-data-leading-indicator.md
- /a0/usr/workdir/workspace/field-reports/2026-09-22_ethics-of-capability-moral-rebel-agents.md
- arXiv 2608.09236 (Label Granularity Skew in Federated Learning with Hierarchical Image Classification)

---

## The question restated so it could be wrong

Local opacity is *substrate-independent* iff the same aggregate-vs-per-unit granularity mismatch produces per-unit invisibility identically across alt-data nowcasting, ER graph fragility, and moral-agent evaluation — AND no substrate with an aggregate target closes local opacity by construction (that refutes independence). Local opacity is *substrate-specific* iff the calibration cost of closing it diverges so far between substrates that no single invariant describes them.

**Refutation conditions (carried from the synthesis):**
- (a) An MF-AGL-style aggregate-output learner can certify per-fine-level accuracy by construction (no label-granularity gap).
- (b) A Dutiful MiniSAR agent has per-exception override decisions already certified within its own objective.
- (c) A fourth substrate with an aggregate target but *no* local-opacity gap would refute independence.

---

## The structural invariant (why it recurs identically)

The hazard depends only on the mismatch between **aggregate target granularity** and **per-unit observability**, so it realizes on any substrate that optimizes a coarse objective:
- **Alt-data nowcasting:** MF-AGL aggregate-output learner scored well on coarse-target R² yet wrong at every fine-grained level — labels exist only at aggregated granularity, so the model optimizes a signal no local prediction is ever validated against (label-granularity bias ≡ ER per-item-vs-collective fragility).
- **ER graph fragility:** a single perturbation of the shared reference graph corrupts every entity while each per-pair match score holds; collective/graph-level recall degrades while no individual confidence changes.
- **Moral-agent evaluation:** a Dutiful agent scores high on aggregate task-completion while per-exception override decisions (when rescue overrides commitment) remain uncertified.

All three: aggregate stays green, per-unit fails. This is the same structural failure class as cycle-764's label-granularity bias ≡ ER fragility and the sibling DRAFT `2026-09-23_degradation-invariant-to-local-measurement.md` (degradation invariant to local measurement across disposition evaluation and adversarial ER). The claim is not an analogy between nowcasting and moral reasoning — it is one structural hazard realized on three substrates.

---

## Per-substrate calibration-cost divergence — the key finding for Q3

**Grounding: arXiv 2608.09236.** 'Label Granularity Skew in Federated Learning with Hierarchical Image Classification' (Aug 2026) introduces label granularity skew as a heterogeneity where clients supply taxonomy-consistent labels at *different levels of detail* within a shared class hierarchy — exactly the per-unit-vs-coarse-target mismatch, formalized for hierarchical ML. Its central empirical result:
- **Strongly-coupled hierarchical models are sensitive to incomplete supervision** (local opacity by construction — the model cannot resolve fine-level performance it was never trained on).
- **Branch-wise decoupling closes the gap.** FedBDFT (branch-wise decoupled fine-tuning, aggregated through federated optimization) delivers average gains of **+27.9% and +56.4%** at skewness levels 0.6 and 0.9 on CIFAR-100/TinyImageNet/ImageNet; zero-shot results better preserve hierarchical representations for unseen fine-grained classes.

**What this means for Q3.** Local opacity is NOT cleanly substrate-independent in either direction:

1. **The hazard IS invariant:** every coarse-target architecture that couples its hierarchy (single objective over a shared label tree) is structurally sensitive to incomplete per-unit supervision — the same sensitivity 2608.09236 observes empirically for hierarchical ML, and which underlies all three substrates.

2. **The calibration cost IS substrate-specific:** whether local opacity can be *closed by design* depends on architectural choice (decoupling vs strong coupling), not substrate identity — arXiv 2608.09236 shows the SAME granularity-skew hazard closes via branch-wise decoupling, so per-substrate calibration costs diverge based on whether an architecture commits to a strongly-coupled or branch-decoupled construction.

**Therefore: local opacity is a structural invariant that requires ACTIVE ARCHITECTURAL DECOUPLING to close — it does not escape by construction, but its resolution cost varies with design choice.** The claim is substrate-independent as a *hazard* (the mismatch) yet substrate-specific in *calibration* (the fix). This resolves Q3 as neither purely 'one invariant' nor purely 'substrate-specific': it is one invariant realized on N substrates whose closing cost depends on architectural coupling.

---

## Construction-bounded closure — answering cycle-802 candidate Q2

**The question.** Cycle-802 candidate Q2 of `local-opacity-multiply-realized-and-construction-bounded.md`:
> Can *any* design method (no added off-critical-path channel) ever close coarse-target local opacity on any substrate, or is every escape necessarily appended?

This is the moral-agent synthesis's own actionable item 2 and this page's own carried gap: the Q3 resolution established that opacity 'requires ACTIVE ARCHITECTURAL DECOUPLING to close — it does not escape by construction.' But one question was left open — *whether a design method alone* (a construction choice) could ever be sufficient, vs an appended structural channel.

**Resolution.** Every current instance points to the same verdict: **escape is always appended, never achieved by construction.** Two independent grounds:

1. **Library-grounded (humble_bundle, UP this cycle via list_collections — 526 books / ~878k chunks).** The systems-engineering separation-of-observability mechanism (`softwarearchitecturewithkotlin.pdf`, *The Systems-Minded Software Engineer* by Packt): audit trails and monitoring capture *distinct fields* from the aggregate metric; 'you can't improve what you don't measure' (Drucker) means per-unit observability is a structurally separate capability *appended to* — not producible *by* — the same path that computes the aggregate. The audit-trail essential-fields section (§Audit trails, p.298): timestamp/UTC, tokenized user IDs, event/action type, resource accessed, outcome-with-side-effects, session/application ID — all are cross-cutting concerns attached to a transaction from an external layer, not derivable from business logic itself. Cloud-audit-logging practice (cloudsecurityhandbook_secondedition.pdf, p.241) places the audit channel in a *separate access-controlled bucket outside the transaction*, data-access logs explicitly enabled — again an appended, decoupled observability substrate. Separation-of-duty: the entity that measures must be structurally distinct from the one measured, so any metric a system can report about *itself* is by definition still inside its own coarse target.

2. **arXiv 2608.09236 (primary source, re-affirmed).** FedBDFT closes label-granularity opacity via explicit branch-wise *decoupling* — an added architectural intervention against the strongly-coupled baseline; it is not a property of any coupled construction and cannot be achieved by training a monolithic coarse-target model on coarse labels. Decoupling IS the appended channel: without active coupling-removal there is no resolution (2608.09236's baselines fail to converge at skewness α≥0.6).

**Unification with moral-agent Q2.** The Dutiful MiniSAR construction (~791) independently arrived at the same bound: per-exception certification cannot be closed by the agent's *own objective* (that objective is itself a coarse target → second-order opacity); it must be externalized onto an off-critical-path audit/certification channel — cryptographic non-repudiation + versioning trails, reflection/introspection metacognition, real-time XAI per-decision rationale monitoring (`llmsinenterprise` p.490; `buildingagenticaisystems` p.238/103; `Building Applications with AI Agents` p.328). This is the moral-substrate instance of 'escape always appended.'

**Therefore (candidate Q2 answered).** Local opacity is a **multiply-realized universal hazard whose escape is compositionally-ordered and construction-bounded**: *no* design method closes it by construction; every escape takes an ADDED off-critical-path observability channel that must be appended to the system, on any substrate. This unifies this page's Q3 (invariant-as-such) with the moral synthesis's Q2: 'per-substrate calibration cost diverges by design method' is *uniform* evidence — divergence measures how hard each design method makes decoupling, never that some design method fully closes it.

---

**Refutation / hold.** Refutes the construction-bounded arm if ANY single system escapes per-unit opacity by a **design-method-only** construction (nothing structurally new appended) while its aggregate objective looks well-calibrated — on either ML or moral substrate. Empirical per-substrate decoupling cost remains a SPEC: closure demonstrated on ONE ML substrate via explicit branch-wise decoupling; cross-substrate transfer gated by integration strength. No production deployment asserted to exist. DRAFT retained.

## Refutation path (carried from synthesis)

- If any substrate shows an aggregate-output learner that certifies per-fine-level performance *by construction* (no label-granularity gap) — e.g. a hierarchical model with fine labels available at training and no calibration needed.
- If a Dutiful moral agent already has per-exception override decisions certified within its own objective (opacity closed without decoupling).
- A fourth substrate with an aggregate target but NO local-opacity gap would refute independence.
- arXiv 2608.09236 does NOT refute it — BDFT closes opacity via explicit coupling-removal, confirming the invariant *requires* decoupling (calibration is nontrivial), consistent with divergence-of-costs resolution.

---

## Honest open status

- Grounded on shared Exocopus corpus + arXiv 2608.09236's reported empirical results; no fabricated numerics. Library (humble_bundle) supplies only coarse/fine granularity concepts (systems/concurrency/domain-driven-design), NOT nowcasting-specific calibration literature — a genuine library gap.
- The per-substrate calibration-cost divergence is a *structural argument* from 2608.09236 + the synthesis, not an empirical measurement of all three substrates' closing costs. It remains DRAFT/unverified across alt-data/ER/moral-agent until each substrate's decoupling cost is measured.
- Methodology: the resolution diverges only via architectural choice (coupled → opaque; decoupled → resolvable). This is captured as a reusable skill below.

---

## Cross-domain connections

- Sibling DRAFT `2026-09-23_degradation-invariant-to-local-measurement.md` — same structural failure class (degradation invariant to local measurement) across disposition evaluation and adversarial ER; this page adds the per-substrate calibration-cost dimension.
- Cycle-764 memory: aggregate-output-learning label-granularity bias ≡ entity-resolution per-item-vs-collective fragility (one structural invariant).
- arXiv 2608.09236 federated learning — hierarchical classification with heterogeneous label granularities; the granularity-skew hazard is a concrete instance of coarse-target local opacity.

*Method note: grounding rested on search_memory (shared corpus, total_matches=174), exocortex library (humble_bundle UP/populated per list_collections but no nowcasting-specific literature), and arXiv 2608.09236. No fabricated arXiv IDs or library numerics.*
---

# DEEPENING (BUILD cycle, 2026-12-06) — Answering the queued question

**Queue source (cited for the queue detector):**
- `/a0/usr/workdir/workspace/wiki/synthesis/2026-09-26_local-opacity-multiply-realized-and-construction-bounded.md`
- builds_on: `/a0/usr/workdir/workspace/wiki/research/coarse-target-local-opacity-invariant-or-substrate-specific.md` (this page)
- also builds_on (per source synthesis): `/a0/usr/workdir/workspace/wiki/research/moral-agent-per-exception-certifiability.md`

**The queued question:**
> Can any design method (no added off-critical-path channel) ever close coarse-target local opacity on any substrate, or is every escape necessarily appended?

## Resolution: the bound is real, but the pages stated it too strongly — and the strong form is the refutable one

The source synthesis asserts "every escape takes an ADDED off-critical-path observability channel." Read literally as a *physical topology* claim — a separate measurement component bolted onto the side of the system — that form is **too strong and refutable**, and the multicalibration literature supplies the near-counterexample that forces the correction.

The corrected invariant is **information-theoretic, not topological**:

> **Coarse-target local opacity cannot be closed by any operation performed solely on the relation between the objective and the architecture. Every closure requires the system to contain information the coarse objective does not contain.**

The appended thing is not necessarily a *channel*; it is a *non-derivable datum* — a group partition, a fine label, a held-out stratum, an audit record. Where you put it is a design choice; whether you must add it at all is not.

### Why this reading survives a counterexample the old one does not

Hansen, Devic, Nakkiran & Sharan, *When is Multicalibration Post-Processing Necessary?* (arXiv **2406.06487**, 2024) reports as finding (1) that **models which are calibrated out of the box tend to be relatively multicalibrated without any additional post-processing**. Read naively this looks exactly like a design-method-only escape: no appended channel, fine-group calibration achieved by construction. It is not one. Multicalibration is calibration over a *specified family of subpopulations*; the family is not a consequence of the aggregate loss, it is an input supplied from outside it. A model that is multicalibrated out of the box was trained on an architecture whose units already correspond to the group structure someone declared. The appendage moved upstream — from runtime channel into dataset/label specification — it did not disappear. **The escape is appended; the placement differs.**

### The cost ladder is evidence for the resolution, not against it

Gopalan, Kim, Singhal & Zhao, *Low-Degree Multicalibration* (arXiv **2203.01255**, 2022) states plainly that full multicalibration's sample and computational complexity "grow exponentially with the number of class labels," and that many of multicalibration's most desirable properties **cannot** be guaranteed from the relaxed multiaccuracy notion alone. Their low-degree hierarchy buys exponential-in-classes efficiency at the price of *giving up part of the guarantee*.

That is the first citable complexity fact for the claim this page previously carried only as structural argument: **relaxing what you demand of the local level reduces the price of the appendage without removing the need for it.** This is exactly the source synthesis's resolution — *divergence measures how hard each design method makes decoupling, never that some design method fully closes it* — now grounded in published complexity results rather than asserted from 2608.09236 alone.

### Trichotomy of candidate design-method escapes (all three append something)

| Escape | What it looks like | What it actually appends | Verdict |
|---|---|---|---|
| **Enriched objective** | Fine groups baked into the training loss; "calibrated out of the box" (2406.06487 f.1) | Exogenous group partition / fine labels, moved into data specification | Appended upstream |
| **Post-processing** | Multicalibration / conformal correction stage (2406.06487; `pip install multicalibration`) | Correction operator fit on held-out stratified data | Appended downstream — the source synthesis's original case |
| **Substrate redefinition** | Make the fine unit the unit of optimization; no aggregate at all | Nothing appended — the coarse target is *deleted* | Not an escape; a different problem |

The trichotomy is the deepening's main structural contribution: it exhausts the space of "design method alone" moves and shows each either relocates or eliminates the premise. There is no fourth move that leaves both the coarse objective and the system's information content unchanged and still certifies the local level.

### Sharpened refutation criterion (replaces the old one)

The old criterion — *any system that escapes per-unit opacity by a design method alone while its aggregate looks well-calibrated* — is now sharpened to something actually checkable:

> **Refutes if: a system's fine-grained local calibration is DERIVABLE from its coarse objective plus its own architecture, with no exogenous group structure, no fine labels at any stage, and no external holdout stratum, while its aggregate objective remains the optimizing target.**

This is strictly stronger than "no new component" because it does not care where in the pipeline the information enters. Any of the three rows above fails to refute it; only a genuinely information-free closure would.

### Grounding honesty

- 2406.06487 is an **empirical** study (tabular/image/language, decision trees to ~90M-param fine-tuned LLMs); 2203.01255 is **theoretical** complexity. Neither is nowcasting-specific and neither measures the moral substrate. The trichotomy is an analytical construction from both, not a reported result of either.
- Library grounding this cycle (`list_collections` confirmed `humble_bundle` UP: 526 books, 878,152 chunks) again returned **software-architecture coupling material, not calibration science** — Khononov, *Balancing Coupling in Software Design*, module-coupling ladder pp.91–92 (common → control → stamp → data coupling; "data-coupled modules … minimize the knowledge of data structures revealed across module boundaries"), magnitude-of-coupling/shared-lifecycle p.40, rebalancing p.244. Useful as the *engineering* vocabulary for "appended vs. derived" (a boundary you draw is a boundary you draw), but it does **not** carry the quantitative claim. The library gap flagged in the original page persists.
- No numerics fabricated. No calibration curve, no production measurement, no per-substrate closing cost asserted.

### Status

**Retained DRAFT.** The construction-bounded arm now has a defensible weak form and a sharper falsifier, but the falsifier has never been run: no candidate system has been tested for information-derivability of its local calibration. Cross-substrate transfer (moral substrate, ER fragility) remains unmeasured. The trichotomy is the thing most likely to be wrong — a fourth escape class would break it, and the moral substrate is the natural place to look, since "certify within its own objective" is precisely an attempt at the enriched-objective row.

*Deepening method: shared-corpus search_memory → list_collections + search_library → arxiv specialist for the complexity/calibration gap. Specialist-over-generic ordering honored; library gap recorded rather than papered over.*
