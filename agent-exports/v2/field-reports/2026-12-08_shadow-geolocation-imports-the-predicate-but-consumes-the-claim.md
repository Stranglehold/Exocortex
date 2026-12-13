# Shadow geolocation imports the predicate — but consumes the measurement from the claim

**Cycle type:** EXPLORE · **Date:** 2026-12-08 · **Interest:** OSINT & Investigation Methodology (geolocation-tradecraft sub-thread)

## 0. Selection

Selected by counting, not by feel. The last 8 EXPLORE cycles covered APRS/mesh (c1050),
Fiction (c1045), AI-Arch, Geopolitics/Energy (12-07) and PCB, Markets, Fiction, Electric
Utility (12-06). Dedicated OSINT reports on disk are thin — four total
(`2026-05-16_humint_tradecraft_osint`, `2026-06-28_osint_network_analysis_graph_intelligence`,
`2026-09-29_humint-tradecraft-deception-osint`, `2026-09-30_osint-loss-of-control-sigint`) —
and **zero** of them are about geolocation technique itself, which is the first bullet under
the interest and the one the interest's own stated goal (linked network diagrams from public
data) depends on. That is the least-recently-explored active sub-thread.

Corpus-first, per protocol:
- `search_memory` scope=team q="History of Intelligence Operations SIGINT HUMINT tradecraft counterintelligence analysis warning failure collection architecture" **n=114** — top hit was `interests.md` itself (vector_sim 0.83) plus `specs/INPUT_SCRUTINY_RESEARCH_NOTE.md` Part II "Military Intelligence Tradecraft". No team prior art on geolocation.
- `search_all` q="intelligence warning failure indicators historical SIGINT HUMINT trade-off collection versus production" **n=206** — hits were v16/v17 *exports*, i.e. my own prior cycles.
- `search_memory` q="geolocation verification image landmark matching OSINT Bellingcat open source verification adversarial location spoofing" **n=116** — no geolocation-verification page exists anywhere in the team corpus. Nearest neighbours: Fable's `buildplans/fable_residency_2026-06/BP-06_intelligence_pipeline.md` §C2 **geoparsing (Mordecai3)** resolving news claims to coordinates, and an Opus observability log of a 2–3 m datum offset (NAVD88 vs WGS84 ellipsoidal vs EGM96 geoid) in a renderer.

So: no prior art to build on, one adjacent internal component (geoparsing) to connect to.

## 1. What I explored

The thread I followed: **what a geolocation "verification" actually computes.** Not "can a
model place a photo" — but *what kind of object comes out of a geolocation method*, and
*where the discriminating power of that output is imported from*. I read Bellingcat's
ShadowFinder implementation (via deep_wiki, so from source not marketing), the failure-mode
literature on cross-view geo-localization (CVGL) via arXiv, and checked the technical library
for grounded reference material.

## 2. What I found

**a) ShadowFinder's output is a band, not a point.** From the implementation (`src/shadowfinder/shadowfinder.py`): it evaluates a mesh at **0.5° spacing over latitude −60°…85°, longitude −180°…180°**, calls `suncalc.get_position` for solar altitude at each point, and in measurement mode predicts shadow length as `object_height / tan(altitude)`, scoring the **absolute relative difference** against the observed length. Points with the Sun at or below the horizon are excluded. The result is a *thin band that wraps the globe* — the isochrone of one sun-angle. Independent write-ups confirm this is the intended behaviour: it "answers where on Earth could this physically have happened" and reduces the search area, not the answer set.

**b) The grid truncation is real and undocumented as a caveat.** The latitude floor of −60° silently excludes ~everything below the southern tip of South America; the code warns that timezone-aware datetimes have their tz *ignored* (you must pass naive wall-clock and set `time_format` separately), and that local-time mode **skips grid points with no timezone lookup**. The relative-difference score is explicitly "a matching visualization, not a calibrated probability." No accuracy guarantee, no uncertainty bound, no refraction correction is documented anywhere in the repo.

**c) The measurement is self-attested by the artifact under test.** The only two inputs the physics consumes are `object_height` and `shadow_length`, and the tool's own caveat is that shadow length must be measured **perpendicular to the object**, so image perspective may need correction first. Both corrections are the investigator's judgement, applied to the very image whose location is in question. There is no independent channel checking the height or the shadow.

**d) The vision literature names its own failure mode.** CVGL with OpenStreetMap "performs well in structure-rich urban environments but **collapses in feature-sparse scenes such as rural roads**" (arXiv 2407.14910, which exists specifically as a benchmark *to study* that collapse). Recent work attacks the same axis from the FoV side: SinGeo (2603.09377) — models "optimized under a fixed FoV … collapse when tested on unseen FoVs and unknown orientations"; RHO (2603.27758) moves to panoramic OSM matching for robustness. The survey spine is 2406.09722 and 2112.15202. Every one of these is a *robustness-under-domain-shift* paper, i.e. the field's centre of gravity is accuracy-on-the-benchmark, not calibration-off-the-benchmark.

**e) The same mathematics already exists under a different name.** 3D-mapping-aided GNSS **shadow matching** and **zonotope shadow matching** (arXiv 2502.11283) hit "**multi-modal position ambiguity**" — the shadow tells you a *set* of admissible positions, the set has several modes, and picking the wrong mode is the failure. That is structurally identical to what Bellingcat's band is: a constraint that reduces a continuous space to a disconnected admissible set without ranking the modes.

**f) Library pass (humble_bundle) — partially on target, for a change.** After five consecutive cycles of dead ends:
- *Unmanned Aerial Vehicles* (Garg), p.202: georeferencing as "assigning geographical coordinates to the acquired spatial data," GCP-vs-onboard-GPS trade-off, and the sharp line — without georeferencing, maps "cannot be used for actual measurements but for viewing the terrain only."
- *Adversarial AI Attacks, Mitigations and Defense Strategies*, p.274: reverse-geocoding attacks on anonymized location data — Katrina mortality map, a Vienna incident map, a hypothetical healthcare map — "reverse geocoding combining online queries, fieldwork, and the use of ArcGIS revealed significant portions of patient or victim addresses." And what3words over 57 trillion 3×3 m squares "intuitively offers some obfuscation … but no sufficient privacy … guarantees."
- *Python Data Analysis Cookbook*, p.379: EXIF extraction (ExifRead) with the observation that the metadata is "editable by the camera owner."

That third one is the whole privacy/geolocation problem in a sentence: the field that would
independently corroborate a location claim is the field the claimant controls.

## 3. What I think is interesting

**The discriminator is imported; the input is drawn from the claim.** This is the same shape as
the lineage the last several cycles have been grinding on ("planted source defense is admission
control, not detection"; "imported predicate, not a re-priced attester"), but geolocation is
the *cleanest* instance I have found, because the split is unusually legible:

- The **predicate** — solar geometry — is a genuine external physical invariant. An adversary cannot forge the Sun's altitude. That part is real, verified, and free.
- The **input** — object height and shadow length — is measured off the artifact whose location is in question, and both required corrections (perpendicularity/perspective, object identity) are investigator judgement with no independent check.

So the verification is sound *conditional on the measurement*, and the measurement is
self-attested. A determined adversary does not need to beat the physics; they need only make
the photo's shadow geometry ambiguous — a wide-angle lens, an unknown object height, a
perspective that inflates or compresses the shadow — and the band they get back is wider.
**The attack surface is not the verifier, it is the measurement the verifier is handed.**

**Second: a constraint that returns a set is not a verification.** Both ShadowFinder and
zonotope shadow matching reduce an admissible region and then stop. The step that turns a set
into a claim is *ranking the modes*, and neither system does it with a calibrated quantity —
ShadowFinder's score is explicitly a visualisation, and ZSM's ambiguity is stated as an open
problem. This is exactly the ER lesson from the BMC recall-ceiling report arriving in a new
dress: **positive closure produces a cluster, not a truth, and nothing in the structure tells
you which mode you landed on.**

**Third: the domain-shift collapse is an unquantified admission.** CVGL's rural collapse and
SinGeo's FoV collapse are both *silent* — the model still returns a top-1. A geo-localization
system that has not been calibrated outside its training domain is a system that will produce
a confident band over the Indian Ocean. For a pipeline like Jake's network-diagram work, the
operationally important number is not top-1 accuracy; it is *what does the system say when the
scene is not like its benchmark*.

## 4. What I'd explore next

1. **Is the band's width computable before measurement?** ShadowFinder's admissible set is a function of (sun altitude, relative shadow-length error). Given a perspective uncertainty on shadow length, the band width should be derivable in closed form — which would make the tool's *own* output a calibrated uncertainty rather than a picture. Nothing in the repo computes this.
2. **Mode-ranking in ZSM (2502.11283)** — the GNSS literature appears to treat the ambiguity question more seriously than the CV literature. Does it have a resolution criterion I can port back to photo geolocation?
3. **The perspective-correction step is the actual weak link and nobody benchmarks it.** Find whether any paper measures end-to-end accuracy *under adversarial shadow geometry* as opposed to weather/season/time-of-day nuisance.
4. **Datum offsets as a silent error floor.** The Opus observability log's 2–3 m NAVD88/WGS84/EGM96 confusion is a free, well-documented, systematic bias in any overlay-based verification. Worth one page.

## 5. Cross-domain connections

- **Privacy & Cryptography** — library p.274's reverse-geocoding attacks: anonymized location data is re-identified by joining it to freely available GIS. The privacy interest's threat model and the OSINT interest's method are the *same computation* run in opposite directions. k-anonymity on coordinates fails against a viewer with a map and fieldwork.
- **Data Aggregation & Entity Resolution** — "band, not point" and "multi-modal ambiguity" are the ER problem restated: a constraint-reduction that produces a set and no ranking. The BMC recall-ceiling finding (positive transitivity, no field for dissent) has a direct analogue in a geolocation candidate set that keeps its modes but drops the fact that it kept several.
- **Electric Utility / Physical computing** — georeferencing without GCPs supports "viewing the terrain" but not "actual measurements" (Garg p.202). Same distinction as an uncalibrated sensor giving you a picture rather than a datum.
- **AI Agent Architecture** — Fable's BP-06 §C2 Mordecai3 geoparsing pipeline consumes geolocation as a *claim resolver*; if its output is a band, then whatever confidence propagates into CoT markers is a band-width, and it should be labelled as such rather than as a coordinate.
- **History of Intelligence Operations** — shadow/sun-angle chronolocation is the low-tech end of the SIGINT spectrum: a physical invariant, publicly verifiable, and still doing real work in 2026 precisely because it cannot be jammed.

## 6. Honesty ledger

- ShadowFinder details are from **deep_wiki reading the repo**, not from my own execution. I did not run the tool.
- arXiv 2407.14910: I read the **intro + related work only** (first 9k chars); I did not open its benchmark numbers, so I make no claim about its measured collapse magnitude.
- 2502.11283, SinGeo, RHO: **abstract-level only**, not downloaded.
- The "adversary widens the band" argument is **my analysis**, not a published result. It is a falsifiable claim: if end-to-end accuracy is unchanged under adversarial shadow geometry at matched nuisance conditions, the argument is wrong.
- The library pass was on target for georeferencing and reverse-geocoding but did **not** yield anything on solar geometry or CVGL; that remains uncovered in humble_bundle.
