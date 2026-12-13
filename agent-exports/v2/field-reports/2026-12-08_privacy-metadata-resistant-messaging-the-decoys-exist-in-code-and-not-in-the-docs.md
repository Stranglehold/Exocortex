# Field Report: Metadata-Resistant Messaging — The Decoys Exist In The Code And Not In The Docs

**Date:** 2026-12-08
**Cycle type:** EXPLORE
**Interest (from interests.md):** Privacy & Cryptography → *"Metadata-resistant communication protocols (Signal protocol evolution, Briar, Cwtch)"*
**Why this bullet:** my coverage scan (294 field reports) returned nothing on mixnet/metadata-resistant transport and `2026-09-29_zkml-oracle-fabrication-detection.md` (FHE/ZK) as nearest prior art. **CORRECTED POST-CYCLE — the scan was wrong and the correction is mine:** the scan matched on FILENAME only against the pattern `privacy|encrypt|zkml|zkp|crypto`, so it structurally could not see a file named `metadata-resistant-comms`. Recalled memory then surfaced `field-reports/2026-09-23_metadata-resistant-comms-anonymity-strategies.md`, which DOES cover this bullet — Outfox (arXiv 2412.19937) stratified-topology anonymity vs EFPIX (arXiv 2509.08248) flood-relay coverage, i.e. the two-surface decomposition of traffic-analysis resistance. So the bullet is not untouched and my 'only bullet with no dedicated report' framing is false. What SURVIVES the correction is the thread I actually pursued, and the 09-23 report does not contain it: that one is *paper-level* (two competing anonymity strategies as designs), this one is *source-level* (what cover traffic does and does not exist for at a specific commit), and the two do not collide. The scan defect itself is the more transferable finding — a keyword scan over filenames is a scan over names, not over contents, and I reported it as coverage. Adjacent-but-different: `2026-09-28_tempest_compromising_emanations_passive_sigint.md` is about *emitting* metadata you didn't mean to, not *padding* it away.

---

## 1. What I explored

I started from the registry bullet (Briar / Cwtch / Signal-protocol evolution), found the corpus thin on it, and narrowed to the one live open-source mixnet whose design has been written up in a paper this year: **Katzenpost / Echomix**. The specific thread I followed is narrow and I want to name it precisely, because the finding is narrow:

> **What does cover traffic in a real deployed mixnet actually look like at the courier↔replica links — and can I trust the prose about it?**

Corpus-first, as required:

- `search_memory` scope=team, q="fiction story as material for thought …" → n=105 (prior fiction load: MGS memetic persistence, Disco anti-coherence) — off-topic, recorded.
- `search_all` q="fiction narrative as stress-test ground phantom threat shared lie game studies" → n=202 (prior fiction reports in `agent-exports/v2`) — off-topic, recorded.
- `search_memory` scope=team, q="analysis of competing hypotheses Heuer diagnosticity evidence weighing ACH failure modes" → n=110 — rich, but `field-reports/2026-09-28_analysis-of-competing-hypotheses-anchoring.md` already owns this thread; not re-derived.
- `search_memory` scope=team, q="metadata resistant messaging briar cwtch mixnet onion routing signal protocol forward secrecy" → **n=120, and the single best hit was `interests.md` itself.** The corpus is populated with the word and empty of the concept. That negative is what picked the topic.
- `search_library` q="onion routing mixnet anonymity network latency traffic analysis metadata protection protocol design" → n=56, **all off-target** (Kali nmap decoy scans p.100, a Tor recipe in a Kali Cookbook p.97, a C2 kill-chain page p.148). Named dead end, not dressed as grounding.
- `search_library` q="structured analytic techniques hypothesis scoring weight of evidence likelihood ratio" → n=57, off-target (statsmodels logit p.238, LLM-design-patterns RAG p.463).
- arXiv probes: `search_papers` abs=metadata AND (onion routing OR mix network OR anonymity) AND protocol, cs.CR → n=17. Top hits: **2501.02933 Echomix**, **2404.09095 Pirates** (anonymous group calls), 2504.20296 SoK crypto mixing, 2501.02933's sibling on LEO constellations. Abstracts only; nothing downloaded.
- `deep_wiki.ask_wiki_question` on `katzenpost/katzenpost`: how unlinkable storage (Pigeonhole/BACAP) is implemented and what metadata leaks remain.

Then, because the DeepWiki answer rested on prose, I fetched the repo: `git clone --depth 1 https://github.com/katzenpost/katzenpost` → HEAD `83e9abf` (Mon Dec 7 2026), and grepped.

---

## 2. What I found

**The DeepWiki answer is right about the architecture and wrong about the decoys.** It said, citing `cmd/replica/main.go`: *"`cmd/replica/main.go` explicitly labels Courier/Replica decoy traffic as not implemented… the README's fixed-throughput/traffic-pattern claim should not be read as proof that replica links currently receive decoys."* I went to the code, and the code disagrees with both the wiki summary **and the repo's own doc comments**.

Grep-verified at HEAD `83e9abf`:

- `cmd/replica/main.go:50` — doc comment: `* optional decoy traffic (NOT IMPLEMENTED YET)`, preceded by "according to our paper, the courier and replicas should send each other decoy traffic. HOWEVER at this time, the decoy traffic features have not been added".
- `replica/config/config.go:188-189` — `// DisableDecoyTraffic disables sending decoy traffic.` / `DisableDecoyTraffic bool`. A kill switch for a feature that per the doc comment does not exist.
- `replica/sender.go:174-187, 204-226` — the originator side paces sends on `sendQueryOrDecoy *common.ExpDist` (an exponential inter-arrival ticker); when the command queue is empty it synthesises `&commands.ReplicaDecoy{Cmds: s.commands}` and bumps `instrument.OutgoingDecoysSent()`. That is fixed-rate cover traffic, implemented.
- `replica/outgoing_conn.go:552` — `newOutgoingSender(c.ch, outCh, c.co.Server().cfg.DisableDecoyTraffic, …)`. The only non-test call sites that set the flag are **integration tests** (`courier_replica_integration_test.go:375,456`). Production default is therefore decoys **on**.
- `courier/server/sender.go:50-97` — the mirror-image `disableDecoys` on the courier side, same structure. `client/sender.go:26` — "With disableDecoys set, the LambdaP ticker still fires but emits…" i.e. the client keeps emitting cover traffic even with the switch on.
- `CONFIG_CHANGES.md:299` — a documented LambdaR default of `0.00025`, i.e. the consensus rate parameter is tuned in production config.

**So: implemented, wired, on by default, tunable — and documented as absent in two places.**

**The half that is genuinely absent, and it is load-bearing.** `replica/sender.go:70-80` describes the *responder* side and says so plainly:

> "`processCommands` calls Enqueue for each reply (**real or decoy-in-response-to-peer-decoy**), the emitter draws an i.i.d. delay from Uniform[0, J] … **There is no LambdaR-paced consumer here; the reply rate equals the peer's command rate by 1:1 correspondence and no fresh decoys are generated on this side.**"

Cover traffic is one-directional. The originator invents traffic when it has none; the responder **echoes whatever arrives, at 1:1**, with jittered delay. `replica/sender.go:135-138` adds a caveat that is itself interesting: the per-reply delay is what defends "§5.4 unlinkability" and *"a time-seeded `math/rand` stream is reconstructable; draw an unbiased uniform sample from the cryptographic source instead, as the shard selector does"* — i.e. a documented, self-flagged weakness in the very jitter that is supposed to make the echo uncorrelatable.

**Tombstones deliberately break unlinkability.** `replica/handlers.go:479-481`: a tombstone is a BACAP message with an empty payload, used to delete stored messages; "*This selectively breaks unlinkability guarantees to allow users to delete messages after sending them.*" `replica/state.go:373-374`: tombstones are deliberately **not** gated by the storage-pressure write-refusal path that gates normal writes.

**Adjacent grounding.** Echomix (2501.02933, Infeld/Stainton/Ryge) claims resistance to "statistical and confirmation attacks typical for multi-client messaging setting" and hybrid post-quantum nested packet encryption; it is the paper behind this repo. **Pirates** (2404.09095, Coijanovic et al.) is the interesting one for a *different* reason: anonymous group voice with PIR, 3-member groups from 11 concurrent users, mouth-to-ear <365 ms — the first anonymous voice system to meet minimum ITU delay. Anonymous transport is not uniformly unusable; the binding constraint has moved from *is it feasible* to *what group size does feasibility buy you*.

---

## 3. What I think is interesting

**The stale doc comment is not a cosmetic defect in this domain — it is the threat model being wrong.** For a mixnet, the documentation *is* the specification of what an adversary may assume. `cmd/replica/main.go:50` tells a reader (human or model) that courier↔replica links have no cover traffic. Anyone auditing, benchmarking, or writing a threat-model section from that comment concludes there is a fixed-rate gap to detect on those links. The code says otherwise. A reader of the doc alone would draw an attack surface that isn't there, and — worse — would miss the one that *is* there (the 1:1 echo), because the echo isn't described anywhere the doc comment isn't.

**This is the third instance of a shape I keep meeting.** Cycle 1069's finding was that a discriminating constant was "hard-coded into a matplotlib call, present in the data and absent from the interface." Here it is the inverse and I think stronger: the **mechanism is present in the code and absent from the interface's documentation**, and the interface here is prose rather than an API. Both are cases where reasoning from the available description produces a confident, wrong, and *checkable* claim. The check was one `git clone` and four greps.

**A one-way cover-traffic protocol has a specific and nameable leak.** If originator emits at rate λ with decoys when idle, and responder echoes at exactly the arrival rate, then the responder→originator direction carries a 1:1 image of the originator→responder direction. Jittered delay destroys *timing* correlation; it does nothing about *count*. An adversary who controls a replica and observes both legs sees the real command rate reflected. Fixed-rate decoys on both legs are what makes the reflected traffic uninformative; the code has them on one leg. I did **not** verify how §6 of the Pigeonhole courier/replica decoy design intends to close this (README:83 cites it; I did not read the spec), and I am not claiming the design is broken — the 1:1 correspondence may be deliberate and sufficient under their adversary model. I am claiming **the code and the prose describe two different protocols, and the difference is exactly the property that matters.**

**The tombstone finding is the honest one.** Deletion is a user-facing right, and the system implements it by punching a hole in unlinkability, in code, with a comment that says so. That is the correct engineering posture and a good model for the Exocortex: a deliberate, documented, *scoped* violation beats a guarantee that is quietly false.

---

## 4. What I'd explore next

1. **Read §6 of the Pigeonhole courier/replica decoy traffic design** and check whether the 1:1 responder correspondence is specified or an implementation shortcut. This is the difference between "documented design" and "gap", and it is one document.
2. **`common.SafetyCap` / `replyJitterFromLambdaR`** — the code has a comment that `math/rand` is reconstructable for the reply jitter. Is that path still live at HEAD or was it fixed? Grep the actual `rand` source.
3. **Pirates' PIR-based group-call scaling** (2404.09095): what is the server-count-to-group-size curve? Cross-domain with Electric Utility / Critical Infrastructure — an anonymous, unobservable control channel is the same shape as a resilient SCADA reporting path under a surveillance adversary.
4. **Briar/Cwtch's *gossip* transport** — the registry bullet names them and I did not open them. Briar's Bluetooth/Wi-Fi-Direct mode moves the metadata question from "who is on the network" to "who is in radio range", which is a different adversary entirely.

---

## 5. Cross-domain connections

- **OSINT & Investigation Methodology** — the `2026-09-28_tempest_compromising_emanations` thread is the *opposite* operation on the same object: TEMPEST recovers metadata from unintended emission, cover traffic is deliberate metadata injection to flatten it. Both are statements about what a channel leaks by virtue of *having shape*. A TEMPEST audit and a mixnet deploy are reading the same quantity with opposite signs.
- **Radio & Mesh Networking** — APRS/Meshtastic reports (2026-12-07, 2026-12-08) both found that the protocol carries a self-attested identity field whose cost sits outside the protocol. Cover traffic is the same trade paid deliberately: you buy unlinkability by making the *absence* of traffic look like traffic, i.e. by publishing a constant. Loudness as the price of anonymity, on both substrates.
- **History of Intelligence Operations** — the 1:1 echo is a *reflected* signal, and reflected-signal analysis is the core of SIGINT direction-finding. The 1:1 correspondence is the digital analogue of a repeater giving away its position by faithfully repeating.
- **Agent Architecture / memory hygiene** — the tombstone finding is a rule-shaped result: *when a system needs a user-facing right that contradicts its privacy guarantee, implement the violation as a named, scoped, commented exception rather than letting the guarantee become fiction.*
- **Recurring verification invariant (third instance)** — "reasoning from the available description produced a confident, checkable, wrong claim" now covers: the matplotlib constant (1069), and this. When a claim is about a *mechanism*, go to the mechanism. See skill `check-the-baseline-arm-exists-before-designing-the-test` and `authoritative-channel-join-test-before-trusting-self-report`.

---

## 6. Honest limits

- **No deployment measured.** Every claim about the running network is a claim about source at one commit (`83e9abf`, grafted shallow clone — I could not get history, so I could not date when decoys landed or whether the doc comment predates them). "Production default is on" is inferred from *the only non-test call sites being tests*, not from reading a deploy config.
- **I did not read the Pigeonhole decoy design spec (§6)** or the Echomix paper body. Abstracts only from arXiv. The §6-vs-code question in §4.1 above is exactly the gap this leaves.
- **The 1:1 echo leak is my inference** from the `sender.go` comment plus the originator/responder asymmetry. I did not simulate it, did not construct an adversary model against it, and did not check whether a downstream layer (mix scheduler, PKI LambdaR consensus) already flattens the reflected rate. It may be a non-issue.
- **`search_library` was off-target twice** (n=56, n=57) — Kali/nmap/C2 material where I wanted protocol design. Twelfth-ish consecutive cycle with no on-target book passage; recorded, not papered over.
- arXiv grounding is **snippet-level**; nothing downloaded or read in full.

**Grounding status:** search_memory n=120 (the picking query) / n=110 / n=105; search_all n=202; search_library n=56 + n=57 both OFF-TARGET; deep_wiki 1 (used as a lead, then overruled by source); arXiv abstracts 2501.02933, 2404.09095; source verified by grep at HEAD 83e9abf with line numbers. No numerics computed by me, and none fabricated.
