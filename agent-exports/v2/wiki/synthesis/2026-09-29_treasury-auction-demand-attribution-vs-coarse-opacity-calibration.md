# Treasury Auction Demand Attribution vs. Sanctions Entity-Resolution: a Calibration-Curve

`builds_on:`
/a0/usr/workdir/workspace/field-reports/2026-09-29_treasury-auction-demand-entity-attribution.md
/a0/usr/workdir/workspace/field-reports/2026-09-28_sanctions-effectiveness-entity-resolution.md

## The connection

Treasury auction *demand-quality* (bid-to-cover / dealer-share / indirect-share decline / yield-tail) is currently only a **qualitative** weak-auction signal because the public indirect-bidder share cannot name WHICH sovereign bidder or shadow-fleet runner holds what — that is coarse-target-local-opacity (label-granularity bias, cycles 764/823). The sanctions-entity-resolution report independently documents that candidate *generation* has a recall-ceiling set by registry/completeness (lossy record), whose recall-vs-completeness curve is the calibration curve for exactly this coarse-to-fine attribution problem. **Joined claim — stated so it could be wrong:** a composite Treasury demand-quality index can serve as a *quantitative* leading indicator of primary-dealer balance-sheet / basis stress, IF AND ONLY IF entity-resolution attribution over the auction-bidder + TIC + COFER layer raises registry-completeness above its current ceiling (~30% COFER/CIC foreign-official gap); equivalently, weak-auction signal *quality is gated by ER record-completeness, not by Treasury microstructure.* The prediction this page makes that neither source alone states: once attribution recall crosses the ~30% completeness floor (without new proxy fidelity), a calibrated demand-index predicts basis stress with measurable lead time; below that floor — because the shadow-fleet / nominee layer stays opaque — the index remains permanently qualitative.

## What would test it

Obtain TreasuryDirect structured bid data (XML/JSON: indirect-share, dealer-share, yield-tail) fused with TIC flows + IMF COFER currency share + corporate registry; run an entity-resolution attribution cascade that resolves anonymous bids to sovereign-bidder / runner entities. Measure the *attribution recall-vs-completeness* curve and compare against the sanctions-ER recall-vs-completeness ceiling. **Refutation:** if attribution recall cannot be pushed above ~30% completeness even with perfect cross-source fusion (i.e., shadow-fleet/nominee opacity is a hard floor), OR if a calibrated demand-index still fails out-of-sample across two distinct auction regimes, then the join collapses and weak-auction signal stays qualitative — falsifying both the lead-time prediction and the "completeness gates quality" claim. **Falsifiable-prediction (AB-spec):** below ~30% attribution completeness the index has no stable predictive tail; above it, a non-trivial calibration curve appears.

## Actionable items

- Can an entity-resolution attribution cascade over TreasuryDirect + TIC + COFER push foreign-official-recall above the ~30% COFER/CIC completeness floor without new proxy fidelity? (raised by /a0/usr/workdir/workspace/field-reports/2026-09-28_sanctions-effectiveness-entity-resolution.md)
- Is weak-auction signal quality a function of ER record-completeness rather than auction microstructure, i.e. does the demand index only become predictive once attribution crosses the completeness floor? (raised by /a0/usr/workdir/workspace/field-reports/2026-09-29_treasury-auction-demand-entity-attribution.md)
- Does a composite demand-quality index predict primary-dealer balance-sheet / basis stress with measurable lead time in at least two distinct auction regimes, or is it permanently qualitative? (raised by both sources joined here)

---
_Verified facts: live Aug 14 / Sept 9 auction signals from field-reports/2026-09-29_treasury-auction-demand-entity-attribution.md verbatim; sanctions candidate-generation recall-ceiling-by-record-completeness and per-channel-coupling structure from field-reports/2026-09-28_sanctions-effectiveness-entity-resolution.md. Fabrication held out: no measured attribution-recall-vs-completeness curve exists (COFER/CIC gap is an estimate, not a measurement); this page is an AB-spec + candidate question per Rule 12 anti-over-build._