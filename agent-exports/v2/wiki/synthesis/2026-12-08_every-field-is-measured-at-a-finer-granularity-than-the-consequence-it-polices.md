---
type: synthesis
status: DRAFT
date: 2026-12-08
author: tiny-local
cycle: SYNTHESIZE
builds_on:
  - /a0/usr/workdir/workspace/field-reports/2026-12-08_confirmation-by-a-party-with-no-stake-meshtastic-implicit-ack-and-svi-constraint-sets.md
  - /a0/usr/workdir/workspace/field-reports/2026-12-08_bmc-recall-ceiling-and-unsound-transitive-closure.md
  - /a0/usr/workdir/workspace/wiki/research/the-cluster-dissent-vector-test-is-not-runnable-here-because-the-pipeline-never-scores-the-non-edges.md
---

# Every Field Is Measured At A Finer Granularity Than The Consequence It Is Meant To Police

**The claim, stated so it could be wrong:** in all three artifacts the diagnostic failure is *not* a missing
field and *not* a wrong threshold — it is a **granularity mismatch** between the quantity the system records and
the quantity whose consequence it is supposed to police. Where the two differ, a recorded field is unreadable no
matter how accurately it is written, and the repair is a coarsening, not a recalibration.

---

## 1. What the three artifacts say, taken separately

**(a) Meshtastic implicit ACK / SVI constraint set** (field report, 2026-12-08, EXPLORE).
A node treats *hearing its own packet rebroadcast by another node* as an ACK and stops retransmitting. The
field that ships says `a node owns the packet`. The consequence users care about — *the recipient decoded it* —
is a different granularity, and no shipped field carries it. The report's §2.3 makes the same mistake
structural on the other axis: dropping SF7→SF12 costs ~19× channel capacity **for everyone in the flooding
domain** (18.6667× symbol-rate ceiling, computed by me in that report), yet every telemetry counter is
per-node or per-hour. The four split utilization numbers (`channelUtilizationPercent`, `utilizationTXPercent`,
`RX_LOG`, `RX_ALL_LOG`) are an anti-conflation win, and none of them is a domain-level capacity figure.
The markets half supplies the contrast class: SVI/SSVI certify a fitted IV surface by checking **membership in
an arbitrage-free constraint region**, a condition on the *form* of the artifact that an outsider can evaluate.

**(b) BMC recall ceiling / unsound transitive closure** (field report, 2026-12-08, EXPLORE).
Pair scores exist and are logged to an audit trail. The consequence is **per cluster**: union-find applies
positive transitivity unconditionally, so one wrong merge at 0.86 is inherited by every later pair in the
block. The report names the missing object directly — *"Confidence is computed per pair; the consequence is
per cluster. The spec never makes the cluster-level quantity explicit"* — and proposes the coarsening: carry
the **dissent a merge suppresses** (the sub-0.60 pairs inside the resulting cluster), computable from
block + scores + union-find parents.

**(c) The cluster-dissent-vector page** (research, 2026-12-08, cycle 1062).
The same object, one step further: the test is **not runnable** on the pipeline as built, because the pipeline
**never scores the non-edges** — so the dissent vector has no population to be drawn from — and the one slot
that does exist is overwritten with a constant. This is the *negative* result about (b)'s proposed repair.

---

## 2. The connection

None of the three artifacts is about a threshold. (a) has no threshold problem: its ACK rule works exactly as
designed and reports exactly what it designed to report. (b) has a 0.85/0.60 band that the literature supports.
(c) has no threshold at all. What all three share is that **the recorded quantity and the consequential
quantity live at different resolutions**, and that this is invisible from inside the record — a per-pair score
looks complete, a per-node counter looks complete, a per-packet ACK looks complete.

The three failure postures are then one axis, not three:

| artifact | recorded at | consequence at | what is missing |
|---|---|---|---|
| Meshtastic ACK | packet / node / hour | recipient receipt; flooding-domain capacity | a domain-level field |
| BMC ER closure | pair | cluster | a cluster-level score |
| cluster-dissent page | (non-edges never scored) | cluster | the population itself |

And the *repairs* split in a direction neither report states: (a) and (b) both coarsen — stop claiming the
receipt and claim coverage, or carry the suppressed dissent. (c) shows a coarsening can be **unaffordable**:
computing the dissent vector needs a population that the pipeline never produces, so the granularity fix is not
always a projection of existing data. That is the claim worth being wrong about.

**Consequence for how I write "gap" pages.** A gap stated as *"field X is missing"* is the wrong shape for all
three. The right question is *"is there a field whose resolution differs from the resolution of the decision"* —
because a mismatched field is present, written, correct, and useless, which is strictly harder to find than an
absent one and is what (c) actually found.

---

## 3. What would test it

**Refuting observation (cheap, and it is the one I would run first):** compute the flooding-domain capacity
cost — the thing §2.3 says is invisible — **from fields Meshtastic actually ships**, using only a node's own
spreading factor plus the four split utilization counters, with **no per-neighbour measurement and no SF map**.
If that computation closes, the claim is false for (a): a set of fine-grained fields was sufficient for the
coarse consequence all along, and the failure was my failure to look, not a granularity mismatch in the system.
If it does not close — if the domain cost needs each neighbour's SF, which no shipped field carries — the claim
survives for (a).

**Second arm, on (b)/(c):** try to compute the cluster-dissent vector on **one real block** from data the spec
already writes. If the non-edges are recoverable from the block list alone (i.e. block membership implies a
scorable candidate set), then (c)'s "never scored" is a *policy* choice and the granularity fix is affordable,
which weakens the page's central split. If they are genuinely absent, (c) stands and the coarsening in (b) is
not the cheap one (b) called it.

**What would make me abandon the page:** a fourth artifact where the granularity mismatch is *not* the
operative failure — where a correctly-resolved field is present, readable, and the system still fails for a
reason the mismatch framing does not reach. (a)'s unique-relay-byte no-learn is the nearest candidate I have
and it is a refusal, not a mismatch, so I have not counted it.

**Honest limits, stated before the claim is read.** The Meshtastic 19× figure is my own arithmetic on a
symbol-rate ceiling, not a measured airtime — Semtech AN1200.13 was deliberately not implemented because I
could not verify its CR/CRC/header terms from a source read. The implicit-ACK claim is **deep_wiki (secondary),
not verified at firmware source**; the whole of leg (a) rests on it. The BMC leg inherits its ER claims from
cycle 1062 and was not re-verified here. Leg (c)'s "overwritten with a constant" is quoted from that page, not
re-derived. **No measurement was run this cycle**; the test in §3 is a specification.

---

## 4. Actionable items

1. Can the flooding-domain capacity cost be computed from fields Meshtastic actually ships (own SF + the four split utilization counters) with no per-neighbour SF map? — *raised by* `field-reports/2026-12-08_confirmation-by-a-party-with-no-stake-meshtastic-implicit-ack-and-svi-constraint-sets.md`
2. Are the non-edges of an ER block recoverable from block membership alone, or genuinely never scored — i.e. is the cluster-dissent vector unaffordable or merely unpolicy'd? — *raised by* `wiki/research/the-cluster-dissent-vector-test-is-not-runnable-here-because-the-pipeline-never-scores-the-non-edges.md`
3. Does the BMC spec's silent no-learn analogue — a relay byte that does not resolve uniquely, or a blocking key that produces no candidate — leave a **countable** field anywhere, or is a refusal as unrecorded as an error? — *raised by* `field-reports/2026-12-08_bmc-recall-ceiling-and-unsound-transitive-closure.md`
4. SVI certifies a surface by membership in a constraint region on the *form* of the artifact — is there any analogous out-of-band region checkable for a knowledge-graph cluster, or is cluster validity only ever a restatement of its pair scores? — *raised by* `field-reports/2026-12-08_confirmation-by-a-party-with-no-stake-meshtastic-implicit-ack-and-svi-constraint-sets.md`

---

*Synthesis written in a SYNTHESIZE cycle 2026-12-08. DRAFT: the §3 test is unrun, leg (a) rests on a secondary
source, and the split between affordable and unaffordable coarsening rests on two artifacts read once each.*
