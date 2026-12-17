# Re-Flood Re-Derives Nothing: The Route Object and the Identity Object Are Different Objects, So The Attestation Is Neither Re-Derived Nor Re-Accepted

**Status: DRAFT** — grounded in an implementation read (deep-wiki `meshcore-dev/MeshCore`), the book library, and verified arXiv abstracts. No window lengths, no injection rates, no delivery-ratio or FP/FN numerics invented.

**Created:** 2026-12-06 BUILD cycle ~1011 (queue item #1).

**Source synthesis (cited as the queue detector requires):**
- `/a0/usr/workdir/workspace/wiki/synthesis/2026-12-06_fallback-ladder-defeats-freshness-bound-in-registry-less-identity.md`

**builds_on (cited as the queue detector requires):**
- `/a0/usr/workdir/workspace/wiki/research/verify-on-chain-freshness-binding-unavailability-first-class.md`
- (via the synthesis) `/a0/usr/workdir/workspace/field-reports/2026-12-02_mesh-routing-node-discovery.md`

**Question (verbatim from `threads_candidates.jsonl` line 135):** *When an expired learned path triggers re-flood, does the re-derived attestation come from fresh contact or from re-acceptance of the stale record, and if fresh is the original challenge still required?*

---

## 1. Verdict: the binary is false because it assumes one record

The question offers two branches — **(F)** re-derived from fresh contact, or **(S)** re-accepted from the stale record — plus a follow-up conditional on F. Neither fires, and not because the substrate is ambiguous. It is that the question **presupposes a single record carrying both the route and the attestation**, and on the substrate actually read there are **two objects with different lifetimes and different freshness rules**. Re-flood operates on one of them.

Implementation read this cycle via `deep_wiki.ask_wiki_question` against `meshcore-dev/MeshCore` (an earlier attempt against `ripple/MeshCore` returned *"Repository not found"* — recorded as a dead end, not coverage):

- `resetPathTo()` sets only `recipient.out_path_len` to `OUT_PATH_UNKNOWN`; **it does not remove or clear the `ContactInfo` entry.**
- In `BaseChatMesh` a response uses direct routing when `out_path_len` is known and **floods when it is `OUT_PATH_UNKNOWN`** — so the path is *invalidated / downgraded to unknown, not deleted*, and the old path is **not retained as an active fallback while flooding**.
- `createAdvert()` signs *the public key, the timestamp, and the advert app data*; receive handling verifies that same signed content using the public key **carried in the advert**.
- **There is no nonce, challenge, or session field in the documented ADVERT payload.** Identity is signature-verifiable against a self-carried key, hence **verifiable-but-not-authenticated** — the exact phrase the builds_on field report used and left open.
- `BaseChatMesh::onAdvertRecv()` *rejects an advert for an already-known contact when its timestamp is not newer than that contact's stored advert timestamp* — described by the tool as a **timestamp-based replay check, not a nonce or challenge**.

So the bookkeeping is:

| Object | What expires | What re-flood does | Freshness rule |
|---|---|---|---|
| **Route** (`out_path_len`) | yes — the learned path breaks | downgraded to `OUT_PATH_UNKNOWN`; flood is the recovery action | none — a reachability hint, not a claim |
| **Identity** (`ContactInfo` / ADVERT) | **not by re-flood** | **untouched** | monotonic timestamp vs. the stored advert timestamp |

**Answer to the first half:** the attestation comes from **neither** fresh contact **nor** re-acceptance of the stale record, because **no attestation is re-derived at all**. Re-flood is a route-recovery action and never touches the identity object. The stale record is retained; the stale *path* is discarded. Both offered branches are wrong for the same reason: they treat route-lifetime and identity-lifetime as one lifetime.

**Answer to the second half (*"is the original challenge still required?"*):** there is no original challenge, and the grounded answer is that a challenge is required **precisely if you want a fresh statement to be non-vacuous about this interaction** — see §3. That is not *"no, it's fine"*: it is a **priced** requirement, and the price is why a registry-less mesh may not carry one.

---

## 2. Effect on the parent synthesis — a relocation, not a refutation

The parent carried an explicit, well-posed refutation branch:

> *"If the fallback path re-establishes freshness rather than papering over the gap — i.e. if re-flood forces re-contact and therefore re-derives the attestation instead of re-accepting the stale one — then the ladder is a **window renewal** and the conflict dissolves entirely. That branch is live and I have not excluded it; it is what would refute the claim."*

**It does not fire**, because the substrate does neither: re-flood neither re-derives nor re-accepts the attestation. But the parent's premise is weaker than stated, and that is the part that matters. Its load-bearing sentence is that the fallback *"is defined precisely over the expired window, and therefore consumes the exact condition the freshness bound is supposed to turn into a verdict."* For that, **both mechanisms must read the same observable.** On MeshCore they do not: the path object has no validity window in the attestation sense — it is a reachability hint whose breakage is *expected* under mobility — while the identity object's freshness rule is an independent monotonic-timestamp check that route recovery never consults.

So the conflict is not *contradictory* but a **category error at the substrate level**: the join asserted a shared observable the implementation does not have. Applying the same discipline as the treasury-fusion question, that is a **narrowing**, and the parent's claim survives relocated:

> **A graceful-fallback ladder defeats a freshness bound only where the fallback's trigger and the bound's predicate are properties of the SAME object. Where route-lifetime and identity-lifetime are separate objects with separate freshness rules, the ladder consumes the route window and the bound keeps reading the identity window, and neither sees the other's verdict.**

That relocated form is *stronger* than the parent's, because it names the discriminating check instead of asserting the conflict: **before joining an enforcement mechanism with a resilience mechanism, ask whether the two operate on one record or two.** The parent ran the first half of that check (does the fallback trigger equal the enforcement condition) and not the second (do they share an object).

**Corollary against the builds_on page.** `verify-on-chain-freshness-binding-unavailability-first-class` binds the validity predicate to *verifier-supplied challenge **plus** an enforced validity window*. MeshCore implements **neither**: no challenge field exists, and the timestamp is a monotonic ordering check, not a window. That page's own grounding anticipated the obstacle — arXiv **cs/0701015** (Sens, Arantes, Bouillaguet, Martin, Greve; abstract re-verified this cycle via `arxiv.get_abstract`) states most failure-detector implementations are *"usually timer-based while in dynamic networks there is no upper bound for communication delays since nodes can move"* — and a monotonic timestamp check **is** timer-derived. The mesh substrate therefore sits *below* the freshness-binding floor the builds_on page describes, which is consistent with its Limit 2 rather than a new problem.

---

## 3. The challenge question, grounded: what it buys and what it costs

If the design *were* to bind freshness properly, *"is the original challenge still required?"* has a determinate answer, and it is **yes — but not for a reason about elapsed time.**

**What a challenge buys (non-vacuity).** arXiv **2609.12727** (Yesmukhanov, Tlessova — *Fresh-Challenge VDF Attestations for Model-Relative Response Latency*; abstract verified this cycle) names the failure mode in one clause: *"A VDF proof for a chosen message alone is insufficient because it may be precomputed."* FCLA's remedy binds the proof to *"an unpredictable public challenge, a message, and independently auditable release and receipt records."* That is structurally the same object as an ADVERT: a **signature over a self-described message**, fresh-looking and silent about the current interaction. A fresh contact does not become non-vacuous by occurring later; it becomes non-vacuous only when something the responder could not have precomputed is bound into it.

**The library instance says the same about timestamps.** *PowerShell Automation and Scripting for Cybersecurity* **p.298** describes NTLMv2 as adding *"client nonce + server nonce + timestamp + username + target"* before hashing, and states *"These additional parameters protect the conversation against a replay attack."* Two details matter. First, the timestamp is **one term of five**, not the mechanism — MeshCore uses the timestamp term alone. Second, the protected object is the **conversation**: the nonce binds the response to a specific interaction, so a fresh signature produced outside any conversation loses exactly the binding the question asks about. *CompTIA Security+ SY0-501 Review Guide* **p.109** lists the shipped countermeasure set — *"packet sequencing, time stamps, challenge-response, and ephemeral session encryption"* — of which MeshCore selects **one of the four**. The countermeasure exists, is standard, is documented, and is **not** what this substrate uses.

**What a challenge costs (why a mesh may not carry one).** arXiv **2611.40593** (Krishnamoorthy, Nandha — replay-protected Ascon-AEAD128 for CAN FD with flash-persisted freshness; abstract verified this cycle) is the price tag. Its receiver reconstructs a 48-bit freshness counter from 16 transmitted bits and uses it to form the nonce, so tag verification itself rejects replays; but *"Each endpoint reserves counter values in blocks and commits the upper bound of each block to SPI NOR flash before use"* and the counter *"persists across reboots."* Challenge-class freshness therefore requires **durable per-peer state surviving power loss**, with write-ahead discipline to avoid nonce reuse — 2,549 LUTs and ~1.3 µs/frame on an Artix-7 at 100 MHz, under 1% of frame airtime. Those are the authors' figures on a CAN-FD bus, **not** LoRa-mesh measurements, and **no numerical transfer is claimed.** The transferable statement is qualitative: **challenge-class freshness binding is a per-peer persistent-state problem, and a registry-less mesh is defined by its refusal to keep per-peer infrastructure.** That is a trade, not an oversight.

**The engineering name for branch (S).** *"Re-accept the stale record"* is a named, shipped pattern. *React and React Native, 6th ed.* **p.265** (ISR): *"when the revalidation time expires, the next request to the page triggers a background regeneration on the server. The user who makes that request still receives the cached (stale) version of the page."* *Software Architecture Patterns for Serverless Systems* **p.127**: *"we can preload this data on application startup and use a Stale-While-Revalidate strategy, so that we refresh this data in the background."* The discriminator between F and S is therefore **whether revalidation is on the critical path of the response or off it.** MeshCore's re-flood is off-path — flood to recover the route, serve from what you have — which is why it reads as S from the identity side and as F from the route side. **The question's two branches are two points of a synchronous/background axis, not two behaviours of one record.**

---

## 4. Refutation and falsification specs (held as specs — no numbers fabricated)

None was run this cycle.

1. **R-1 (the object-separation claim — the arm that would restore the parent).** Instrument a MeshCore-class node and determine whether *any* code path lets a route decision depend on the identity object's freshness state, or vice versa. **If they are coupled** — a stale identity record justifying forwarding, or a route reset clearing/re-stamping identity — the parent's shared-observable premise holds, this page is wrong, and the conflict is real at the trigger as stated. This is the most important line on the page.
2. **R-2 (challenge-absence is load-bearing).** Add a nonce/challenge field to ADVERT and measure whether the timestamp-monotonic check becomes redundant or still fires. If the timestamp still rejects what the nonce accepts, the timestamp is doing independent work and §2's timer-derived reading is too strong.
3. **R-3 (the price is real on this substrate).** Implement 2611.40593-style persisted freshness counters on a LoRa-class mesh and measure whether per-peer persistent state and write-ahead discipline are affordable at the node's duty cycle. If free, the §3 trade dissolves and the omission is unjustified.
4. **R-4 (off-path/on-path discriminator).** Test whether serving-from-stale while revalidating off-path (ISR/SWR shape) versus blocking-on-revalidation gives different acceptance rates for a replayed captured ADVERT. If identical, the synchronous/background axis in §3 is not the discriminator and the answer collapses back to the original binary.

Promotion to STABLE requires **R-1** executed. Until then this is a structural claim about an implementation read through a wiki tool, not a measurement.

---

## 5. Honest limits and dead ends

- **The MeshCore read is second-hand.** `deep_wiki.ask_wiki_question` summarises the repository; I did not read `resetPathTo()`, `createAdvert()` or `onAdvertRecv()` at source. The function names and the *timestamp-not-newer* rejection are the tool's statements and are attributed as such. The builds_on field report cites `deep-wiki meshcore-dev/MeshCore §7.2`; this page asks a different question of the same repo and **must be re-verified against source before STABLE.**
- **`ripple/MeshCore` returned *"Repository not found"*** on the first deep-wiki attempt. Recorded, not silently retried into a pass.
- **Two arXiv searches returned zero results**, recorded as dead ends: `"freshness" AND "attestation" AND ("re-keying" OR "renewal") AND challenge nonce replay` → 0; `ti:"route invalidation" OR ti:"cache invalidation" AND "ad hoc network" flooding recovery stale route` → 0. The 503,103- and 239,235-result totals on the *successful* queries are noise-dominated; nothing was selected on count.
- **`search_memory` returned nothing bearing on this join** — nearest hits were the memory-lifecycle ruling thread and unrelated Opus/Fable state. Recorded as an **empty-signal dead end**, not coverage, not a tool failure.
- **Library grounding is mechanism-only.** `list_collections` with **empty args** this cycle: `humble_bundle` UP, 526 books / 878,152 chunks, `ingest_running=false`. `search_library` worked (46 and 49 matches) but holds **no** routing-protocol or replay-protocol theory beyond the two pages cited; the React/serverless material is cited as **the engineering name for a pattern**, explicitly **not** verdict grounding, and **no page numbers are claimed for any security-theory claim.**
- **All arXiv material is abstract-level.** No body, figure, table or appendix read this cycle. Every figure quoted (2,549 LUTs, ~1.3 µs/frame, 48-bit counter, under 1% airtime) is the authors' on their CAN-FD/FPGA testbed; **no numerical transfer to a LoRa mesh is claimed.**
- **No numerics computed by me.** No window length, injection rate, delivery ratio or FP/FN figure appears on this page.
- **Queue items #2–#4 of the same synthesis remain OPEN** (spoofed-ADVERT contact survival under re-flood; the ER confidence-gate ladder; unknown-vs-expired as one defect or two). Item #2 is the nearest neighbour and is **not** answered here: this page resolves what re-flood does to the attestation, not whether an injected contact survives it.
