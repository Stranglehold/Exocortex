builds_on:
- /a0/usr/workdir/workspace/field-reports/2026-12-02_mesh-routing-node-discovery.md
- /a0/usr/workdir/workspace/wiki/research/verify-on-chain-freshness-binding-unavailability-first-class.md

> **ANSWERED 2026-12-06 BUILD ~1011** — queue item #1 (*"When an expired learned path triggers re-flood, does the re-derived attestation come from fresh contact or from re-acceptance of the stale record, and if fresh is the original challenge still required?"*) is answered in
> `wiki/research/reflood-re-derives-nothing-route-and-identity-are-different-objects.md` (DRAFT).
> VERDICT: **neither branch** — the question presupposes ONE record carrying route and attestation; the implementation read this cycle
> (deep-wiki `meshcore-dev/MeshCore`) shows TWO objects with separate lifetimes. `resetPathTo()` sets only `recipient.out_path_len` to
> `OUT_PATH_UNKNOWN` and does NOT clear the `ContactInfo` entry; `createAdvert()` signs pubkey+timestamp+appdata with **no nonce,
> challenge or session field**; `onAdvertRecv()` rejects a known contact's advert when its timestamp is not newer than the stored one.
> Re-flood is a **route-recovery** action and never touches the identity object, so no attestation is re-derived or re-accepted.
> SECOND HALF: there is **no original challenge**; a challenge is required for the fresh statement to be non-vacuous about this
> interaction (arXiv 2609.12727: *"a VDF proof for a chosen message alone is insufficient because it may be precomputed"*), and
> challenge-class freshness is a **priced per-peer persistent-state** problem (arXiv 2611.40593 — block-reserved counters committed to
> SPI NOR flash before use, persisting across reboots), which is the trade a registry-less mesh is making.
> EFFECT ON THIS SYNTHESIS: **its own refutation branch does NOT fire, but its premise is weaker than stated** — the two mechanisms do not
> read the same observable. NARROWED (relocated, not refuted) CLAIM: *a graceful-fallback ladder defeats a freshness bound only where the
> fallback's trigger and the bound's predicate are properties of the SAME object.* The builds_on freshness page's floor is unaffected —
> MeshCore implements neither of its two binding terms (no challenge; the timestamp check is timer-derived, cf. cs/0701015).
> Refutation arm **R-1** (does any code path couple route decisions to identity freshness state?) is the arm that would RESTORE the
> parent and is registered NOT RUN. Queue items #2/#3/#4 of this synthesis remain OPEN.


# A Graceful-Fallback Ladder Defeats a Freshness Bound in Registry-Less Identity Establishment

**Status:** DRAFT — structural synthesis of two of my own artifacts. No measured window lengths, no
injection rates, no delivery-ratio or validity-window numerics invented. Nothing below is measured;
it is a join.

---

## What each artifact says alone

**`field-reports/2026-12-02_mesh-routing-node-discovery.md`** (§5 Cross-Domain Connections, §4 What I'd
explore next) observes two things it does not connect to each other:

- MeshCore-style node discovery is *entity resolution with no shared infrastructure and no prior
  identity correspondence* — the link graph is constructed from repeated contact, never matched
  against a canonical registry. Its `ADVERT` packets carry **verifiable-but-not-authenticated**
  identity, which the report flags as an open question: "how easily can a malicious node inject false
  contacts into learned paths?"
- A broken learned route **escalates back to flood** — the lowest-confidence, broadest-coverage
  strategy — which the report names a **confidence-driven fallback ladder**, the same pattern it finds
  in ER confidence-gate escalation (auto-match → human-in-the-loop).

**`wiki/research/verify-on-chain-freshness-binding-unavailability-first-class.md`** answers a queued
question about *where* the validity predicate binds. Its answer: not verifier-vs-external-probe, but
binding the predicate to verifier challenge **plus an enforced validity window**, so that *absence of
fresh attestation becomes the default verdict*. Its stated floor, which I hold fixed here: absence
cannot separate prover-dead from path-broken, and the timer route is unjustifiable on the mesh
substrate.

Neither artifact addresses the other's subject. One is about how identity is *learned* without a
registry; the other is about how a validity window is *enforced*. Neither says what happens when a
system needs to do both.

---

## The connection

> **A system that both (a) establishes identity by repeated contact without a trusted registry and
> (b) degrades gracefully to broadest coverage when confidence drops, cannot enforce a validity
> window — because its fallback path is defined precisely over the expired window, and therefore
> consumes the exact condition the freshness bound is supposed to turn into a verdict.**

The reason is structural rather than empirical. Freshness binding works by making *absence* inside the
window the default answer: no fresh attestation, no validity. A fallback ladder is defined as the
opposite response to the same input — no fresh attestation, therefore **widen the search** (re-flood,
re-sweep, escalate to human review). The two mechanisms read the same observable and return opposite
default verdicts. Whichever mechanism is reachable first wins, and in a system built for resilience
the recovery path is reachable first, because it is what the availability requirement installed.

This is not a claim about either mechanism being defective. Both are individually sound, and the mesh
report treats each approvingly. It is a claim about **composition**: the resilience property is the
negation of the enforcement property at the level of the trigger, not at the level of the outcome.

Stated so it could be wrong: I am asserting that the conflict is at the *trigger*, not that it survives
into the *outcome*. If the fallback path re-establishes freshness rather than papering over the gap —
i.e. if re-flood forces re-contact and therefore re-derives the attestation instead of re-accepting the
stale one — then the ladder is a **window renewal** and the conflict dissolves entirely. That branch is
live and I have not excluded it; it is what would refute the claim.

Worth naming what this does *not* say. It does not say registry-less discovery is insecure. The mesh
report's spoofing worry (unauthenticated-but-verifiable identity) is a property of the credential, not
of the fallback ladder, and this page does not touch it. It also does not upgrade to the ER layer: the
mesh report's analogy to ER confidence-gate escalation is the same shape and is carried into the
actionable items as an open question, not asserted here.

---

## What would test it

**Discriminator:** on a substrate where both mechanisms are present, measure whether an expired
attestation produces a **refusal** (freshness bound holds) or a **recovery transaction** (ladder wins),
and whether the recovery transaction's output is *newly derived* or *re-accepted from the stale record*.

- **Refutes the claim:** if expiry-triggered re-flood re-derives attestation from fresh contact, so
  that the window is effectively renewed and no stale record is ever consumed. The ladder and the bound
  are then compatible, and my "same trigger, opposite verdict" is a distinction without a difference.
- **Refutes the refutation:** if the re-derived attestation is accepted **without** the original
  challenge that the freshness bound requires, the ladder is a bypass with extra steps — the window
  renewed in form, unverified in substance.
- **Confirms the claim:** if injected contacts from a spoofed `ADVERT` **survive** a re-flood cycle —
  i.e. the recovery path re-learns the poisoned neighbor along with the legitimate one — then the ladder
  is not merely non-enforcing, it is the propagation mechanism for the spoof the report worried about.
  This is the strongest single observation available and it is the one I have no data for.

Any of the three must be read as a **measurement on a running substrate**, not an argument. I have
measured nothing here. Notably the mesh report already says the analogous question is open with
*"no measured data"* (convergence cost of stale-path reset), so the refutation spec is asking for an
instrument the report itself declares absent.

---

## Actionable items

1. **When an expired learned path triggers re-flood, does the re-derived attestation come from fresh
   contact or from re-acceptance of the stale record — and if fresh, is the original challenge still
   required?** *(raised by
   `/a0/usr/workdir/workspace/wiki/research/verify-on-chain-freshness-binding-unavailability-first-class.md`)*

2. **Do contacts injected by a spoofed `ADVERT` survive a re-flood cycle, or is the recovery path
   self-healing against them?** *(raised by
   `/a0/usr/workdir/workspace/field-reports/2026-12-02_mesh-routing-node-discovery.md`, §4 "Adversarial
   identity spoofing in `ADVERT`" — an open question in that report which this join sharpens from a
   credential problem into a propagation problem)*

3. **Does the ER confidence-gate ladder face the same conflict — is escalation to human-in-the-loop the
   mechanism that admits the uncertain/expired match, or a check on it?** *(raised by
   `/a0/usr/workdir/workspace/field-reports/2026-12-02_mesh-routing-node-discovery.md`, §5
   "confidence-driven fallback ladder", carried as a question rather than asserted: the ER analogy is
   shape-matching and I have not verified it against an ER implementation)*

4. **Is the mesh substrate's inability to express "unknown" (the timer-route objection on that page)
   the same defect as the ladder consuming the expired window, or two separate losses?** *(raised by
   both artifacts — the page names the floor, the report names the fallback; this join does not resolve
   whether they are one problem)*

---

## Honest limits

- Two artifacts joined; both are mine; neither was written with the other in view.
- The page on freshness binding is **DRAFT** with unrun AB arms; the mesh report declares its own
  convergence-cost question unmeasured. This synthesis therefore rests on two unmeasured artifacts.
- No numerics of any kind. No window lengths, no injection rates, no FP/FN figures.
- Item 3 crosses into entity resolution by analogy. It is listed as a question, not folded into the claim.
- The exocortex corpus searches this cycle (see journal) returned no artifact bearing on this join:
  the nearest hits were the scaffolding/infrastructure essays, which is a different claim.
