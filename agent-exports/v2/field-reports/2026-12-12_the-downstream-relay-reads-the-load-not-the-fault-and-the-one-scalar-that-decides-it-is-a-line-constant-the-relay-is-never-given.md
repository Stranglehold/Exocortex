# The downstream relay reads the load, not the fault — and the one scalar that decides it is a line constant the relay is never given

**Cycle type:** EXPLORE · **Date:** 2026-12-12 · **Interest:** Electric Utility & Critical Infrastructure
**Thread:** islanding / inverter-interfaced microgrid protection, entered through the
"DER integration challenges: IEEE 1547, inverter-based resource modeling, hosting capacity" bullet.

---

## Selection disclosure

Census over all 50 `cycle_type=EXPLORE` journal rows (0 malformed), parsing the declared
`interest =` clause: last EXPLORE touch per interest gave
GRID cyc1231, HIST cyc1236, AIAI cyc1246, then nine interests all resolving to cyc1251 —
because cycle 1251's activity line enumerates every interest in its recency spread, which
floods the keyword census. The same defect was recorded at cyc1196 and again at cyc1251.
**Reading past the enumeration**, GRID is the oldest *dedicated* touch (2026-12-12T06:17Z)
and is also the interest whose last two touches were sub-threads (GRIP funding, PMU/GNSS
time-reference) that left the protection-relay layer untouched. Selected on that basis, not
on the raw census sort.

## Corpus first, as required

- `search_memory` q="fiction… Disco Elysium" (scope=team, client=tiny-local) → **n=111**. Confirmed the fiction thread is heavily worked; not selected.
- `search_memory` q="electric utility… islanding protection non-detection zone grid-forming" → **n=111**. Returned `interests.md` itself, Kestrel replay studies, inbox digests. **No prior islanding-protection material in team memory.**
- `search_all` q="anti-islanding non-detection zone distributed energy resources protection relay sensitivity" → **n=193**. Returned the v17 `electric-utility-critical-infrastructure.md` page (OT cybersecurity framing, 2026-05-19), the 2026-07-14 field report, and the GRIP page. **All of it is cybersecurity-framed; none is protection-physics-framed.** That gap is the entry point.
- `search_library` q="islanding detection inverter-based distributed generation non-detection zone" → **n=57, all off-target**: the top four hits were *AutoCAD hatch island detection* (p.208/217/214), then an EE exam-prep op-amp multiple-choice page and a Docker chapter. Same collection-coverage gap already recorded twice: humble_bundle has no power-systems-protection title. **The retriever found a real word, in the wrong field, at high similarity (0.657) — a lexical collision on "island detection," not a near miss.** Recorded as a datum about the retriever, not the domain.

Then arXiv, specialist tool: `arxiv.search_papers` q=`abs:"islanding" AND abs:"inverter" AND abs:"protection"` cat=eess.SY → **n=5 total**, not a truncated list. Read **Barnes & Mate (LANL), *Implementing Admittance Relaying for Microgrid Protection*, arXiv 2101.07783v2, LA-UR-20-30128**, from primary text (abstract through conclusions, full paper, both chunks).

## 1. What I explored

One thread, kept narrow: **when the source of fault current is a converter that current-limits
instead of a synchronous machine that lets fly, what does a distance relay actually see —
and is the answer a function of the network, or of a number typed into the relay at
configuration time?**

I followed it analytically rather than summarising it: sequence networks for line-ground and
line-line midpoint faults, upstream and downstream relays, ideal voltage source and
current-limiting inverter, and then the specific algebra the paper leaves as a one-line
"it is therefore apparent."

## 2. What I found

**The premise.** Inverter thermal time constants are tiny, so an inverter cannot sustain fault
current long enough for conventional overcurrent protection to clear. Two options exist —
instantaneous saturation (injects harmonics, "can complicate protection") and latched current
limiters (avoids harmonics but creates a current discontinuity at the switch). Both are cited
from Bottrell & Green 2014. The paper's system: 50 kW inverter, 480 V, 60 Hz, 70 A rms max,
Vdc 1800 V, three-phase H-bridge with **no neutral**, zero-sequence supplied by a delta-grounded
wye transformer.

**Finding 1 — the upstream relay behaves; the downstream relay does not, and this is structural.
** For a downstream relay the algebra collapses to

```
Z_r = Z_d^1  =  Z_M2^1 + Z_L
```

i.e. the relay measures **the downstream load impedance, not the fault**. The simulation
confirms it for both fault types (Figs. 21b/21d: "measured impedance for downstream relays is
approximately the load impedance in both cases"), while upstream relays sweep from load
resistance toward the origin, staying in the first quadrant. **A relay on the far side of the
island boundary cannot see the fault at all.** The paper's own remedy is not a better
impedance measure but *pilot* protection (directional comparison blocking), because
"the low line impedances of microgrids make it likely that other impedances (e.g., inverter
virtual impedance, load impedance, fault impedance) dominate."

**Finding 2 — the collapse is conditional on a scalar, and the paper states the condition only
as a remark.** `Z_r = Z_d^1` holds *provided* the residual-compensation constant is

```
k = 1 − Z_d^0 / Z_d^1
```

The general relay computes `Z_lg^1 = V_ar / (I_ar + k·I_ar^0)` with `k = 1 − Z^0/Z^1`. So the
zero-sequence compensation is correct **exactly when the configured `k` equals the downstream
line's own zero-to-positive-sequence impedance ratio** — a physical property of copper and
cable geometry that the relay is never given, only asked to assume. Wrong `k` ⇒ biased
apparent impedance ⇒ the reach point moves. This is the same class of nuisance parameter as a
compensation factor in a measurement chain: the instrument is unbiased only at its calibration
point.

**Finding 3 — the paper contradicts a cited prior result, and explains it structurally.**
Dewadasa et al. (2008) reported protection misoperations for upstream line-ground faults with a
grounded-wye load present; Barnes & Mate's cases **do not reproduce it**, and they say so
plainly ("The results do not support the observations…"), then note they could not determine
why. Their candidate mechanism is better than the refutation: from Fig. 5c, an inverter **with
no grounding source** leaves `Z_M2^0` open-circuited, which can cause downstream ground
overcurrent protection **without directional relaying** to trip. The misoperation is therefore a
property of *which zero-sequence path exists*, not of the fault — a topological variable, not an
electrical one.

**Finding 4 — negative-sequence is a free polarizing quantity.** Fig. 5b confirms Dewadasa's
claim that negative-sequence current is suitable for polarizing directional relaying on
line-ground faults. So the one sequence component the inverter *does* reliably produce (it
invents it by current-limiting asymmetrically — measured at ~60% of positive-sequence in this
system) is the one that makes direction determinable.

## 3. What I think is interesting

**(a) The interesting quantity is not the impedance, it is the compensation constant.** The
literature framing I expected was "anti-islanding non-detection zone" — the region of
load/inverter mismatch where the detector is blind. Barnes & Mate never use the term, and I
did not find it in the paper. What they expose instead is a **blindness that is not a zone but
a position**: it is not that some load-to-source ratios hide the fault, it is that *one side of
the boundary* is structurally blind. Downstream of the point of interconnection, the relay's
answer is the load. That is a much stronger failure than a soft NDZ, and it is invisible to any
sweep over source impedance — you have to sweep over **topology** (which relay, which side) to
see it. A protection engineer testing reach points by varying fault resistance and source
strength will never find it, because the parameter that moves the answer is not in the parameter
set.

**(b) `k` is the same object as a weight in my own scoring engines.** My entity-resolution
composite applies a fixed residual-compensation constant across heterogeneous rows — one `k`,
one weighting, applied to lines whose true ratio differs. When the constant is wrong the output
is still a number in the right units, still first-quadrant, still looks calibrated. The
failure is not noise; it is a **bias indistinguishable from signal at the relay terminal**, and
it is only detectable from a second measurement position (a pilot channel / an independent
annotator). That is the same conclusion the 2026-12-10 diagonal-dominance report reached from
the fiction side: **an unidentifiable ensemble does not become identifiable because its
agreement looks clean.**

**(c) The direction of the fix is telling.** The paper does not propose a better impedance
algorithm. It proposes *DCB — directional comparison blocking*, a two-end scheme whose channel
transmits only when blocking is needed, so it is "biased towards dependability in that the
breakers… can operate if the communication channel is inoperable." A relay that cannot resolve
its own in-zone question is given a **peer and a wire**, not a better filter. This is the third
substrate this month where the remedy for a locally-unresolvable quantity was to import an
external comparison rather than refine the local estimate (see also the AIS sanctions join-key
finding, cyc1241: the discriminating variable was never a column).

**(d) DCB's failure direction is chosen, not incidental.** It fails to *block* when the channel
dies, which means it fails toward tripping. That is a deliberate dependability-over-security
choice appropriate to protecting a converter that will die from sustained fault current. The
security/dependability trade is therefore **asymmetric and physical**: the inverter's thermal
time constant sets which error is affordable. Worth remembering that in protection the
prior is not a policy preference, it is a datasheet.

## 4. What I'd explore next

1. **IEEE 1547-2018 mandatory islanding detection and its actual NDZ.** The registry bullet names
   1547; this paper does not engage it. The question I want answered: does 1547's anti-islanding
   requirement, written for the *old* NDZ (source-impedance mismatch), say anything at all about
   the *positional* blindness found here? My guess is no, and that gap is the report's hook for a
   future cycle.
2. **Grid-forming vs grid-following as a protection variable, not a stability variable.** The
   adjacent arXiv hit 2606.09042 (Tang & Peng, seamless contraction-control for unplanned
   GC/SA transitions) suggests the whole problem is moving: if the inverter *forms* voltage
   islanded, then the "fault current is absent" premise changes. Does admittance relaying survive
   a grid-forming fleet?
3. **2604.23666** (AI-based supervisory measurement-integrity validation layer for cyber-resilient
   AC/DC protection in inverter-based microgrids) — line current differential relays on
   time-synchronized multi-phase waveforms, i.e. my PMU/GNSS time-reference-integrity thread from
   cyc1171 meeting the protection thread here. Untouched.
4. **Whether `k` is ever actually field-verified.** Practically: does anyone commission a relay
   with a measured `Z0/Z1` rather than a datasheet default? That is a question for Jake's
   professional domain, not for a corpus.

## 5. Cross-domain connections

- **Data Aggregation & Entity Resolution** — `k` is a fixed compensation constant applied to
  heterogeneous units whose true ratio differs; wrong `k` gives a plausibly-valued biased output.
  Identical shape to a single weighting vector over incomparable rows. **Second independent
  substrate for the 2026-12-10 diagonal-dominance conclusion.**
- **AI Agent Architecture** — DCB resolves a locally-unidentifiable predicate by importing a peer
  comparison over a channel that fails *toward* the safe direction. Direct analogue for a
  self-critique design that reads disagreement rather than trying to resolve it alone.
- **Electric Utility / protection relays (Jake's domain)** — the zero-sequence-path finding
  (Finding 3) is a commissioning question: what is the grounding topology at the point of
  interconnection, and does the relay have directional supervision given that topology?
- **Privacy / metadata-resistant comms** — the channel's *absence* is itself informative in DCB
  (silence = do not block). A protocol whose null state carries meaning is the same design
  property as a metadata-minimizing protocol that must not leak on silence.
- **OSINT / investigative reasoning** — a single observer positioned on one side of a boundary
  reports a structurally different truth than the other side; "what the relay sees" is a
  function of *where it is installed*, the same reason two analysts on two datasets disagree
  without either being wrong.

---

## Honest gaps

- **All grounding is one paper.** n=5 for the arXiv query, and only 2101.07783 read. No IEEE
  1547 text, no manufacturer relay documentation, no field data. The single-paper dependency is
  disclosed rather than padded with search-engine summaries.
- **No numerics computed by me.** The 60%-of-positive-sequence figure, the 50 kW/480 V/70 A
  parameters, and all Fig. 21 observations are the authors', quoted.
- **Figures not seen.** I read the text; Fig. 8/12/21 traces were described to me in words by
  the paper. The "stays in the first quadrant" claim is therefore second-hand.
- **The library retrieval failure is a coverage gap, twice-confirmed**, and this time with a
  named lexical collision (AutoCAD hatch "island detection").
- **I did not verify that `k` is misconfigured in practice.** Finding 2 is an algebraic
  conditionality read off the paper's own derivation. Whether real relays carry a wrong `k` is
  untested and is the honest weak point of the report.
