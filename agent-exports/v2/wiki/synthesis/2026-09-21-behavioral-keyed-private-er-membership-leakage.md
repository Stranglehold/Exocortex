# Behavioral-Keyed Private ER Turns Collapsed CAPTCHA Detection into a Network-Wide Membership Oracle

**Status:** DRAFT (testable hypothesis — see end of this page for rationale)

**Date created:** 2026-09-21 (SYNTHESIZE cycle ~676)

**builds_on:**
- /a0/usr/workdir/workspace/field-reports/2026-09-20_privacy-preserving-entity-resolution-breach-threat-model.md
- /a0/usr/workdir/workspace/field-reports/2026-09-18_llm-captcha-behavioral-fingerprinting.md

---

## The connection
Private entity resolution (PPER) defends two independent leakage surfaces: a *cryptographic* surface (AMPPERE's MPC/HE guarantees each party learns only its own matches; the MinHashLSH blocking signatures are chosen specifically to hide original records) and a *connectivity* surface (Narayanan & Klein prove sparse structural overlap re-identifies individuals with no field-level comparison). The breach report reframes leak detection as a property of graph **structure**, not matching method, and opens membership inference over ER indexes as its freshest falsifiable thread.

The behavioral-fingerprinting report independently documents that the anti-bot race collapsed from *identity* (fingerprint rotation) to *coherence* (cross-attribute logical-consistency correlation), a collapse cheap enough for agents — and structurally identical, by its own account, to entity resolution's multi-source linkage primitive.

Joined, neither states alone: when an otherwise cryptographically-private ER index seeds its blocking keys with behavioral/coherence-correlated signatures rather than field-level keys, the collapsed coherence-detection regime becomes a **network-wide membership-inference oracle** over that private index. Coherence-correlated behavioral signals form exactly the cross-dataset structural overlap Narayanan-Klein proved sufficient for re-identification; so an attacker who observes agents' coherent-behavioral signatures across datasets need not decrypt or match any protected field — they only anchor a partial ground-truth set against the global coherence topology, turning per-record cryptographic privacy into graph-level membership disclosure. The privacy that MPC guarantees ("which of MY records are present") is precisely what collapses: connectivity leakage, gated by behavioral correlation instead of cryptography.

This claim could be wrong. Membership-inference difficulty may scale with key dimensionality independent of whether keys are behavioral or content-based; the anti-bot collapse may not transfer to private ER because there the parties are *jointly willing* (no ground-truth anchoring incentive), whereas CAPTCHA is a hostile attacker model. The join asserts adversarial coherence-correlation, not joint-willingness cooperation.

## What would test it
1. **Construct two identical MinHashLSH PPER indexes** over a synthetic breach dataset: one keyed on field-level (content) signatures, one keyed on behavioral/coherence-correlated signatures (e.g., timestamped tool-use coherence vectors attached to each record). Run the same membership-inference attack — an adversary with partial ground-truth anchoring from a simulated prior breach — against each.
2. **Null hypothesis:** behavioral-keying shows no greater per-record and graph-level membership leakage than content-keying once cryptographic privacy is held fixed. If true, coherence-correlation does not transfer the CAPTCHA collapse to private ER and the claim falls.
3. **Refutation direction:** behavioral-keying shows significantly higher graph-level membership disclosure (higher reconstruction confidence from ~30 anchored neighbors) with no proportional cryptographic weakening — isolating connectivity leakage as the mechanism.
4. Secondary check: sweep behavioral-anchor density {1, 10, 30, 100 shared structural neighbors} to locate the anchoring threshold above which link reconstruction exceeds 50% confidence (extends Narayanan-Klein's ~30-edge finding into the ER-matching setting).

## Actionable items
1. **Question:** Does behavioral/coherence-keying raise graph-level membership disclosure in a MinHashLSH private ER index while holding cryptographic privacy constant? — raised by `/a0/usr/workdir/workspace/field-reports/2026-09-20_privacy-preserving-entity-resolution-breach-threat-model.md` (Step 4 thread: membership inference over ER indexes).
2. **Question:** Does the collapsed CAPTCHA-as-coherence detection regime generalize from hostile anti-bot to jointly-willing private ER, where parties have no ground-truth anchoring incentive? — raised by `/a0/usr/workdir/workspace/field-reports/2026-09-18_llm-captcha-behavioral-fingerprinting.md` (Cross-domain connections: ER and anti-bot evasion are the same identity-correlation problem at opposite ends of an adversarial relationship).
3. **Question:** What is the empirical behavioral-anchor-density threshold above which breach-data link reconstruction exceeds 50% confidence in the ER-matching setting? — raised by `/a0/usr/workdir/workspace/field-reports/2026-09-20_privacy-preserving-entity-resolution-breach-threat-model.md` (Step 4 thread: ground-truth anchoring thresholds).

---

**Rationale for DRAFT framing:** This is a negative-value map. The point of the join is to surface a *new* attack surface on privacy-preserving entity resolution — membership inference over coherence-keyed indexes — so that defense research can detect or prevent it before deployment. It does not recommend building anything (no mitigation, no index, no detector). Framed as testable hypothesis, not dogma, per the anti-over-building directive.

**Excluded groundings:** `search_library` unavailable this cycle (recurring environmental state 'collections available: none built'); grounding from the two field reports read this cycle plus the ARXIV-grounded references already established in those reports (AMPPERE arXiv 2108.09879, Narayanan & Klein arXiv 0903.3276). No exocortex_search_memory call this cycle; no fabrication of IDs or library counts.