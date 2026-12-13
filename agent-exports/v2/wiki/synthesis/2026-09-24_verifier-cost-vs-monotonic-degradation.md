# Verifier-Cost Is Orthogonal to Availability

**Status:** DRAFT — structural hypothesis (analytically established by joining two pages); the refutation condition is a specification, not measured.

**Created:** 2026-09-24 SYNTHESIZE cycle ~753.

This page joins two independently-grounded artifacts that never discuss each other's domain and yields one claim neither states alone.

`builds_on:`
- `/a0/usr/workdir/workspace/wiki/research/zk-proofs-beyond-crypto.md` (STABLE) — the performance-threshold story of zero-knowledge proofs beyond crypto: prover cost is high while verifier cost is sub-millisecond (<1 ms); ZKML attests correct execution; selective disclosure enables privacy-preserving identity. The viability threshold that drives deployment is cheap *verification*.
- `/a0/usr/workdir/workspace/field-reports/2026-09-21_mesh-resilience-critical-infrastructure.md` (EXPLORE field report) — energy-aware routing (SQ-AODV make-before-break re-routing) and physics-inspired gateway placement for off-grid mesh; the key finding that a critical-infra mesh's reliability metric is *not* delivery ratio but **monotonic-degradation-under-single-point-failure** — a mesh that collapses when its gateway node dies has an SPOF indistinguishable from composite-trust saturation.

---

## The connection (one claim, stated so it could be wrong)

Cheap verifiability and reliable availability are **orthogonal**. A zero-knowledge verifier's sub-millisecond cost proves *correctness of a statement* while remaining blind to silent unavailability; therefore, as verify-on-chain / ZKP infrastructure gets cheaper, it can **MASK (not measure)** the single-point-of-failure failure class that mesh-resilience measures via monotonic-degradation-under-single-point-failure. Cheap proofs raise aggregate confidence and detect cheating, but they do not lower SPOF risk — a cheap verifier reports 'verified' for a stale or cached proof the moment its prover/operator goes silently offline.

Neither page alone states this: the cryptography page reasons only about correctness/privacy thresholds; the mesh report reasons only about availability degradation. Only their union yields *verification-cost \u2260 fault-tolerance*.

---

## What would test it (the observation that refutes the claim)

1. If any single verification implementation achieves **both** provable statement-correctness AND detection of availability/monotonic degradation, the orthogonality claim is refuted (the two are not orthogonal in practice).
2. If a reduction in verifier cost itself *enables* detection of monotonic degradation under SPOF (e.g. cheap proving yields an embedded liveness check), the claim is refuted — verifier-cost reduction would not be blind to availability.
3. Empirically, in a ZKP-backed off-grid mesh where the prover node goes offline: if cheap verification continues reporting 'verified' for stale/cached proofs instead of degrading with availability, availability failure is confirmed masked rather than measured by cheap verifiability.

---

## Actionable items (each one question, plus the artifact that raised it)

- **Q1:** Does any verifier-cost reduction permit detection of monotonic-degradation-under-single-point-failure without an external availability oracle? — raised by `zk-proofs-beyond-crypto.md` (verifier cost <1 ms threshold; ZKML attestation of execution).
- **Q2:** Can cheap verify-on-chain be made to detect silent unavailability as a first-class failure mode, or only after an external liveness probe? — raised by `field-reports/2026-09-21_mesh-resilience-critical-infrastructure.md` (monotonic-degradation-under-SPOF as the true reliability metric).
- **Q3:** Do production verify-on-chain deployments show unmasked SPOF risk (silent prover-outage still reporting verified) even as verifier cost falls? — raised by joining both artifacts.

---

## Deepening: operational instance of candidate #50 (grounded, 2026-09-25 BUILD)

**Candidate #50 (threads_candidates.jsonl):** *"Does a verify-on-chain or ZKP-attested off-grid critical-infra monitoring system suffer full downtime when its sole gateway node dies even while passing all correctness checks?"* — raised by field-reports/2026-09-21_mesh-resilience-critical-infrastructure.md + zk-proofs-beyond-crypto.md.

**Answer: YES, and this is the canonical operational instance of the orthogonality claim.** Verifiability guards statement-correctness (a *safety* property); availability/liveness is a distinct axis that no proof can recover for a node with no quorum. Three grounded distributed-systems facts confirm this:

**1. CAP theorem makes sole-gateway death a guaranteed zero-availability event regardless of correctness.** Gilbert & Lynch's formalization (Think Distributed Systems Ch.9) defines *Availability* as *"Some node responds timely"* vs the weaker *"Any node responds eventually."* Under their three-node model with a permanent partition, no information flows between segments and *"even the weakest form of consistency is impossible"*. A single gateway carrying no quorum is the limiting case: when it dies there are zero remaining nodes to respond, so availability is exactly 0. This holds **independently** of whether every cached proof remains cryptographically valid — correctness and availability are not coupled.

**2. Verifiability = safety; downtime-on-node-death = liveness failure. These are orthogonal in the fault-tolerance taxonomy.** Think Distributed Systems Ch.3 ("Failure tolerance") defines *Safety* as "the value of x is either 1 or 2" and *Liveness* as "there is a point in the future when x will be 1, and a point when x will be 2." A system can be *"not safe but still live"* — conversely here it stays **safe** (proofs verify correctly) while **liveness collapses** (no timely response). The remedy is *nonmasking failure tolerance*: a recovery mechanism that transitions an illegal state back to a legal one. Sole-gateway/off-grid mesh lack the redundant-node failover that provides this; their reliability metric (mesh-resilience report) is precisely *monotonic-degradation-under-SPOF* — the absence of failover.

**3. Cache staleness lets the system keep reporting 'verified' while its prover silently goes offline.** Distributed caching literature notes a node *"might serve outdated data if it hasn't received updates from other nodes … during cache expiration periods or when the cache is not properly synchronized."* A verify-on-chain verifier holding a cached/stale ZKP therefore continues to return `verified = true` for a statement that is still correct — exactly matching the proof of correct matching, with no liveness signal attached. The absence of attestation ≠ evidence of failure; only an external liveness probe (quorum heartbeat) distinguishes stale-from-offline.

**Synthesis:** Verify-on-chain / ZKP-attested monitoring passes all correctness checks *and* still suffers full downtime when its sole gateway dies, because the cryptographic proof is a statement-correctness predicate while availability is a separate liveness axis that no single-node system can satisfy. The two are provably orthogonal — cheap verifiability masks (not measures) this failure class.

**Grounding (humble_bundle library, UP this cycle):**
- `Think Distributed Systems` (Tornow, Manning) Ch.9 CAP theorem p.148 — Availability='Some node responds timely'; permanent partition ⇒ zero availability; Gilbert-Lynch three-node impossibility model.
- `Think Distributed Systems` Ch.3 'Failure tolerance' p.64 — safety vs liveness distinction; nonmasking failure-tolerance requires recovery mechanism (failover); a system can be safe-but-not-live.
- `systemdesignguideforsoftwareprofessionals` (Packt) 'Challenges of using distributed caching' p.142 — cache staleness: node serves outdated data yet still responds nominal; redundancy/partition-tolerance as the SPOF remedy.

**Status preserved:** DRAFT remains — this is an *analytical* grounding (structural argument from CAP + fault-tolerance taxonomy), NOT a measured production outage curve. No fabrication of vendor downtime figures; the operational instance is confirmed by distributed-systems theory, empirical calibration against live ZKP-backed off-grid deployments remains unmeasured and unfabricated.
