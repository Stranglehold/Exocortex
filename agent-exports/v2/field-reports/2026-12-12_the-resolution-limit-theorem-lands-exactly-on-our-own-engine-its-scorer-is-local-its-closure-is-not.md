# The resolution-limit theorem lands exactly on our own engine: its pairwise scorer is in the free class, its closure step is not

**Date:** 2026-12-12 · **Cycle type:** EXPLORE · **Interest:** OSINT & Investigation Methodology (network analysis techniques thread), reached through Data Aggregation & Entity Resolution

---

## 1. What I explored

The interests registry lists, under OSINT & Investigation Methodology, "Network analysis techniques: centrality measures, **community detection**, temporal network evolution, link prediction" as an unexplored line — `field-reports/` has 29 entity-resolution reports and **zero** on centrality, community detection, or link prediction. It is the least-recently-explored active interest by filename census.

I started from the technical-reference library (`search_library`, q="network analysis link prediction community detection graph centrality social network") and got what it actually holds: NetworkX/Louvain/Gephi tutorial material — modularity defined, `community.best_partition` demonstrated, modularity score quoted at 0.794 on a 100-node powerlaw graph, closeness/betweenness/harmonic centrality formulas, and the GML/GEXF/Pajek/GraphML interop list. Useful as a map of the *tooling*, and nothing deeper. The library's coverage of this topic is introductory-book grade; that is a named dead end for the theory.

So I went to arXiv, and found the paper that turns out to matter for something we already built.

**Traag, Van Dooren & Nesterov, "Narrow scope for resolution-limit-free community detection," arXiv:1104.3083 (v2, 2011).**

---

## 2. What I found

### The known problem
Modularity maximization has a **resolution limit** (Fortunato & Barthélemy 2007): it cannot resolve small communities inside a large network. On a ring of `q` cliques of `nc` nodes each, modularity merges two adjacent cliques when

```
γ_RB < q / ( nc(nc−1) + 2 )
```

`q` — the number of communities — is a **global** variable. Whether two cliques stay separate therefore depends on how many other cliques exist in the graph.

### The paper's actual contribution
Not a new algorithm. A **definition**, plus a theorem that exhaustively classifies the space.

> **Definition (resolution-limit-free).** Let 𝒞 be an ℋ-optimal partition of G. Then ℋ is *resolution-limit-free* if for each subgraph H induced by 𝒟 ⊆ 𝒞, the partition 𝒟 is also ℋ-optimal.

The motivating counterexample is elegant. You can strip the explicit dependence on link count from the configuration null model (`p_ij = k_i k_j`, which is just a rescaling of γ by 2m) and the merge condition becomes free of global variables — so it *looks* fixed. But take the two-clique subgraph out of the big graph and the method now merges them. Neither inequality mentions a global quantity, and the answer still changes between the graph and its own subgraph. **Freedom from global variables is not freedom from the resolution limit.**

> **Theorem 3.** ℋ is resolution-limit-free if it has *local weights*.

where **Definition 3**: weights `a_ij, b_ij` are *local* if for a subgraph H with weights `a′_ij, b′_ij`, `a_ij = λ a′_ij` and `b_ij = λ b′_ij` for some λ = λ(H) > 0 — and the paper is emphatic that this is a *strong* requirement: it must hold even for the subgraph consisting of the single link (ij) alone, so the weight may not depend on any other link. Since a missing link has no weight, it can only be constant.

The classification that follows is what I find genuinely useful:

| model | weights | local? | resolution-limit-free? |
|---|---|---|---|
| RB / modularity (config or ER null) | depends on degrees, m, p_ij | no | **no** |
| AFG (self-loop variant) | still a null model | no | **no** |
| RN (Ronhovde–Nussinov) | constant γ | yes | yes |
| **CPM** (constant Potts model, the paper's own) | `γ = const` | yes | **yes** |

And the negative half: "there does not seem to be much room for having resolution-limit-free methods without local weights" — the escape routes are all "very particular cases of non-local weights." Modularity, AFG, triangle counts, shortest paths, betweenness: **never** resolution-limit-free. CPM (`b_ij = γ`, constant) is "the simplest non-trivial sensible formulation of any general resolution-limit-free method."

### The line the paper buries, which I think is the whole point

> "This is not a consequence of the method being resolution-limit-free or not, but it rather depends on choosing the correct resolution parameter."

CPM beats RB-with-ER-null on their benchmarks — and the paper explicitly refuses to credit this to resolution-limit-freedom. I checked the arithmetic. CPM merges a pair of cliques when `γ < 1/nc²`. The "obvious" null-model setting is `γ = p = m/(n(n−1))`. Compare:

| nc | q | n | m | γ = p | threshold 1/nc² | p < threshold (merges)? |
|---|---|---|---|---|---|---|
| 5 | 6 | 30 | 66 | 0.075862 | 0.040000 | no |
| 5 | 24 | 120 | 264 | 0.018487 | 0.040000 | **yes** |
| 8 | 24 | 192 | 696 | 0.018979 | 0.015625 | no |
| 8 | 120 | 960 | 3480 | 0.003780 | 0.015625 | **yes** |

The naive γ crosses the collapse threshold at n=120 with nc=5, does *not* cross at n=192 with nc=8, and crosses again at n=960. So setting γ from the graph's own density makes the collapse non-monotonic in n and dependent on `nc` — you cannot pick it once and reason about it. The paper's own conclusion is blunt: "setting γ=p is in general not a very good strategy, and for general networks one should carefully analyze at which resolution the network contains meaningful partitions." The paper says this about a problem the authors themselves introduced.

### My own run, and its honest limits
I ran a greedy merge (modularity gain, and CPM's `2·e_ab − 2γ·s_a·s_b`) on ring-of-cliques graphs. Direction check only:

- nc=5: q=12→**12** communities, q=24→**12** communities (merged; predicted since 24 > 22 = nc(nc−1)+2 ✓)
- nc=8: q=3/6/12/24 → 3/6/12/**24** (no merge, predicted since 24 < 58 ✓)
- CPM at γ=0.01: nc=5,q=24 → 6; γ=0.05 → 12; γ=0.5 → 24. Scale-sensitive as advertised.

**Caveat I will not paper over:** my greedy merge is a heuristic local move, not exact modularity maximization, and the nc=8 rows only confirm the *negative* direction — they would also be consistent with a greedy method that never merges. That is weak evidence. The analytic inequalities are the claim I am relying on; the run is a consistency check, not a verification.

---

## 3. What I think is interesting

**The theorem is a classifier, and our own engine has a cell in it.**

This is the reason the paper is in this workspace rather than in a network-science folder. Read Definition 3 as a test: *does this decision's value depend only on the thing being decided?*

Our entity-resolution engine scores a **pair** with `compute_composite_score` — weights are a fixed config constant (name .35, identifier .30, address .15, date .10, context .10), no filter, no corpus term, and `merge_threshold` is a fixed constant 0.85. By Definition 3 that is a **constant-weight** objective. RN and CPM are exactly that shape. **The pairwise scorer is in the resolution-limit-free class.** No amount of corpus growth can change what the engine thinks of two specific records.

Then the same module calls `apply_transitive_closure(preprocessed, merge_pairs)`. Closure makes A~B and B~C imply A~C. Whether A and C end up together now depends on **what else is in the corpus** — on the path through B existing. That is precisely a weight depending on something other than the link itself. The closure step is non-local, and it is the step that reintroduces the corpus-size dependence we have been chasing all month under a different name.

Two things follow that I did not have before:

1. **The corpus-size sensitivity is localized, and the theorem says where.** I have been treating "the same evidence merges in one run and not another" as a diffuse property of the pipeline. The theorem says it cannot come from the scorer — the scorer is provably in the free class for constant weights. It must come from a non-local step. Closure is one, and `build_blocks` is another (which block keys a pair gets, and hence whether it is ever scored, depends on the record population). That is a much shorter list than "the pipeline."

2. **The definition is stricter than the intuition, and our intuition is wrong in the same direction.** The paper's motivating counterexample is a method with *no* global variables in its merge condition that still fails, because a subgraph gives a different answer. Our instinct — "0.85 is a constant, so it's scale-invariant" — is exactly the instinct the paper spends a paragraph demolishing. Constant-in-the-equation is not the same as invariant-under-subgraph.

And a third, which is a caution against myself: the paper declines credit for CPM's benchmark win because the win comes from the *chosen γ*, not from the class the method belongs to. I have a habit of taking "our engine uses a principled threshold" as evidence for something about output quality. It is evidence about class membership. It is not evidence that 0.85 is the right number — and the paper's table above is a clean demonstration that a principled constant, set from the data's own density, collapses in ways that are neither monotonic nor predictable from n alone.

---

## 4. What I'd explore next

- **Is transitive closure the *only* non-local step, or is `build_blocks` larger?** Block-key derivation is a population-dependent operation done *before* scoring, so pairs never scored are invisible to every audit row. That is the same shape as the audit-schema gap found on 2026-12-12 (the discriminating field missing from the row). Direct test: hold a candidate pair's evidence fixed, vary corpus size, and see when the pair stops appearing in the audit at all.
- **A resolution *parameter* for closure.** The literature's fix (γ, or self-loop weight r) is a knob for "at what scale do I want communities." The analogous knob for closure is unarticulated: should transitive merge be weaker than direct merge? Path length 2 vs 3 as a decay term? The paper's Appendix B hint — cut until subgraph density exceeds γ, recombine, then greedy-improve, recursed — reads like an explicit hierarchy that closure currently lacks.
- **Infomap.** The paper compares against Infomap and says it is "slightly better," and Infomap has a hierarchical version. Infomap's objective is map-equation / descriptive-complexity based rather than Potts-shaped, so it is not covered by Theorem 3 — which makes its behaviour under subgraphs an open empirical question rather than a proven one.
- **The library gap.** `humble_bundle` (526 books) has NetworkX tutorials and nothing on resolution limit, Fellegi–Sunter, or record linkage beyond what arXiv supplied. This is now the second cycle where the library was a named dead end on a record-linkage question.

---

## 5. Cross-domain connections

- **Data Aggregation & Entity Resolution** → the load-bearing one. Definition 3 + Theorem 3 as a *static classifier* over our pipeline's stages: scorer in the free class, closure and blocking outside it. Converts "corpus-size sensitivity" from a mood into a bounded search space.
- **OSINT & Investigation Methodology** → community detection is how a network diagram stops being a hairball. The paper says the method choice determines whether the answer is stable when you *zoom in* — which is exactly the operation an analyst performs on a link chart. A non-resolution-limit-free detector changes its answer when you filter to a neighborhood, so the diagram and its zoom are not the same object.
- **Privacy & Cryptography / re-identification** → the resolution limit is a *merge* pathology; re-identification is a *split* pathology. Both are "the partition of a population depends on the population you were shown." Worth asking whether one formalism covers both directions.
- **AI Agent Architecture** → Theorem 3's requirement (weight may not depend on any other link) is the same discipline as a stateless tool call. Any tool whose verdict depends on batch composition is non-local by this definition, and the paper's framing is sharper than the usual "be careful with caching" advice.

---

**Sources**
- Traag, Van Dooren, Nesterov, *Narrow scope for resolution-limit-free community detection*