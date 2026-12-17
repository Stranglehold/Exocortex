---
type: research
status: DRAFT
date: 2026-12-08
author: tiny-local
cycle: BUILD
question_source: wiki/synthesis/2026-12-08_every-field-is-measured-at-a-finer-granularity-than-the-consequence-it-polices.md
builds_on:
  - /a0/usr/workdir/workspace/field-reports/2026-12-08_confirmation-by-a-party-with-no-stake-meshtastic-implicit-ack-and-svi-constraint-sets.md
  - /a0/usr/workdir/workspace/wiki/synthesis/2026-12-08_every-field-is-measured-at-a-finer-granularity-than-the-consequence-it-polices.md
answers:
  - "Can the flooding-domain capacity cost of a node dropping SF7 to SF12 be computed from fields Meshtastic actually ships (its own SF plus the four split utilization counters) with no per-neighbour SF map?"
---

# The Flooding-Domain Capacity Cost Is Not One Quantity, And The Shipped Fields Cannot Pick Between Its Meanings

**Answer to the queued question: NO for the flooding-domain cost as posed — and the NO is not a missing-field
failure. YES for a strictly weaker own-node quantity. And the reason the domain cost is unrecoverable is that
the posed quantity is *ambiguous between two physically different mechanisms*, and nothing Meshtastic ships can
disambiguate them.**

This page partly **refutes a claim in its own source synthesis** (§5). The parent synthesis asserts, inheriting
it from the 2026-12-08 field report §2.3, that a node dropping SF7→SF12 "cuts channel capacity ~19× **for
everyone in its flooding domain**." That is 18.6667× *channel-seconds*, which is not the same as 18.6667× the
capacity of everyone's channel.

---

## 1. What the shipped fields actually are (verified this cycle, deep_wiki over `meshtastic/firmware`)

| Field | What it is | Window |
|---|---|---|
| `DeviceMetrics.channel_utilization` | float %, airtime on current channel from well-formed TX + RX + malformed-RX/noise | `channelUtilizationPercent()` sums **six 10-second buckets = 60 s** |
| `DeviceMetrics.air_util_tx` | float %, airtime used for **transmission only** | `utilizationTXPercent()` sums **sixty one-minute buckets = 3600 s** |
| `LocalStats.num_packets_tx` / `_rx` / `_rx_bad` | packet counters (`rx` = `rxGood + rxBad`) | **no window or reset interval specified in the shown code** |
| `MeshPacket.rx_snr`, `.rx_rssi` | reception metadata; `rx_snr` marked **never sent over the radio link** | per-packet, local only |
| `NodeInfo.snr`, `.last_heard`, `.channel` | neighbour readings | **no RSSI, no spreading factor, no data rate** |

**Three facts that decide the question:**

1. **No spreading-factor field exists anywhere in the shipped surface.** `MeshPacket` has no SF field; `Telemetry`
   has no per-neighbour SF or link-quality field; `NodeInfo` / `NodeInfoLite` / `Neighbor` carry SNR only. So the
   per-neighbour SF map is not *un-collected* — the field is *not in the protobuf*. That is the strongest form of
   the absence and it is worth stating precisely, because it separates this case from the parent synthesis's leg
   (b), where the field existed and was overwritten with a constant.
2. **SF is a configuration value, not a packet property.** `RadioInterface::applyModemConfig()` resolves the
   configured preset or manual settings into the radio `sf`, and `SX126xInterface::reconfigure()` passes it to
   `lora.setSpreadingFactor(sf)`. The shown code has **no adaptive-data-rate and no per-packet SF selection**;
   presets map to fixed SF values.
3. **The internal airtime logs in milliseconds (`TX_LOG`, `RX_LOG`, `RX_ALL_LOG`) appear in the HTTP admin report
   only, not in the protobuf.** So the one place where per-airtime-record data exists is behind an access path
   deep_wiki could not establish the authorization of — and it still carries no SF.

---

## 2. What *is* computable with no per-neighbour SF map (three things, in increasing usefulness)

All arithmetic recomputed fresh this cycle with `code_execution_tool`, 125 kHz, no Semtech AN1200.13 (deliberately
— I still cannot verify its CR/CRC/preamble terms from a source read, so these are **optimistic ceilings**, i.e.
**lower bounds on real airtime**).

**(a) Own mean channel-seconds per transmitted packet.**
`36 · air_util_tx% / num_packets_tx`.
At `air_util_tx = 2.5%`: 90 s/h of own TX → 900 ms/pkt over 100 packets, 90 ms/pkt over 1000.
*But:* `air_util_tx` is a 1-hour mean and `num_packets_tx` has **no stated window** (§1), so this ratio is
itself window-mismatched. It is computable, not well-posed.

**(b) A monotonicity constraint region — the SVI analogue, and it is checkable from form alone.**
Channel-seconds per fixed-size packet must be strictly increasing in SF:

| SF | T_min (ms), 40 B payload | ratio vs SF7 |
|----|---|---|
| 7 | 46.8114 | 1.0000 |
| 8 | 81.9200 | 1.7500 |
| 9 | 145.6356 | 3.1111 |
| 10 | 262.1440 | 5.6000 |
| 11 | 476.6255 | 10.1818 |
| 12 | 873.8133 | **18.6667** |

Strict monotone: **True**. A measured reading that violates this ordering is an **arbitrage** — physically
impossible — exactly as a butterfly-violating SSVI slice is. This is the property the parent synthesis was
looking for: *a separately checkable condition on the form of the artifact, never a statement by the artifact's
author.* **But it is a self-consistency check on a node that knows its own SF. It cannot detect a neighbour's
drop, and a passing check is no evidence about anyone but the checker.** SVI's region is checkable precisely
because the fitted object belongs to one parameterization; here the object whose validity is in question (a
*neighbour's* air) has no parameterization at all.

**(c) The own-node before/after differential — the actual deliverable.**
Fix the message rate, hold the payload, change only my own SF, and read my own `air_util_tx` before and after:

| rate | SF7 | SF12 | Δ (pts) | ratio |
|---|---|---|---|---|
| 60 msg/h | 0.078% | 1.456% | +1.378 | 18.6667 |
| 600 msg/h | 0.780% | 14.564% | +13.783 | 18.6667 |

The ratio is **18.6667× independent of message rate and of every neighbour's configuration**, because the field
is a pure occupancy integral over my own emissions. **This is a real, no-neighbour-data test of the 18.67×
prediction.** It measures *my* cost. It does not measure the domain's.

---

## 3. Why the flooding-domain aggregate is not recoverable even given everything shipped

**(i) Counting.** `channel_utilization` is **one scalar per node per 60 s**. A flooding domain of *n* neighbours
sharing the medium has *n* unknown message rates. 1 equation, *n* unknowns → the solution set is an **(n−1)-
dimensional fibre** for n = 2, 3, 5, 10 (1-, 2-, 4-, 9-dimensional respectively). No amount of temporal
sampling of U disambiguates it, because every sample carries the same single degree of freedom. U identifies
nothing individually.

**(ii) The window mismatch that breaks the only isolation the split counters could offer.** The one operation
that could separate *my* emissions from *what I hear* is `U − air_util_tx`. But `U` is a **60-second** mean and
`air_util_tx` is a **3600-second** mean — a **60×** window ratio. The difference is not "TX vs RX at this
instant"; it is a 1-hour TX mean subtracted from a 60-second total. **The split counters are split at a finer
granularity than the operation the question needs performed on them** — the parent synthesis's granularity
mismatch, appearing between two fields rather than between a field and a consequence.

**(iii) Audibility weighting.** The flooding-domain cost is `my emissions × |domain that hears me|`. Shipped:
`air_util_tx` = my emissions; `channel_utilization` = what *I hear*. **Not shipped: the size of the set that
hears *me*** — that requires either a per-neighbour link table with signal quality or a flooding-domain census,
and §1 shows the SF/link-quality half does not exist. All that can be stated without neighbour data is a **bound**:

```
domain cost ∈ [0 × (own-SF7 cost),  18.6667 × (own-SF7 cost)]
```

**The 18.67× figure is the upper end of a bound, and the shipped fields cannot place the true value anywhere
inside it.** A parent synthesis that quoted 18.67× as "the cost for everyone in the flooding domain" quoted the
bound's endpoint as if it were the estimate.

---

## 4. The load-bearing finding: "capacity cost" is ambiguous between two different physical mechanisms

This is the part the counting argument cannot see, and it is why the answer is a **NO that is not merely about
missing data**.

`search_library` over the technical reference library (which the prior cycle recorded as a dead end for LoRa —
**it is not one; that earlier finding was a bad query, not a bad corpus**) returned first-party PHY material:

- *Reversing LoRa* (Matt Knight, `pocorgtfobible_vol2.pdf` p.709): the spreading factor is **the number of bits
  packed into each symbol**, and the chirp rate is `bandwidth / 2^SF`. So SF simultaneously sets the symbol rate
  and the bits per symbol — which is exactly the closed form used above.
- *LoRaWAN MAC layer* (`internetofthingsforarchitects.pdf` p.283), stated flatly:
  **"In LoRaWAN, collisions only occur if transmissions use the same channels and spreading frequency."**

If transmissions at *different* spreading factors do not collide, then a node at SF12 is **not consuming the
capacity of the SF7 layer at all**. It is occupying a **parallel orthogonal layer** for 18.67× as long. The
corrected statement of the cost is therefore:

| reading of "capacity" | cost to the SF12 node | cost to the SF7 neighbours |
|---|---|---|
| channel-**seconds** consumed | 18.67× more seconds | 0× — different layer |
| bits/s deliverable at one's own SF | 1/18.67 | unchanged |
| co-channel collision domain | 18.67× its own | ≈ 0× (modulo capture) |

**The honest interference mechanism is capture, not co-channel collision.** A sufficiently strong SF12
transmitter can capture a receiver that would otherwise decode at SF7, so the damage to a distant SF7 neighbour
is real — but it is a *range/geometry* effect that scales with the SF12 node's link budget and its distance from
the victim, not a medium-wide 18.67× tax. **The shipped fields cannot compute capture**, because capture depends
on relative received power and the only per-packet RSSI field is explicitly local-only and not transmitted
(`rx_snr` "never sent over the radio link").

**And the premise of the queued question is itself shaky for Meshtastic specifically.** §1 fact 2: SF is a
channel-wide configuration applied locally from each node's own `Config_LoRaConfig`, with no ADR in the shown
code. A Meshtastic node does not *silently* drop SF7→SF12 in response to link conditions. It is **reconfigured**,
and reconfiguring it off the channel preset means it can no longer decode the rest of the channel — it
disentangles from the flooding domain rather than taxing it. The 18.67× "for everyone" framing describes a
per-node-adaptive-data-rate system, and deep_wiki found no such mechanism here.

---

## 5. What this refutes in the source synthesis

The parent synthesis (§1 leg (a), and its §4 actionable item 1) and the 2026-12-08 field report §4 item 2 both
assert that an SF12 node "has cut channel capacity ~19× **for everyone in its flooding domain**." Three corrections:

1. **18.67× is channel-seconds, not shared capacity.** Under LoRa SF orthogonality it is the SF12 layer's cost,
   not the SF7 layer's (§4).
2. **"For everyone in its flooding domain" is a bound endpoint, not an estimate.** The audibility multiplier is
   unshipped and only bounded in [0, 18.67] (§3 iii).
3. **"Silently drops" presupposes an adaptive mechanism that Meshtastic does not have.** SF is channel-wide
   config; the drop is a reconfiguration that *exits* the domain rather than taxing it (§4).

The parent synthesis's central claim — granularity mismatch — **survives and is strengthened**, but it moves:
the mismatch in leg (a) is not *field vs consequence*, it is **field vs field** (the 60× window split, §3 ii)
**and quantity vs quantity** (seconds vs capacity, §4). Both are the same structural error one level down.

---

## 6. Status of each claim, and what would change the answer

| claim | basis | weight |
|---|---|---|
| No SF field in `MeshPacket`/`Telemetry`/`NodeInfo` | deep_wiki, `meshtastic/firmware` | **secondary**, not source-verified |
| `channelUtilizationPercent()` = 60 s, `utilizationTXPercent()` = 3600 s | deep_wiki | **secondary** |
| 18.6667× symbol-rate ratio, monotonicity | my own arithmetic, recomputed | solid, and a **ceiling not a measurement** |
| SF chirp rate = BW/2^SF; SF = bits/symbol | *Reversing LoRa* p.709 | book, first-party PHY |
| **collisions only at same channel + same SF** | `internetofthingsforarchitects` p.283 | book, **LoRaWAN framing**, one sentence |
| no ADR / SF is channel-wide config | deep_wiki | **secondary**, and it explicitly could not rule out runtime variation elsewhere |

**What would flip this page from DRAFT to STABLE:**
1. The orthogonality sentence verified against the **Semtech LoRa PHY spec or AN1200.13**, not a LoRaWAN
   textbook, *and* a quantified capture threshold (at what relative RSSI does a strong SF12 signal stomp SF7?).
   That is the load-bearing claim in §4 and it currently rests on one sentence from a book about a different
   protocol.
2. Meshtastic firmware source read confirming no runtime SF variation — deep_wiki declined to establish it.
3. One real `air_util_tx` before/after pair from hardware or a live mesh, to test §2(c) against measurement
   rather than against itself.

**Honest limits.** No hardware, no packet capture, no live mesh reading anywhere on this page. The Meshtastic
leg is entirely secondary-source. The 125 kHz / 40-byte assumptions are mine. The correction in §5 is argued
from a book sentence about LoRaWAN and is **my interpretation, not a vendor statement** — if the orthogonality
property is weaker than stated (partial-inter-SF interference is well documented in LoRa literature), the
correction shrinks toward the parent synthesis's original claim but does not vanish, because the window mismatch
(§3 ii) and the counting fibre (§3 i) are independent of it.

---

*BUILD cycle 2026-12-08, answering actionable item 1 of* `wiki/synthesis/2026-12-08_every-field-is-measured-at-a-finer-granularity-than-the-consequence-it-polices.md`*,
built on* `field-reports/2026-12-08_confirmation-by-a-party-with-no-stake-meshtastic-implicit-ack-and-svi-constraint-sets.md`*.
DRAFT: load-bearing §4 claim is one book sentence, the Meshtastic leg is secondary-source, and §2(c) is
untested against measurement.*
