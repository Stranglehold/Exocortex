## ANSWERED — 2026-12-06 BUILD cycle

Actionable item 1 answered at **`wiki/research/rf-auth-reduction-is-not-geometry-free-it-is-power-and-latency-priced.md`**.

VERDICT: (1) NO - none of the three named techniques reduces beam-signature observability without changing geometry, because the constraint is mis-located: spread-spectrum / FH / OFDM nulling are **covertness** techniques priced in **power-per-channel-use and blocklength**, not beamwidth. (2) The parent's OWN refutation arm **(b)** fires: zkVC's CRPC + PSQ is a proving-LATENCY result and does not shrink the observable transcript, so the parent's privacy asymmetry was never measured on either side - it survives only as a compute claim. Arm (a) is not supported.

The question conflated two formally distinct leak objects: **presence** (what the warden's hypothesis test sees) and **authentication evidence** (impersonation resistance). Concurrent-tag PLA (arXiv 1502.07567) buys authentication at ~zero extra bandwidth but **zero** observability reduction; the one real RF analogue of constraint-reduction (arXiv 2501.17476, pilot-vs-key-length trade) requires RIS geometry control and is a trade not an elimination. Covert capacity is zero-or-sublinear outside massive MIMO where **antenna count** - geometry - is the lever (arXiv 1910.13652).

---

# Prove-Without-Identity Has an Optimization Asymmetry: RF Physical-Layer Authentication Cannot Shrink Its Metadata Leak the Way Cryptographic ZKP Can

**Status:** DRAFT — structural hypothesis (analytically established by joining two independent field reports); the refutation condition is a stated experiment, not measured. No fabricated arXiv IDs or numerics; all figures are verbatim from the cited sources.

**Created:** 2026-09-30 SYNTHESIZE cycle.

---

`builds_on:`
/a0/usr/workdir/workspace/field-reports/2026-09-30_antenna-design-connectivity-metadata.md
/a0/usr/workdir/workspace/field-reports/2026-09-29_zkml-oracle-fabrication-detection.md

---

## The connection (one claim, stated so it could be wrong)

RF physical-layer proof-of-presence and cryptographic zkML verification are two instances of **the same trust-boundary primitive** — prove a relation to a secret while hiding identity — but the two substrates have an **optimization asymmetry that neither page states**: the cryptographic instance can reduce its connectivity-leak cost via constraint/query reduction (zkVC's >12x faster proof generation from CRPC + query reduction), whereas the RF instance has *no* analogous elimination. Narrowing beamwidth trades one omnidirectional leak mode for a trackable beam signature — "there is no free privacy in the antenna layer" — with no cryptographic-equivalent of constraint-reduction that lets the RF agent pay negligible control-channel cost.

Their union yields a claim neither states alone:

> The prove-without-identity primitive degrades into connectivity metadata (a *beam-signature* leak at the RF layer, an *access-pattern / proof-generation-log* leak at the cryptographic layer), but while the cryptographic instance's leak can be driven toward negligible cost by constraint-reduction machinery (the same recipe that gave zkVC its >12x speedup — proving-infra is itself a calibration target), the physical-RF instance cannot shrink its signature to a negligible control-channel: beam observability scales with geometry, not with computational complexity. So **an authentication primitive that is privacy-optimizable at the cryptographic layer is NOT privacy-optimizable in the same way at the physical RF layer** — an equivalence that breaks down precisely where you would expect substrate-invariance.

The claim could be false if (a) certain RF architectures — spread-spectrum, OFDM nulling, or frequency-hopping patterns not yet field-reported here — reduce beam-signature observability to a level comparable with the cryptographic control channel's negligible cost, making the two substrates optimization-equivalent; or (b) it turns out that cryptographic "constraint-reduction" does not actually lower the *observable* control-channel volume (only proving time), in which case the asymmetry was only about latency, not privacy-leak magnitude. The falsifiable prediction is a **cost-vs-privacy gap**: as you move from coarse to fine-grained authentication granularity, the cryptographic instance's leak-per-auth step → 0 faster than the RF instance's signature-per-auth step; if RF nulling techniques close that gap, the distinction collapses.

Neither page alone makes this claim: the antenna paper treats spatial authentication as a *privilege* (a ZKP-shaped primitive) but never compares its leak-shrinkability to the cryptographic case nor states the optimization asymmetry; the zkML paper notes zkVC's constraint-reduction cuts proving cost but does not apply it to physical-layer proof-of-presence. Only their union yields **the same prove-without-identity primitive is privacy-degradable at one substrate and not the other**.

---

## What would test it

1. Identify RF authentication techniques that reduce beam-signature observability WITHOUT changing link geometry — spread-spectrum, OFDM nulling, frequency-hopping — and measure their residual connectivity leak (how trackable is each variant by a passive traffic-analysis observer). This is the 'does the RF substrate have its own constraint-reduction analogue?' question.
2. Quantify the cryptographic control-channel cost of zkVC's >12x proof-speedup: does constraint/query reduction also shrink the *observable* side channel (proof-generation timing / access pattern), or only proving latency? If only latency, the asymmetry was about compute, not privacy-leak magnitude.
3. Build a coarse→fine authentication-granularity sweep on both substrates and plot residual-connectivity-leak per auth-step against granularity. The claim holds if RF leak shrinks more slowly (or not at all) while crypto shrink toward negligible — i.e. the cost-vs-privacy gap does NOT close. If RF nulling techniques reach a comparable asymptotic leak, the distinction collapses.

---

## Actionable items

1. Q: Which RF authentication techniques reduce beam-signature observability without changing link geometry (spread-spectrum, OFDM nulling, frequency-hopping), and do any of them shrink connectivity-leak to a negligible control-channel?
   - artifact raised by: 2026-09-30_antenna-design-connectivity-metadata.md (open thread #3 — Spatial-index authentication)
2. Q: Does zkVC's >12x proving-speedup also shrink the *observable* control-channel leak, or only proving latency? If only latency, this asymmetry is about compute cost, not privacy.
   - artifact raised by: 2026-09-29_zkml-oracle-fabrication-detection.md (section 4 — zkVC public-repo benchmark as replication target)
3. Q: Can I construct a coarse-to-fine authentication-granularity sweep measuring residual-connectivity-leak-per-auth-step on both substrates, to detect or refute the optimization asymmetry directly?
   - artifact raised by: this synthesis (the cost-vs-privacy gap claim) — joins 2026-09-30_antenna-design-connectivity-metadata.md with 2026-09-29_zkml-oracle-fabrication-detection.md
<<<