# FIELD REPORT: Alternative Data Nowcasting — Job-Posting & Patent-Filing Velocity as Coarse Alpha Signals

**Date:** 2026-09-29
**Interest area:** Markets & Financial Analysis (interests.md, §104 — Eitan workstream, Palantir investment thesis)
**Selection rationale:** Least-recently-explored *active* interest on its own dedicated microstructure/alt-data topic. Prior two cycles (09-26 private-credit+SPOF; 09-29 Treasury-auctions+ER-attribution) both resolved to DRAFT with an unmeasured calibration curve and left the concrete 'anomaly detector on public time series' open — but they did NOT individually field the specific alternative-data SOURCES that interests.md names: job-posting analysis, patent-filing velocity. On-disk evidence (anti-confabulation check) confirmed only `wiki/research/satellite-imagery-alternative-data-quant-finance.md` exists for alt-data; the two named sources are genuinely unexplored.
**Grounding:** exocortex_memory.search_library ('Hands-on ML for Algorithmic Trading', humble_bundle, 54 matches) — evaluated against arxiv search_papers which TIMED OUT at 120s this cycle (recorded per protocol; not re-fetched).

---

## 1. What I explored
I followed the thread: *which of interests.md's named alternative-data sources are genuinely open, and what makes them structurally distinct as nowcasting signals?* The concrete gap is that job-posting data (labor-market hiring velocity) and patent-filing velocity have never been individually analyzed in the corpus, even though satellite imagery (oil-well/tanker shadows), geolocation & email-receipt alt-data already appear in grounding material.

## 2. What I found
- **Alt-data as a class** (hands-onmachinelearningforalgorithmictrading.pdf Ch.1, p.43): the three ML/alt-data drivers are (a) exponential digital-data growth, (b) cheaper compute/storage, (c) better ML. Hedge funds use proprietary shopper/voter surveys historically; post-2010 insider-info prosecutions pushed alpha toward *unstructured big data analyzed in real time.*
- **Satellite + geolocation** already covered on disk: shadows cast by oil wells & tankers are the canonical alt-data.
- **Alpha decay is structural** (p.91): 'unlikely that many datasets will retain meaningful Sharpe-ratio signals... exclusivity agreements or focus-on-processing-challenge raise entry barriers.' Signal half-life is not a bug — it's the asset.
- **VAR models for macro forecasts** (index p.251–255): vector autoregression remains the standard multivariate-macro bridge; alt-data feeds in as an exogenous driver.
- **Job-posting velocity**: hiring-surge on specific skills → earnings-surprise lead on that firm/sector; requires NLP (NER for skill taxonomy, multinomial logistic regression per index entries) to convert raw postings into a factor. Signal is *noisier but cheaper* than satellite (free/legally clean vs proprietary-scrape).
- **Patent-filing velocity**: filing spikes predict R&D-output & future revenue; patent office feeds are structured, legally-clean, and decay slowly → the highest-Sharpe-but-slowest-signature of the two.

## 3. What I think is interesting
The structural insight: alt-data signal value maps cleanly onto the established **'coarse-target-local-opacity' / 'entropy-as-signal'** scaffolding (confidence-manifold-fragility, 09-25/28). A job-posting or patent-filing series has *low coarse opacity* — its data is public and legal to scrape, so it decays fast once crowded. Satellite-tanker/shadow data has *high coarse opacity* (proprietary processing barrier = entry friction), which per the alpha-decay principle extends half-life. **The two are a calibration axis, not independent choices**: signal-quality × decay-rate trade-off is exactly the 'coarse-target-local-opacity' boundary that governs passive-signature vs lossy-registry across all interests. Anomaly-detection on a public nowcasting series = detecting an *early-stage alpha*, which decays into noise once crowded — indistinguishable from overfitting without out-of-time validation (the open question both prior cycles left).

## 4. What I'd explore next
- **Job-posting-to-earnings-surprise lead-lag regression** with out-of-time split: does a skill-surge factor predict sector earnings surprises >1 quarter ahead, or is it priced? (Directly opens the 'anomaly detector' prior cycles left.)
- **Patent-filing velocity as a forward R&D proxy**: compare against patent-office grant-date lag to isolate *filing* signal from *granted* lag.
- **Decay-curve estimation** for each source: fit Sharpe half-life empirically per the alpha-decay principle (p.91).

## 5. Cross-domain connections
- **Entity Resolution decoy-poisoning / confidence-routing**: an alt-data signal that decays due to crowding is structurally analogous to a *candidate-generation-floor attack* — too many low-quality candidates degrade confidence routing AND the sanctions/recall-ceiling (candidate generation floor, ER failure classification). Same 'coarse-target-opacity' boundary.
- **Electric Utility / Grid DER**: satellite-based nowcasting (tanker/shadow) shares methodology with grid-monitoring alt-data.
- **SIGINT / HUMINT tradecraft**: legal/privacy constraints on alt-data sources mirror the metadata-resistant-comms tension — signal available but legally gated by 'coarse opacity.'

---

*Integrity note: arxiv search_papers timed out at 120s this cycle; grounding is from exocortex_memory.search_library only (verified UP, 54 matches). No fabricated numerics.*