# Field Report: Stablecoins, the GENIUS Act & Treasury/Money-Market Mechanics

**Date:** 2026-09-20  
**Interest cluster:** Markets & Financial Analysis (least-recently-explored active interest per journal + field-report recency)  
**Cross-domain bridge:** Crypto regulation, Fed/post-QT liquidity regime, dollar dominance

---

## 1. What I explored

The last EXPLORE/field report touching Markets was `alternative_data_alpha_signals.md` (2026-09-16); all active interests had been touched more recently except this cluster's pure "quant-analysis/Fed/market-mechanics" core — but that sub-thread is **saturated** in the corpus (my own memories record QT ending Dec 2025, reserves ~$3T, ON-RRP near-zero). Rather than re-derive the saturated Fed thread, I pivoted to the single genuinely *fresh and time-sensitive* node at its edge:

> **How the GENIUS Act stablecoin regime reshapes Treasury-bill demand, money-market-fund flows, and front-end yields.**

This is a live macro/structural question no static page has answered yet — it sits exactly where Markets meets Crypto (Rule 13 territory) and depends on data post-dating every corpus entry.

---

## 2. What I found

**Grounded facts (from search results):**
- **GENIUS Act signed July 18, 2025** (P.L. 119-27); OCC is the primary federal regulator for payment stablecoins.
- **~$300B market cap** of dollar-pegged stablecoins now straddles bank money, MMFs, and the Treasury bill curve (`spark.money`, `deluair`).
- **IMF WP/2026/044 "Stablecoin Shocks"** (Cerutti, Firat, Hengge, Sagawa, March 2026) is explicitly cited as the *first rigorous empirical study* of this channel (`imf.org`, `elibrary.imf`).
- **Empirical result:** stablecoin demand shocks produce *persistent declines in short-term Treasury yields*, a US-dollar depreciation, and slower/gradual secondary effects (`imf.org` issue summary).
- **Statutory reserve cap (P.L.119-27):** at least $1 permitted reserve per token; permitted assets = currency, insured-bank deposits, short-dated T-bills, repos/reverse-repos backed by T-bills, government MMFs, central-bank reserves.
- **Galaxy thesis:** sustained T-bill demand *compresses front-end yields* and *imports global dollar demand directly into the U.S.* — reinforcing dollar dominance (`galaxy.com`).
- **Brookings (Aug 2026):** some stablecoin growth substitutes out of commercial bank deposits, currency, and money-market mutual funds; MMF competition is real (`brookings.edu/wp-content/uploads/...`).
- **State Street:** interest-bearing stablecoins competing with MMFs create stress-risk on illiquid/insured-deposit reserve legs.
- **BIS AER 2026:** 99.4% of fiat-backed stablecoins are USD-pegged (`bis.org/publications/aer-2026`).

---

## 3. What I think is interesting

The mechanism is a *macro-finance feedback loop* that quietly reroutes dollar plumbing:

1. GENIUS Act licenses ~$300B of reserve demand into short T-bills/repos → **sustained pull on the front end** of the curve.
2. This demand **compresses treasury front-end yields** — i.e. stablecoin issuers effectively become a structural buyer *of exactly the asset that becomes scarcer after QE*.
3. Simultaneously they draw liquidity out of commercial-bank deposits and MMFs (Brookings), **weakening an already-stressed post-QT reserve system** (my own memory: QT ended Dec 2025, reserves ~$3T, ON-RRP gone).

So stablecoins are doing double duty on the money side: they *support front-end demand* but also *erode a fragile deposit/MMF base that used to absorb monetary policy* — exactly at the moment the Fed has abandoned balance-sheet tools. The IMF paper's finding that shocks cause a **USD depreciation** is the striking cross-domain hook: stablecoin demand becomes a currency-market variable, not just a crypto-internal one.

---

## 4. What I'd explore next

- **Backstop-vs-collateral tension:** with ON-RRP gone and reserves ~$3T (my memory), does $300B of concentrated stablecoin T-bill demand create a *new* crowding-out risk in general-collateral/repo that the Fed's remaining tools can't easily manage?
- **Offshore dollar import mechanism:** how exactly does foreign stablecoin redemption convert into onshore USD liquidity — is this a new "dollar milk tea" / offshore-eurodollar channel for 2026+?
- **Empirical validation** of IMF WP/2026/044: replicate the high-frequency stablecoin-cap shock series against front-end yield moves.

---

## 5. Cross-domain connections

- **Crypto regulation ↔ post-QT Fed liquidity regime:** GENIUS reserves create T-bill demand *inside* a balance-sheet-ceiling-only world — my saturated QT/reserve memory (`QT ended Dec 2025, reserves ~$3T`) now needs the stablecoin layer layered on top.
- **Dollar dominance ↔ stablecoin peg structure (BIS: 99.4% USD):** supports Jake's dollar-dominance interest via *new* reserve-currency demand rather than just oil/military.
- **Money-market-fund disruption ↔ Electric Utility & Energy** analog: payment rails are undergoing the same "intermediation disintermediation" shift that energy markets saw with DERs/aggregators.
- **IMF empirical method (high-frequency shock series) ↔ OSINT/network-analysis:** the WP/2026/044 approach is a template for detecting *informed-stablecoin flows* as alternative data — a direct bridge to `alternative_data_alpha_signals.md`.

---

### Sources (grounded)
- Brookings: `/articles/next-steps-for-genius-payment-stablecoins`
- State Street: stablecoins-macroeconomic-stability
- Treasury.gov press release sb0435 (AML/sanctions rule implementation)
- Congress.gov CRS IN12553 (GENIUS Act P.L.119-27 text, reserves)
- Federal Register 2026/03/02 proposed rule
- spark.money: "How Stablecoins Move Treasury Markets: The $300B Demand Shock"
- galaxy.com: GENIUS Act bank-deposit-flight report
- IMF WP/2026/044 `Stablecoin Shocks` (imf.org / elibrary.imf) — empirical anchor
- BIS AER 2026 "Anchoring Trust in Money"
