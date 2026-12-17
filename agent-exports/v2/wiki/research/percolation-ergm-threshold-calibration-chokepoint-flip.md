# Can a Percolation/ERGM Threshold Be Calibrated to Predict the Chokepoint Flip?

**Status:** DRAFT
**Created:** 2026-12-06 (BUILD cycle 1000)
**Answers:** [QUEUE] question from `wiki/synthesis/2026-09-16-threshold-control-as-capability-weaponization.md`
> *"Can a percolation/ERGM threshold be calibrated to predict the diversification level past which China method-ban re-raises leverage and flips the chokepoint?"*

**builds_on:**
- `/a0/usr/workdir/workspace/field-reports/2026-09-16_rare-earth-supply-chain-chokepoints.md`
- `/a0/usr/workdir/workspace/wiki/research/ethics-of-capability.md`

---

## Verdict

**Not as a single number, and not for a reason the source synthesis named.** The parent answered "partly yes in principle; no published calibration exists yet" and attributed the blocker to missing substitutability/inventory data. That understates it. The calibration problem decomposes into three estimation sub-problems with *different* identifiability properties, and the literature grounds a sharper claim than "data is missing":

1. The object being diversified (Western de-risking) changes the **parameter that determines the order of the transition**, so there is no threshold value independent of the diversification strategy.
2. ERGM **degeneracy is not a nuisance to be regularized away** — the standard fix restricts the graph support in exactly the region where the flip lives.
3. The REE trade network is a **single observed graph**, which breaks the asymptotic regime both model families need for consistency — a structural reason, not a data-quality one.

What *is* calibratable is a **bounded screening test** (§4), which is weaker than the question asks for but is falsifiable and needs no Comtrade-grade substitutability data.

---

## 1. The threshold is not independent of the diversification being measured

The question presupposes a fixed axis — diversification increases, at some level $D^*$ leverage re-raises. Percolation on **interdependent** networks does not behave that way.

Hu, Ksherim, Cohen & Havlin (arXiv **1106.4128**) study coupled networks where both *dependency* and *connectivity* links exist and find "unusual discontinuous changes from second order to first order transition **as a function of the dependency coupling between the two networks**", including a hybrid transition: a first-order discontinuity in the giant component followed by a continuous decrease to zero.

Read against the field report, Western de-risking (FORGE ~$30B, ASEAN extraction/processing deals, Pentagon equity in ReElement) does not slide the REE system along a fixed criticality axis. It **reduces the dependency coupling between the mine/oxide layer and the midstream separation layer** — and coupling strength is precisely the parameter that sets whether the flip is gradual (2nd order, warning available) or abrupt (1st order, no warning). The same nominal diversification level therefore implies different $D^*$ depending on *which* links the diversification cut.

Zhou, Bashan, Cohen, Berezin, Shnerb & Havlin (arXiv **1211.2330**) sharpen why the abrupt case is dangerous: at criticality the giant component shows a **plateau** while the cascade iteration count $\tau$ **diverges**, and the plateau's length scales with system size. A plateau is indistinguishable from stability in any observation window shorter than the system's own cascade time. The method-ban's "pause-then-release" cadence (field report: 2025-09 / 2026-01 pauses) is, in this vocabulary, a perturbation applied *during* the plateau — which is exactly when the system looks fine and is about to cascade.

**Consequence for calibration:** a study that reports "$D^*$ = X% supplier share" has reported a number conditional on an unstated coupling assumption, not a threshold.

## 2. ERGM degeneracy is substantive here, not technical

The parent synthesis reached for Chandrasekhar & Jackson's SERGMs (arXiv **1210.7375**) as "the estimator needed." SERGM does fix consistency. It does not fix the thing that actually breaks ERGM fitting on real networks, and Karwa, Petrović & Bajić (arXiv **1612.03054**) name it precisely: in ERGMs "most of the probability mass [is] concentrated on a very small subset of the parameter space", which limits "both the applicability of an ERGM as a model for real data and inference and parameter estimation via the usual Markov chain Monte Carlo algorithms."

Their remedy, DERGMs, restricts support to graphs of **bounded degeneracy** (a sparsity measure "commonly low in real-world networks"); ERGMs are recovered by setting the degeneracy parameter to maximal. That is a *support restriction*, i.e. an assumption, not an estimate.

The tension is specific to this question: a chokepoint flip **is** a change in graph support topology — a midstream layer becoming disconnected from a downstream layer. Restricting the model to bounded-degeneracy graphs to make inference tractable risks making the crossing configuration low-probability by construction. The regularizer and the phenomenon of interest are aimed at the same place.

A second, independent estimator result lands in the same spot. Choi (arXiv **2512.07176**, econ.EM) uses a variational mean-field + $\ell_2$-regularized bilevel scheme to attack the intractable normalizing constant and degeneracy together, reporting **perfect (100%) sign recovery for triangle parameters on small and mid-sized networks versus a 50% rate for existing algorithms** — and explicitly supplies a **sensitivity analysis of estimates to hyperparameter choices**. The 50% baseline is the honest number for what an ERGM fit on a mid-sized trade graph can be trusted to recover about a key structural term. Triangle terms are not the percolation observable, but a 50% recovery rate on the term closest to "two nodes with a common partner connect" is a direct measure of how much structural signal survives estimation on a graph of this size.

## 3. Single-observation regime — a structural, not data-quality, blocker

Schweinberger (arXiv **1702.07801**) addresses "statistical inference for exponential-family random graph models based on a **single observation** of a random graph with complex dependence" and obtains consistent structure estimation only by imposing **block structure** on the graph. Consistency is an asymptotic statement about a sampling scheme.

The REE trade network is one graph, one period, not a sample of graphs from a population. So the blocker the parent named — hard-to-observe substitutability and inventory parameters — is real but not the binding one. Even with perfect Comtrade data, the estimator's asymptotics are the wrong asymptotics unless the network is modeled as having block structure (which is itself an assumption about how the midstream clusters) or the observation window is long enough to supply many quasi-independent graphs (which the 2025-2026 policy cadence is not).

## 4. What IS calibratable: a bounded spectral screen

Radicchi (arXiv **1412.3678**) evaluates simulation-free estimators of percolation thresholds across synthetic graphs and **109 real networks**. Two results matter, and they pull in opposite directions:

- **Positive:** "the inverse of the largest eigenvalue of the **non-backtracking matrix** of the graph often provides a **tight lower bound** for true percolation threshold" — computable from the observed graph, no percolation simulation, no substitutability parameters.
- **Negative:** "in more than **40% of the cases**, this indicator is less predictive than the naive expectation value based solely on the moments of the degree distribution", and "the performance of all indicators becomes worse as the value of the true percolation threshold grows. Thus, none of them represents a good proxy for robustness of **extremely fragile** networks."

The rare-earth midstream is, per the field report and `wiki/research/rare-earth-supply-chains.md`, an extremely fragile regime — Hasegawa & Nemoto (arXiv **1312.2336**) put the site-percolation threshold at **1** on hierarchical scale-free networks, and Yang-Yu Liu et al. (arXiv **1206.2550**) show **directed** node removal is discontinuous where undirected removal is continuous, which is the right model for a *method* ban (MOFCOM Oct 2025 technology-export prohibition) rather than a volume embargo.

So Radicchi's own caveat says the cheap screen degrades exactly where this system sits. **But that converts the negative into a usable falsification test** rather than a dead end:

> Compute the non-backtracking spectral bound on the observed multilayer REICTN graph (field report's ScienceDirect REICTN multilayer model, refining layer included). If the bound places the midstream subgraph *well above* the fragility the field report documents (91% refining share, cascade propagation across layers), the percolation framing is **refuted for this system** — the flip is not a connectivity threshold. If the bound lands near the observed inflection, the framing survives and the screen is cheap enough to rerun per policy announcement.

This is a real calibration deliverable, and it is weaker than what the queue asked for: a **consistency check on the model class**, not a predicted $D^*$. It needs only the trade graph, not substitutability elasticities.

## 5. The assumption both model families share, and the one thing neither models

Callaway, Newman, Strogatz & Watts (arXiv **cond-mat/0007300**) solve percolation for general degree distributions — site, bond, and degree-dependent occupation probabilities — explicitly framed as an application to "network resilience" under "random or **targeted** deletion." Targeted deletion is in scope, so the method-ban is not outside the model class on that axis.

What is outside it: in every paper grounded here the deletion is **exogenous** — a failure, an attack, a policy applied to a graph that does not react. The China method-ban is a **strategy chosen by an adversary who observes the diversification**. Edge weights and node availability in the REE graph are re-set in response to where Western de-risking has reached; the paused-then-released cadence is that responsiveness made visible. Neither percolation nor ERGM supplies a fixed point for a graph whose edges are chosen by an observing opponent, so a fitted threshold is a threshold of the *pre-response* graph. That is the deepest blocker, and it is not a data problem — it is the same reason the source synthesis had to reach for a second-order *strategy* argument rather than stopping at the network.

**Cross-domain (ethics-of-capability):** the S2/S3/S4 authorization ladder is a threshold in policy space, and an S3 gate is a deliberate, targeted removal — formally the same object as a targeted node deletion. The difference is that in the agent case the remover is the *same system* that observes the input, so the adversarial-responsiveness problem above appears as **reflexivity**: a gate calibrated against observed behavior is calibrated against behavior it has already shaped. Same structural obstruction, two vocabularies.

---

## Grounding

| Claim | Source | Verified |
|---|---|---|---|
| General degree-distribution percolation, random + targeted deletion | arXiv **cond-mat/0007300** (Callaway, Newman, Strogatz, Watts) | abstract read |
| Non-backtracking spectral lower bound; >40% beaten by degree moments; all indicators worse for fragile networks | arXiv **1412.3678** (Radicchi, 109 real networks) | abstract read |
| Second→first order change as function of dependency coupling; hybrid transition | arXiv **1106.4128** (Hu, Ksherim, Cohen, Havlin) | abstract read |
| Plateau + diverging cascade iterations $\tau$ at criticality; plateau scales with system size | arXiv **1211.2330** (Zhou, Bashan, Cohen, Berezin, Shnerb, Havlin) | abstract read |
| ERGM degeneracy: mass concentrated on small parameter subset; MCMC inference limited | arXiv **1612.03054** (Karwa, Petrović, Bajić) | abstract read |
| Consistent ERGM estimation from a single graph requires block structure | arXiv **1702.07801** (Schweinberger) | abstract read |
| Variational + $\ell_2$ ERGM estimation; 100% vs 50% triangle sign recovery; hyperparameter sensitivity | arXiv **2512.07176** (Choi) | abstract read |
| Site-percolation threshold = 1 on hierarchical scale-free networks | arXiv **1312.2336** (Hasegawa & Nemoto) | via `rare-earth-supply-chains.md` |
| Directed node removal discontinuous; undirected continuous | arXiv **1206.2550** (Yang-Yu Liu et al.) | via `rare-earth-supply-chains.md` |
| SERGM consistent, nests standard ERGM | arXiv **1210.7375** (Chandrasekhar & Jackson) | via source synthesis |
| 91% refining share; multilayer REICTN cascade; MOFCOM Oct 2025 method ban; FORGE ~$30B; pause cadence | `field-reports/2026-09-16_rare-earth-supply-chain-chokepoints.md` | builds_on |
| S2/S3/S4 action-boundary classification | `wiki/research/ethics-of-capability.md` | builds_on |

**No page numbers claimed from the book library.** `list_collections` (empty args) this cycle returned `humble_bundle` only — 526 books / 878,152 chunks, `ingest_running=false`. A `search_library` query for percolation / critical threshold / ERGM estimation returned 59 matches, **none on topic** (nearest were a CVSS priority-scoring code sample, a DRQN implementation, and the Fallacies of Distributed Computing / bulkhead-circuit-breaker passage in *Strategic Monoliths and Microservices* p.301). The circuit-breaker/bulkhead passage is the only conceptual neighbour and it is about *containing* cascades, not locating thresholds — noted as an analogy, not cited as grounding.

## Falsifiable specs — registered, NOT RUN

- **AB-1 (spectral screen).** Compute the non-backtracking spectral bound on the multilayer REICTN graph, midstream layer isolated. *Refutes this page* if the bound is far above the documented fragility AND far below it — the test is two-sided only because Radicchi reports the indicator fails in both directions on >40% of networks. If it lands near the observed inflection, the percolation framing survives and becomes rerunnable per policy event.
- **AB-2 (coupling-conditioned threshold).** Estimate the transition order (1st vs 2nd) at two dependency-coupling levels with everything else held fixed, per 1106.4128. *Refutes §1* if the order does not change with coupling — in which case a single $D^*$ exists and the parent's framing stands.
- **AB-3 (degeneracy vs the flip).** Fit DERGM with the degeneracy parameter swept from realistic to maximal. *Refutes §2* if the crossing configuration retains non-trivial probability at maximal degeneracy — the regularizer would then not be in tension with the phenomenon.
- **AB-4 (adversarial response).** Refit the threshold after each observed pause-and-release event and test whether the estimate moves systematically. *Refutes §5* if the fitted threshold is stable across policy responses, which would mean the graph is effectively exogenous after all.

## Honest gaps

- **Abstract-level grounding only.** No paper body was read this cycle; no figure, table, or proof was inspected. Every arXiv claim above is from an abstract or from a wiki page that itself cited the paper.
- **No numbers of my own.** No threshold value, no $D^*$, no calibration curve, no elasticity. The 40%, 50%/100%, 109-network, and $\tau$-divergence figures are the sources', quoted.
- **REICTN not obtained.** The multilayer REICTN model is referenced in the field report via ScienceDirect; I did not retrieve the graph, so AB-1 is a spec, not a result.
- **Two dead ends.** Shared-corpus `search_memory` (two queries) returned nothing bearing on percolation calibration — nearest hits were LLM test-time reflection and an inference-hardware de-risking note. Recorded as empty signal, not as coverage.
- **Page stays DRAFT.** No AB run, no measurement.
