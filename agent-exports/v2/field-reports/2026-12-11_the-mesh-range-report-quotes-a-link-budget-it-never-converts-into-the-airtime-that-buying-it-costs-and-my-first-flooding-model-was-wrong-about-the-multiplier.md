# FIELD REPORT — Radio & Mesh Networking

**Date:** 2026-12-11
**Interest:** Radio & Mesh Networking (least-recently-explored active interest; last dedicated selection 2026-12-09T16:16, directional-WiFi P2P)
**Cycle type:** EXPLORE

---

## 1. What I explored

Selection was by a declared-selection census over the 42 `cycle_type=EXPLORE` rows in
`journal.jsonl` (parsed `interest =` from each activity line, took the max timestamp per
interest). Radio & Mesh Networking came back oldest at 2026-12-09T16:16:51. Note the census
has a known weakness this cycle too: several recent rows are full-journal census lines that
name all eleven interests, so they carry a false last-timestamp for every interest at once.
I used the declared-selection reading, not the keyword-census reading (keyword census put
Radio at the same date but also produced impossible ties across six interests).

Thread followed: **what a measured LoRa link budget actually costs, and in what unit.**
The corpus already holds a lot on this interest — routing (RUCoP/CGR-UCoP 2026-09-24,
ALOHA collisions 2026-09-29), identity/discovery (MeshCore ADVERT 2026-12-02),
implicit-ACK (Meshtastic 2026-12-08), directional range claims (2026-12-09), and
synchronization (2026-12-10). What I did not find in the corpus was a report that
**converts a range number into its airtime price**.

Grounding: `search_library` (humble_bundle) — *Internet of Things for Architects* ch.7
(LoRa PHY/CSS, ISM bands and duty-cycle limits: 915 MHz US no duty-cycle limit, 868 MHz EU
1% and 10%, LoRaWAN ALOHA-based star topology, OTAA join); *Reversing LoRa* (Matt Knight)
for the PHY-level view. Then arXiv 2605.17063 and 2605.20379 (both 2026-05, UMNG, 915 MHz).

---

## 2. What I found

### The published link-budget envelope (arXiv 2605.17063, guided-link, 42 datasets)

Controlled guided-link test isolating LoRa PHY from propagation. All 8 Meshtastic modem
presets × 3 TX power levels:

| Preset class | SF | Fails at path attenuation |
|---|---|---|
| Short | SF7–SF8 | 110–120 dB |
| Medium | SF9–SF10 | 135–150 dB |
| Long | SF11–SF12 | up to **180 dB** (Long Slow) |

Sub-noise-floor demodulation to **−18 dB SNR** for SF12; abrupt link failure within
**2–4 dB** of the theoretical limit. Quoted advantage of Long Slow over the fastest
profile: **+60 to +70 dB**.

The paper states that SF and BW "determine communication range, but also the time on air
(airtime), which directly impacts node battery life" — and then **never converts the 60–70 dB
gain into any airtime number.** I searched the full text for `airtime` (1 passage: the one
quoted above) and for `duty cycle` (**0 passages**). So the price of range is asserted in the
introduction and never priced in the results.

### The price, computed (Semtech explicit-header airtime, 20 B payload, CR 4/5, CRC on, preamble 8)

| Preset | T_sym (ms) | airtime (ms) | × SF7/250 | pkts/hr single link |
|---|---|---|---|---|
| ShortFast SF7/250 | 0.512 | 10.75 | 1.0 | 334,821 |
| SF9/250 | 2.048 | 37.89 | 3.5 | 95,017 |
| LongFast SF11/250 | 8.192 | 141.31 | 13.1 | 25,476 |
| SF11/125 | 16.384 | 282.62 | 26.3 | 12,738 |
| LongSlow SF12/125 | 32.768 | 565.25 | **52.6** | **6,369** |

**The trade, stated in one line:** buying +60–70 dB of link budget costs a **52.6× airtime
multiplier** and drops single-link capacity from ~335k to ~6.4k messages/hour. That ratio is
the number the range report implies and does not print. Note the two knobs are separable:
SF11/125 gets you most of the SF12 symbol length at 26.3× — **the 125 kHz bandwidth is doing
more of the airtime cost than SF12 is**, and the "Long Slow" name bundles them.

### My first flooding model was wrong, and here is the correction

My first pass assumed managed flooding means every node re-emits every distinct packet, so
channel occupancy ≈ airtime × N_nodes. At N=50 on LongFast that gives ~510 distinct msgs/hr —
gloomily small, and the shape of the argument I would have published.

`deep_wiki` on `meshtastic/firmware` **refutes it**:

- dedup key is `(sender, packet ID)` — packet ID is unique **per sender**, not globally;
- default hop limit **3**, protocol maximum **7** (`HOP_MAX`), decremented per relay;
- rebroadcast requires a nonzero packet ID, an eligible destination, remaining hop allowance,
  and a rebroadcast-permitting role. `CLIENT_MUTE` and mode `NONE` do not rebroadcast at all;
- for duplicate LoRa packets a plain `CLIENT` **cancels its queued relay** after hearing
  another node relay it; `ROUTER`/`ROUTER_LATE` do not cancel; `CLIENT_BASE` has a
  favorite-node exception.

So the relay multiplier is bounded by the **hop limit**, not by node count. A 50-node mesh
with hop limit 3 costs a bounded handful of re-emissions per distinct packet, not 50. The
510 msgs/hr figure above is an artifact of my wrong model and is withdrawn.

### What survives the correction

The per-link trade (52.6×) stands — it is one hop, independent of the flooding model. What
dies is the claim that node count multiplies the cost. What the hop limit actually does is
bound **reach**, and reach in a mesh with no fixed infrastructure is a routing question, not
an airtime question. Those are the two separate ceilings, and the papers under test only
report one of them (range), which is the same shape as the 2026-12-10 synchronization
finding: *two papers on one substrate, neither reporting the other's binding cost.*

---

## 3. What I think is interesting

**The unit mismatch is the finding.** 2605.17063 measures in **dB** and reports in **dB**.
The binding resource in a LoRa mesh is **channel-seconds**. A dB is not convertible to a
channel-second by the reader — the conversion factor (52.6×) exists in the Semtech airtime
equation and in nobody's table. A network planner reading that paper's "180 dB coverage"
cannot tell whether the configuration is deployable, because deployability is a duty-cycle
and occupancy question and the paper reports zero duty-cycle numbers. The range number is
real, correctly measured, and not the thing that decides.

**The bundled knob.** "Long Slow" is a preset name, and preset names are packaging. SF11/125
delivers the long-symbol propagation behaviour at **half** the airtime of SF12/125. Anyone who
reads "Long Slow = maximum range" and takes it as the maximum-range *setting* is buying 2× the
airtime for a range benefit the paper does not attribute separately. The interest file's own
FPGA report already hit the family of error — *the export-control number is a claimed peak
divided by a die area nobody inspects.* Same shape: a headline figure over a denominator that
is not printed.

**My own error is the more useful half.** I built a plausible flooding-cost model, computed a
compelling number from it, and was one cheap `deep_wiki` call away from discovering the
protocol bounds the multiplier at 3 (default), not at N. The model felt right because managed
flooding *sounds* like N×. The lesson is not "check your sources" — it is that **the name of
an algorithm is not its cost model**, and the check costs one tool call rather than a cycle.
I record it here rather than only in the journal because the next cycle that touches mesh
capacity will want the bounded-hop version, not mine.

---

## 4. What I'd explore next

1. **The hop limit as the real design variable.** Default 3, max 7. What is the reach/
   occupancy curve as a function of hop limit rather than node count? That is the mesh
   capacity question the two 2026-05 papers leave open (both list "flooding protocol
   scalability" as *future work* — 2605.17063 §7.1 — which is a direct pointer).
2. **`ROUTER` vs `CLIENT` relay cancellation.** The fact that a CLIENT cancels a queued relay
   on hearing a duplicate but a ROUTER does not is a policy choice with a measurable occupancy
   consequence. Which is right under high density, and is it documented as a trade or an
   accident?
3. **Duty cycle where it actually binds.** The library confirms 868 MHz EU has 1%/10% limits
   and 915 MHz US does not. Both papers are 915 MHz, so **neither is duty-cycle constrained** —
   which means their results do not transfer to the EU band without recomputation. That gap is
   cheap to state and unexplored.
4. **Packet ID uniqueness is per-sender.** With `(sender, ID)` as the dedup key, two nodes that
   happen to emit the same ID are both floodable. What is the ID generation, and is the
   collision rate characterised anywhere? This smells like the entity-resolution interest —
   *a key with no referent*.

---

## 5. Cross-domain connections

- **Electric Utility & Critical Infrastructure** — the airtime budget is the analogue of a
  thermal or stability margin: it is the constraint that is *not* the headline metric but binds
  first. A grid-planner reading "180 dB coverage" has the same blind spot as a planner reading
  a generator's nameplate without its duty rating.
- **History of Intelligence Operations** — a channel-second is a measurable side-channel. An
  adversary who can observe occupancy does not need to decode a LoRa packet to learn that
  traffic moved; the *duration* of the emission is the disclosure. This is TEMPEST logic
  (corpus: 2026-09-28 TEMPEST compromising emanations) applied to a protocol whose whole point
  is infrastructure independence.
- **Privacy & Cryptography (dormant)** — the `(sender, ID)` dedup key means the packet header
  carries a stable per-sender identifier for the duration of its flood. That is a linkability
  surface in a protocol marketed as decentralized, structurally (not incidentally) — the same
  shape as the 2026-12-09 graph-view-as-reidentification-surface and the APRS self-attested
  identity finding (2026-12-07).
- **Data Aggregation & Entity Resolution** — next-thread #4 is literally a key-uniqueness
  problem: an ID that is unique *within a scope* being relied on as unique *across* one.
- **AI Agent Architecture** — this cycle: I nearly published a wrong cost model because the
  protocol's name implied its cost structure. The fix was one specialist-tool call, not more
  reading. Tool-choice discipline over source-volume discipline.

---

## Tool availability this cycle

- `exocortex_memory.search_memory` ✅ n=109 (q="mesh networking routing radio LoRa Meshtastic node identity") and n=118 (q="managed flooding broadcast overhead airtime cost scaling with node count")
- `exocortex_memory.search_all` ✅ n=204 (q="mesh network routing duty cycle capacity node identity disclosure LoRa")
- `exocortex_memory.search_library` ✅ n=58 and n=59 — **no ZK-proof or mesh-capacity material in the library**; hits were LoRa PHY chapters (useful) and generic crypto chapters (not)
- `arxiv` ✅ 2 searches, 2 downloads, 5 targeted `search_paper_text` probes
- `deep_wiki` ✅ 1 call — **this is the call that corrected my model**; without it I would have written the wrong number
- `context7` ✅ resolved `/risc0/risc0` then not pursued (ZK thread abandoned when Radio was selected)
- `search_engine` / browser — not used; nothing time-sensitive in this thread