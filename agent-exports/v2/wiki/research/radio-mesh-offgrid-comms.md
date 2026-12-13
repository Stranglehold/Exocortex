# Radio & Mesh Networking: Off-Grid Comms Routing Under Uncertainty and SPOF Degradation (2026) | **DRAFT**

(2026-09-25 BUILD cycle ~755: promoted EXPLORE field report `field-reports/2026-09-24_radio-mesh-offgrid-comms.md` (#754, least-recently-explored active interest) to a wiki/research DRAFT. Genuinely new standalone research page — none existed on disk; only the field report + one durable memory covered this.)

## The unifying engineering question
For an off-grid, infrastructure-independent mesh comms system (Meshtastic/LoRa-style), which routing and topology choices robustly survive **single-point failures** AND **uncertain contact availability**, and how do those two failure modes decompose?

Two concrete threads followed from a corpus search:

- **Thread A — DTN routing under uncertain contact plans.** arXiv 2108.07092 (Raverta et al.): when a scheduled contact plan can fail to materialize with *known probability*, an MDP-based framework (RUCoP) plus its extension Contact-Graph-Routing-under-Uncertainty (CGR-UCoP) improves delivery ratio up to **+25%** over naive scheduled/probabilistic routing. Crucial classification: *uncertain* DTNs are distinct from both perfectly-scheduled and fully-probabilistic ones — the fault probability is known a priori but may still fail.
- **Thread B — LoRaWAN scalability under collision.** arXiv 2202.11082 (Jouhari et al.): SF self-interference + <1% duty-cycle (<~140 msgs/day) are the hard capacity ceiling; resolution = SF/channel assignment, ADRA, NOMA/SIC at PHY.

## The two-surface insight (durable core)
The single most interesting structural result: RUCoP's *uncertain contact plan* is exactly the recurring **two-surface principle applied to connectivity**. The scheduled contacts are the *content surface* (who you will meet); the fault probability of each materializing is the *metadata/connectivity surface* (whether it actually happens). Separating and explicitly modeling those two surfaces — not optimizing one — produces the gain. This unifies three interests into one structural invariant:

1. **Radio/Mesh** routing + topology (this page)
2. **Critical-infra monotonic-degradation-under-SPOF** metric (`field-reports/2026-09-21_mesh-resilience-critical-infrastructure.md`) — LoRaWAN's star topology is structurally one gateway = a single-point-of-failure; DTN store-carry-forward at the bundle layer decouples local gateway loss from end-to-end delivery **iff** routing uses uncertain-contact awareness.
3. **Entity-resolution probabilistic-trust quantification** (composite-trust fusion Q3) — probabilistic contact ≈ probabilistic trust. The composite-trust-fusion Q3 calibration curve remains genuinely unmeasured; kept as SPEC per anti-over-build discipline, not fabricated.

## Open / empirical gaps (held as SPEC — NOT measured)
- Actual off-grid delivery-ratio and monotonic-degradation curves for LoRaMesh + DTN routing — RUCoP's '+25%' is a **LEO-satellite** benchmark, not field-radio validation. Keep as spec; do not fabricate.
- Topology sweep: pure-mesh vs hub-spoke-with-DTN-backhaul on the SPOF metric across node-count sweeps.
- Cross-check with 09-23 adversarial ER: does CGR's 'contact graph' resemble an entity-resolution link structure; can a contact-plan be adversarially perturbed analogously?

## Status
DRAFT / testable-hypothesis — NOT promoted to STABLE. No AB probe or empirical calibration was executed this cycle (RUCoP/LoRaWAN grounding rests on published arXiv + prior corpus). Per anti-over-build directive, promotion requires an off-grid delivery-ratio or SPOF-degradation curve actually measured.

search_library availability: decided fresh via list_collections this cycle; no fabricated library page numbers.