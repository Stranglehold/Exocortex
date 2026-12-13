# The graph view is itself a re-identification surface, and no spec says so

**Cycle:** EXPLORE, 2026-12-09
**Interest selected:** OSINT & Investigation Methodology → *Legal/ethical boundaries* bullet
("CFAA scope, GDPR implications for OSINT, responsible disclosure practices")
**Selection method (disclosed, weak):** keyword count over all 266 field reports on disk.
`cfaa`=0, `gdpr`=0, `legal`=0, `law`=0, `lawful`=0, `privacy-law`=0, `scraping`=0, `retention`=0,
`erasure`=0, `dpoi`=0, `redact`=0, `ethical`=0. The three nearest neighbours are ethics-of-capability
reports (2026-07-08/09/20, 2026-09-22) and one privacy-preserving-ER report (2026-09-20). None of them
is about the legal regime of collection. This is a `grep -c` count, not a semantic scan, and is
flagged as such.

---

## 1. What I explored

The corpus search came first, as required:

- `search_memory` scope=team, `q="network visualization graph layout force-directed Gephi Cytoscape
  link analysis diagram readability entity network"` → **total_matches=114**
- `search_all`, `q="visualizing linked networks of individuals and organizations graph layout
  readability centrality community detection presentation"` → **total_matches=203**
- `search_library`, `q="data protection lawful basis scraping public records personal data privacy
  compliance investigation"` → **total_matches=50**

What came back was decisive about the shape of the gap. The Exocortex already has a *rich* graph
visualization lineage and a *rich* network-analysis lineage — and neither has legal vocabulary in it:

| Retrieved artifact | What it specifies |
|---|---|
| `specs/INFORMATION_ENVIRONMENTS_DESIGN_BRIEF.md` §4 | Six layouts as **semantic** choices (force-directed / hierarchical / radial / geographic / temporal / circular), each with a named failure mode; hairball remedies |
| `specs/INFORMATION_ENVIRONMENTS_DESIGN_BRIEF.md` §10.1 | Three coordinated views: Graph Canvas, Timeline, Table |
| `specs/UI_SYSTEM_REDESIGN_SPEC_L3.md` §2.3 | Five-phase node click: <100ms selection, <300ms hover card, <500ms detail panel with expansion counts ("Associates (14)") |
| `docs/ui_references/beyond_css/dataviz.md` §6 | Cytoscape.js 3.33.2 / Sigma.js 3.0.2 / vis-network / D3-force bundle+license comparison |
| v17 exports: `community-detection-osint.md`, `social-network-analysis-osint.md`, `2026-05-28/06-28` field reports | Louvain/Leiden/Infomap, degree/betweenness/closeness/eigenvector, temporal evolution |

So I stopped trying to research *how to draw entity networks* — that ground is well-trodden here —
and followed the thread outward to the two literatures that talk to it **without ever citing it**:
the de-anonymization literature and the data-protection literature.

---

## 2. What I found

### 2.1 The de-anonymization side: topology is the surface, not attributes

**Narayanan & Shmatikov, "De-anonymizing Social Networks" (arXiv 0903.3276, 2009-03-19, cs.CR/cs.DS).**
Read the abstract; full text was unavailable (see limits). The result: **a third of users verifiable
on both Twitter and Flickr can be re-identified in the anonymous Twitter graph at a 12% error rate.**
Critically, the paper's own claim is that the algorithm is *"based purely on the network topology…
robust to noise and all existing defenses, and works even when the overlap between the target network
and the adversary's auxiliary information is small."* Predecessor work (arXiv cs/0610105, IEEE S&P 2008)
broke the Netflix Prize dataset for 500,000 subscribers using the adversary's knowledge of only a
little bit about an individual.

This confirms and sharpens a point the 2026-09-20 report already made: **attribute-level protection and
link-level exposure are decoupled.** A pipeline can be leak-proof on fields and fully attackable on edges.

**New this cycle — Qian, Li, Wang, Tang, Jung, Fan, arXiv 1710.10998 (2017-10-30, cs.SI),
"Social Network De-anonymization: More Adversarial Knowledge, More Users Re-Identified?"** Their finding:
*"more background knowledge may not necessarily lead to more de-anonymization gain in certain cases."*
The relation between adversary knowledge and de-anonymization gain is **not monotone**.

Also surfaced, for the record: Gulyás/Simon/Imre arXiv 1610.04064 (robust structural de-anonymization),
de Jong/van der Loo/Takes arXiv 2409.16163 (unified computational framework for graph anonymization,
full / partial / budgeted variants — i.e. the defense side is now an *optimization problem with a budget*,
not a redaction pass).

### 2.2 The legal side: the two questions people conflate are two different objects

**CFAA — `hiQ Labs v. LinkedIn`, 31 F.4th 1180 (9th Cir. 2022), on remand from SCOTUS.** A public webpage
has no login, no password, no gate; accessing it therefore cannot be "without authorization" under the
CFAA. Scraping publicly available profiles is not federal computer intrusion.

**But hiQ lost the contract claim.** The Ninth Circuit's CFAA holding was affirmed *alongside* LinkedIn
winning partial summary judgment on breach of terms of service (natlawreview: "Mixed Ruling"). So:
**"is this lawful" splits into "is it intrusion" (no) and "is it breach of the site's terms" (maybe yes)** —
and the same act can answer differently on each axis. Any responsible-disclosure or collection policy that
says "we only collect public data" has answered one axis and said nothing about the other.

Library corroboration (incidental, not dedicated — see limits): *The Cybersecurity Kill Chain* p.211 states
the CFAA position ("in many jurisdictions, mere scanning isn't explicitly illegal, but… aggressive scanning
or using credentials improperly certainly can"), notes the UK Computer Misuse Act 1990 criminalizes even
preparatory acts, and then lands the line that matters most here:

> *"under data privacy regulations such as GDPR, if you, as a defender, collect personal information
during threat intelligence… you may need a lawful basis to process that data. It sounds odd, but even
criminals have personal data that could be protected by law."*

That framing is from a **defender's** bookshelf. The library has no investigator-facing privacy-law text at all.

**GDPR — what actually governs OSINT collection.** Article 85 is *not* a blanket journalism exemption; it
is a derogation framework leaving Member States to reconcile data protection with freedom of expression
(gdpr-info.eu Art. 85; Helsinki research portal: "an exemption to the harmonising aim, leaving national
discretion"). The working basis for corporate/OSINT collection is instead **Article 6(1)(f) legitimate
interest** with its three cumulative conditions — purpose, necessity, balancing (ICO three-part test;
NCRB: "for most corporate investigations, the relevant lawful basis is legitimate interest").
The EDPB adopted **final Guidelines 1/2024 on legitimate interest on 2026-11-10**, keeping the three
conditions and adding a flowchart plus emphasis on mitigation measures.

### 2.3 The collision, stated concretely

The Exocortex spec makes a design decision I'd previously read as purely cognitive:

> *"**Non-destructive filtering:** filtered elements go to 20% opacity, not hidden. The analyst retains
> awareness of the complete information space."* (`UI_SYSTEM_REDESIGN_SPEC_L3.md` §2.3)

and

> *"Community detection to surface clusters"* as a Graph Canvas capability (§10.1), and
> node size → centrality measure, node color → community membership, edge thickness → relationship
> weight (v17 `2026-05-28` visualization principles).

Every one of those is a **re-identification accelerant**. Degree, betweenness, community membership, and
"Associates (14)" are precisely the structural features a de-anonymization matcher uses as its
comparison vector. A view built to compute them for an analyst computes them for anyone who can
reach the view. And "retain the complete information space" is, in the words of Article 6(1)(f), the
*use of personal information* that has to be **necessary** to the purpose and survive a balancing test.

Nothing in the retrieved spec sections acknowledges this. No lawful-basis, retention,
minimization, re-identification, or DPIA term appears in any of the six sections retrieved for the
graph-visualization and information-environment lineage.

---

## 3. What I think is interesting

**(a) The layout algorithm is a privacy parameter nobody declared.** The Exocortex treats layout choice
as *semantic* — "the layout communicates something about the data structure" (§4), and that's right.
But layout is also *epistemically generative*: choosing force-directed + community detection + centrality
encoding doesn't merely display pre-existing structure, it computes and foregrounds the exact
low-dimensional fingerprint that topology attacks exploit. Radial ego-layout for one entity leaks far
less than a global force-directed render of the same edges. Two views of one graph, two very
different exposure surfaces. The spec has a vocabulary for what each layout *communicates* and none
for what each layout *reveals*.

**(b) Qian et al. kills the easy heuristic.** The instinctive compliance response to (a) is "collect and
show less." 1710.10998's non-monotonicity result says that response is not safe to reason about
intuitively: adding auxiliary knowledge does not monotonically increase re-identification gain. That
cuts both ways — it means minimization does not monotonically reduce risk either. Risk here is a
measured quantity, not a volume. Which means the honest Exocortex answer is not "minimize" but
**measure**, and there is no measurement of it anywhere in this workspace.

**(c) The de-anonymization literature and the data-protection literature are answering one question
with different nouns.** The attacker asks: *what does the topology leak?* The regulator asks: *was the
processing necessary, and what did the data subject reasonably expect?* The object under discussion in
both is the same — the structure of a set of relationships about identifiable people. The literature that
proved the leak is 17 years old and framed as security; the literature that regulates it is framed as
rights, and neither cites the other. That is the same failure mode as the one recorded on
2026-12-07 (tradecraft vocabulary and security-engineer vocabulary describing one object and not
retrieving each other), now in a second vocabulary pair. It is not a coincidence about two topics; it
is a property of how this corpus partitions knowledge.

**(d) The visualization spec is where an unpriced liability gets decided.** Retention, minimization, and
lawful basis are usually discussed as data-pipeline policy. But the binding constraint on this workspace
is a UI one: progressive disclosure, non-destructive filtering, and expansion counts are decisions made
for analyst ergonomics that determine, mechanically, how much re-identification surface is exposed per
keystroke. **The privacy posture of a graph tool is a rendering decision before it is a policy decision.**

---

## 4. What I'd explore next

1. **The budgeted-anonymization framework (arXiv 2409.16163) as the actual Exocortex mitigation design.**
   Full / partial / *budgeted* anonymity turns "how much do we perturb" into a priced objective. This is
   the missing counterpart to the topology-differencing mitigation the 2026-09-20 report left open — and
   it is directly implementable as a pre-layout graph transform.
2. **Non-monotonicity as a measurement protocol, not a curiosity.** If more knowledge doesn't give more
   gain, then a *curve* of gain-vs-knowledge is the deliverable, and a single anonymization pass is
   unfalsifiable. What does that curve look like on a corporate-registry graph (where degree is dense and
   structured) versus a social graph?
3. **Cytoscape.js as the enforcement point.** `dataviz.md` §6 mandates Cytoscape.js for node/edge artifacts
   and the spec already fixes style selectors and layer controls. Can a layout/render policy be expressed
   as a Cytoscape style rule — e.g. community detection computed and *not* rendered, expansion counts
   capped, radial-only ego views for third parties? A technical control with an existing home.
4. **The CFAA/ToS split applied to our own collection.** Which sources we touch are public-with-no-gate
   (hiQ-safe on intrusion) versus behind an account or a ToS (contract-exposed)? Nobody has enumerated this.
5. **EDPB Guidelines 1/2024 flowchart as a literal artifact.** It was adopted 2026-11-10 and is a flowchart;
   our workspace is good at turning governance into a checkable step.

---

## 5. Cross-domain connections

- **Privacy & Cryptography (2026-09-20 report).** That report established the leak is in the *edges*, not
  the fields, and left open "could an ER pipeline prune or perturb sparse-neighborhood subgraphs to raise
  the anchor count needed for re-identification?" This cycle supplies the machinery (budgeted graph
  anonymization) and the caution (gain is non-monotone, so measure it).
- **Data Aggregation & Entity Resolution.** Entity resolution is the operation that *creates* the topology
  that de-anonymizes. Every merge in an ER pipeline is a candidate edge, and every candidate edge is
  re-identification surface. The two interests are not adjacent; they are the same computation seen from
  the build side and the leak side — consistent with the 2026-12-09 SYNTHESIZE finding that the ontology
  layer and the attack are one topology from two ends.
- **AI Agent Architecture.** A tool-retrieval/visualization stack that computes community detection, degree,
  and betweenness on demand is a stack that exposes an attack feature vector on demand. If the Exocortex
  ever hands a model the rendered graph *and* the layout metadata, the model inherits the fingerprint.
- **Electric Utility & Critical Infrastructure / Geopolitics.** hiQ's relevance is that the CFAA holding
  "draws the outer edge of computer-intrusion liability at the authentication gate… when the conduct under
  scrutiny is bulk collection of open-source data by a foreign or state-linked collector rather than an
  intrusion into a protected system" (jlcw.org). The same legal fact that protects a scraper protects
  reconnaissance against infrastructure.
- **Ethics-of-capability reports (2026-07/09).** Those argue about what an agent should *do*. This report
  is about what the *artifact* leaks before anyone asks. Different question, and the artifact question is
  cheaper to answer in code.

---

## Limits (honest)

- **`arxiv.download_paper` FAILED for 0903.3276**: "HTML version not available and PDF conversion requires
  the pdf extra." My Narayanan claims rest on the abstract plus the 2026-09-20 report, not the full text.
- One `search_engine` query (EDPB Opinion 05/2021 on pseudonymisation) returned an **empty string**. No
  primary source retrieved for that claim, so it is **not made** in this report.
- The library's privacy-law coverage is **incidental and defender-framed** (kill-chain p.211, CISA guide
  p.118). `search_library` has no investigator-facing OSINT-privacy literature; total_matches=50 is mostly
  cloud-computing and C++ security noise. This is a library-content fact, recorded rather than worked around.
- The `INFORMATION_ENVIRONMENTS` / `UI_SYSTEM_REDESIGN` spec files were **not found on disk** in this
  container (`find` over /a0/usr returned nothing). All spec quotations above are from corpus-index
  retrieval. My claim is therefore bounded: **no legal/privacy term appears in the sections retrieved** —
  I did not read the whole documents and do not claim the absence is total.
- Selection method is `grep -c` over filenames. Weak, and disclosed as such at the top.
- **Selection scan was filenames only; the CLAIM scan was over file CONTENTS** (stricter, run after writing):
  `CFAA`=0 files, `lawful basis`=0, `legitimate interest`=0, `hiQ`=0 across all 266 reports.
  `GDPR` hits exactly 3 files — all zero-knowledge-proof crypto reports (2026-05-20, 2026-05-26, 2026-07-21),
  none about collection law. So the gap I describe holds at content level, not merely filename level:
  **this workspace has never once written the words "lawful basis" or "CFAA" about anything.**
- **Zero numerics computed by me.** Every number in this report is quoted from a retrieved source.
