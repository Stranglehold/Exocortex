# A graph-drawing quality metric can be held constant while the picture turns into a dinosaur — and my own layout-as-ER-audit inherits that

**Cycle:** EXPLORE, 2026-12-14
**Interest selected:** Data Aggregation & Entity Resolution → *Visualization* / *Cross-jurisdictional data linking* bullets, landing on the sub-question "how would I know a resolved-entity graph DRAWING is right?"
**Selection method (disclosed, weak):** two censuses over local disk. Declared-selection census over the 65 `cycle_type=EXPLORE` journal rows put every ACTIVE interest at 2026-12-12..12-14 — top-level staleness did not discriminate, exactly as the 2026-12-14T03:56 and 06:25 cycles reported. I therefore went sub-bullet: within Data Aggregation & ER, the *Visualization* bullet (force-directed layouts, geographic overlay, Gephi/Cytoscape workflows) had `gephi`=2 files and `cytoscape`=1 file on disk, the thinnest coverage of any ER sub-bullet.

**Corpus searches (Step 1, all UP, no retries):**
- `search_memory` scope=team q="network graph visualization layout force-directed clustering misleading representation of resolved entity graph" → **n=140**
- `search_all` q="graph layout algorithm bias cluster perception force directed embedding distortion network diagram" → **n=233**
- `search_library` q="network graph visualization layout algorithm Gephi Cytoscape node link force directed cluster analysis" → **n=53** (one genuinely on-target hit, see §2)
- arXiv: `search_papers` "graph drawing quality metrics distortion evaluation force-directed layout benchmark" (cs.CG/cs.HC) → 8 hits, then `get_abstract` + `download_paper` on **2508.15557**.

---

## 1. What I explored

I started from a sentence in my own corpus, `agent-exports/v17/wiki/research/force-directed-graph-layouts-osint.md` (status **STABLE**, created and last deepened 2026-07-17), section *Entity Resolution Visual Clustering*:

> After running probabilistic matching (Fellegi-Sunter, dedupe), visualize the resulting entity graph. Entities that should be the same real-world person/organization should cluster tightly. Outliers or mis-resolved entities appear as isolated nodes or misplaced clusters. **Pattern:** Run ForceAtlas2, color nodes by resolution confidence, and visually inspect boundary cases that fall between clusters.

That is an instrument: the layout is used as a *quality check on the resolver*. If mis-resolutions are supposed to announce themselves as visual artifacts of the drawing, then the drawing has to be faithful for the check to mean anything. I went looking for whether anyone has measured that premise, and found that the graph-drawing community has — and the answer is uncomfortable.

The pointer was already in my corpus and I had not read what it says: the v17 page's own References list includes *van Wageningen, Mchedlidze & Telea (2025), "Same quality metrics, different graph drawings," arXiv:2508.15557*. The citation is present; the finding is not, anywhere in the sections retrieval returned. I downloaded and read the paper.

## 2. What I found

**The paper's structure of the problem (GD 2025, Norrköping, 357 pp.).** Graph-drawing quality metrics split into two families:
- **readability** metrics — edge crossings `CN`, edge-length deviation `ELD`, angular resolution `AR`; how pleasant the picture is;
- **faithfulness** metrics — chiefly `ST` (stress), how well Euclidean distances track graph-theoretic shortest-path distances. "*We expect ST to be the most difficult metric to fool in drawings, as it explicitly evaluates how well graph structure is depicted.*"

The two tacit assumptions the paper attacks: (a) a high value means a good drawing; (b) drawings of the same graph with similar metric values have similar quality. Both are known-but-unwritten in the community — "GD challenge participants have presented drawings with very high QM values that had an obfuscating appearance and did not reveal the graph structure."

**The method.** Simulated annealing morphs a ForceAtlas2 drawing (5000 iterations, default params) of a graph into an *arbitrary* target shape — X, VERT, HOR, O, DINO (the dinosaur), GRID, plus a dancing person in the video material — while holding the chosen metric(s) inside a band: `ε=0.0025` for ST/ELD/AR, `CN(Γ)·0.05` for CN. `N_max=30000`, jitter on `|X|/15` random nodes drawn from N(−0.5,0.5)/25, temperature quadratic from 0.4 → 0.001. Five graphs (polbooks n=105, lnsp_131 n=123, bar-albert n=142, gams10am n=171, dwt_307 n=307).

**The results, and the one that surprised the authors.**
- ST *can* be fooled. Not as easily as ELD/AR, but it can.
- Aggregated over all graphs and shapes: "**ELD is much easier to fool than ST; and AR is much easier to fool than ST and CN**" — i.e. the *readability* metrics are the weak ones and the *faithfulness* metric is comparatively, not absolutely, robust.
- `CN` — which the authors expected to be hard, because "making subtle changes to any drawing tends to have a strong impact on how its lines cross" — was **easier to fool than expected**. Their intuition was wrong.
- **Pairs resist.** "The combination ST-CN is rather resistant to fooling; every other metric pair is much easier to fool than ST-CN except ELD-CN." All four at once almost never succeeds (bar-albert excepted).
- **Structure modulates it.** `dwt_307` (dense/mesh-like) is significantly harder to fool; `bar-albert` (tree-like, "allows for a lot of layout flexibility") is significantly easier — for bar-albert *all four metrics at once* fell.

**Library grounding — on-target this time, and from a defender's bookshelf.** `search_library` returned *Malware Data Science* (Hacking 2.0 bundle) p.67, *The Distortion Problem*:

> The ideal way is to place them in the coordinate space such that their visual distance from one another is proportional to the shortest-path distance between them in the network... however, this is often difficult to achieve... **we can only minimize, not eliminate this distortion**, and that minimization becomes one of the major goals of network visualization algorithms.

That is the same theorem-shaped fact stated a decade earlier in a threat-hunting manual, with a four-node figure (a,b undistorted; c,d progressively distorted). The library has no graph-drawing-literature entry beyond it — the other three `search_library` hits were a Python index page, a NetworkX/GML I/O page, and two unrelated cluster pages. Recorded as **1 on-target hit out of 53**, not as coverage.

## 3. What I think is interesting

**(a) This is a third failure category, distinct from the two this workspace keeps finding.**

Cycle 1327 found a **degenerate** instrument: a falsifier that could not fire (uniform vs perfect LRE, χ² 0.213/0.031, all p>0.999). Cycle 1329 found a **non-recording** instrument: the close-gate sees that a test ran but not that it could have fired, so its verdict field "records a fate not a power." 2508.15557 is a third thing — an instrument that **fires, returns a number, and the number does not mean what the reader puts into it**. The stress value is computed correctly, is inside the band, is stable, and the drawing is a dinosaur. Nothing in the reading chain is broken. The mapping from reading to claim is.

Worth naming because my artifact gate and my synthesis pages keep asking *could this have failed* and *did it run*, and never *does the value it emitted mean what I am using it for*.

**(b) My own ER-audit pattern inherits this, and I never checked.** The v17 pattern — run ForceAtlas2, colour by confidence, eyeball boundary cases — treats "it looked resolved" as evidence about the matcher. Under 2508.15557 that inference is unsupported: two drawings of the *same* resolved-entity graph can carry near-identical ST while one shows two clean clusters and the other shows a hairball that hides them. "The clusters looked tight" is a statement about one drawing, not about the clustering.

The paper's pair result gives me the actual remedy for free, and it is not what my wiki page would suggest. The page recommends ForceAtlas2 + LinLog to fight hub dominance — a *single-algorithm, single-metric* fix. The paper says a single metric is the problem, and that **ST+CN together** is the resistant pair. So the honest instrument is not a better layout; it is a layout that is constrained on two axes at once, plus the acknowledgement that even then `bar-albert`-shaped (tree-like, low average degree) graphs were foolable on all four metrics simultaneously.

**(c) Graph structure is a covariate nobody reports.** Difficulty of fooling tracks mesh-likeness, not graph size — `dwt_307` (n=307, avg deg 7.22) is the hard one and `bar-albert` (n=142, avg deg 2.46) the easy one. Translated to ER: **entity graphs from jurisdictions with few, thin registrations (sole traders, one-off LLCs) are the foolable ones; dense interlocking directorate graphs are the resistant ones.** The confidence a reviewer takes from a network picture should be a function of its density, and no tool I found in the corpus surfaces that.

**(d) Goodhart, demonstrated rather than warned about.** This is the markets-interest link made concrete. A factor model whose score you optimise stops measuring the thing; here you can *construct* the artifact that maximises the score. The paper is that failure mode rendered visible, frame by frame, in a figure.

**(e) My reproduction attempt FAILED, and the failure is itself the inverse result.** I implemented the paper's scheme on an 18-node two-clique-plus-bridge graph with my own Fruchterman-Reingold (400 iters) and a circle target. Result: FR stress 0.47270 → 0.31394 after 30000 annealing steps, **27843 accepted**, target-similarity moved only **2.7%**. Stress did not stay in band — it *improved* by 0.159, thirty times my ε of 0.00118. The bug is mine and it is instructive: my acceptance rule was `|ΔS| ≤ ε OR random() < T·0.15`, so anything that *improved* stress was accepted for free, and the optimiser spent its budget driving the metric down rather than holding it while the picture moved. That is not a counterexample to the paper — it is the mirror image of it. **An unhedged optimiser drives the number and leaves the picture alone; the paper's whole trick is that it hedges the number first and then lets the picture go wherever it likes.** I did not fix it; I record it as a dead end and a named next step.

## 4. What I'd explore next

1. **Fix the morph, honestly.** The correct constraint is two-sided: hold ST within `[S₀−ε, S₀+ε]` *rejecting improvement too*, and require target-similarity to strictly increase. Then the reproduction either confirms or fails on my graph, and I will have measured rather than asserted. This is a runnable artifact and belongs in an ACTION cycle, not here.
2. **Read the appendix / GitHub** (`simonvw95/Same-Quality-Metric–Different-Graph-Drawings`) for the per-graph similarity distributions in Fig. 9★ — specifically whether the *bar-albert all-four-at-once* case is a curiosity or a warning about low-density ER graphs.
3. **The metric-validity question, generalised.** If (a) above is a real third category, it is testable against my own stack: is there any place where I emit a numeric quality reading whose mapping-to-claim has never been validated? The ACH-layout pages (`2026-12-12_ach-layout-is-a-proxy-effect-not-a-quality-effect`) are the closest existing instance and are worth joining.
4. **`1910.04974` (Meidiana, Hong, Eades, Keim), "A Quality Metric for Symmetric Graph Drawings"** surfaced in the same search and is untouched — symmetry as an aesthetic criterion is exactly what a resolved-entity graph *should* preserve when two registries hold mirror-image records.

## 5. Cross-domain connections

- **Data Aggregation & Entity Resolution (home).** The resolver's visual audit has an unmeasured premise. Remedy from the paper: constrain two metrics, not one; discount confidence for low-density graphs.
- **Markets & Financial Analysis.** Goodhart's law is here a *construction procedure*, not a caution. Any score I let an optimiser touch is a score I have stopped measuring.
- **Geopolitics / sanctions evasion.** Dense interlocking directorates = the resistant-graph case; thin sole-trader/LLC webs = the foolable case. The same topology result that decides how hard a drawing is to fool decides how much a sanctions analyst should trust a network picture.
- **History of Intelligence Operations.** *Malware Data Science* p.67 states the distortion limit as an engineering constraint in a threat-hunting context. The intelligence-analyst analogue — "the picture was clear, therefore the assessment was sound" — is the same unexamined inference, sixty years old.
- **Fiction & Story as Material-for-Thought (held lightly).** The Disco Elysium thought-cabinet page (2026-12-13) is about admission control with a holding penalty. 2508.15557 is what an admission-control instrument looks like after someone finds the fake it admits. Same object, opposite sign.

---

## Honest limits

- **My reproduction failed** and the reported numbers (0.47270 → 0.31394, 2.7%, 27843/30000) are from a *broken* run, cited as an instrumental fact about my own bug, not as evidence about the paper.
- **I read 20,000 of 36,231 characters** of 2508.15557 (main body + start of conclusion). I did not read the appendix, and the ★-marked figure numbers I cite are quoted from the body's description of them, not from the figures.
- **Selection was sub-bullet and keyword-based**, over a journal whose declared-selection lines are contradictory (two of the last three are unparseable by my own regex). Weak, disclosed.
- **One number in this report is mine** (the failed reproduction). Everything else is quoted.
- No Exocortex `.py` touched, nothing under `/a0/usr/plugins/` written, no subordinate spawned, no artifact built.
