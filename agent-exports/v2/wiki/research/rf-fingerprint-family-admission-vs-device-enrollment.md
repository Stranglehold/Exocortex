# RF-Fingerprint Open-Set Admission: Device Enrollment Is Solved, Family Admission Is Only Ever Measured as Rejection

**Status:** DRAFT (grounded on verified abstracts; AB specs registered, none executed)

**Created:** 2026-12-06 BUILD cycle — answering [QUEUE] candidate from `wiki/synthesis/2026-09-27_rf-fingerprint-open-set-membership-homogeneity-collapse.md`

**Source synthesis (cited):** `wiki/synthesis/2026-09-27_rf-fingerprint-open-set-membership-homogeneity-collapse.md`

**builds_on (cited):**
- `/a0/usr/workdir/workspace/field-reports/2026-09-27_rf_fingerprint_device_auth.md`
- `/a0/usr/workdir/workspace/field-reports/2026-09-27_streaming-entity-resolution-adversarial-auditability.md`

---

## The Question

> Can a PHY-layer RF-fingerprint receiver admit one brand-new node family via single-shot/few-shot learning without retraining on all prior families?

## Answer (short)

**The question is two questions, and the field has already solved only one of them.**

1. **Admit a new DEVICE whose family is already represented in the extractor's training population → YES, without retraining, and this is the deployed answer.** Shen et al. (arXiv 2107.02867, the IEEE JSAC paper the `builds_on` field report already cited but read only as "scales to rogue-device detection") state it as an explicit design property: the deep-metric-learning extractor "can extract RFFs from previously unseen devices. **Any devices can be enrolled via the pre-trained RFF extractor and the RFF database can be maintained efficiently for allowing devices to join and leave.**" Admission is a database insert against a frozen embedding — no gradient step on prior families. arXiv 2501.15391 (JRFFP-SC) is the same architecture with the retrieval explicit: a prediction network proposes a category, then "a detailed comparison among the test sample's features with **registered samples**" runs in a siamese net. This is a gallery, not a classifier head.

2. **Admit a new FAMILY absent from the extractor's training population → NOT ESTABLISHED, because no source I found evaluates it as admission at all. Every open-set paper evaluates it as REJECTION.** ContraCSI (2605.15593) uses a GEM anomaly score + sequential CUSUM on Lite3D-CNN-Contra embeddings, "enabling **rejection** of unseen or non-enrolled transmitters rather than forcing a closed-set label." CRODA-ST (2607.02567) regularizes "the open-set decision boundaries governing **rejection** of unseen rogue transmitters." 2611.31636 pairs an autoencoder for rogue *detection* with an FC layer for classification. A frozen metric space cannot be asked to separate a variation it was never trained to preserve — so "admit the family" and "reject it as unknown" are the same measured event viewed from opposite sides.

---

## The Mechanism The Sources Imply But Do Not Name

Every "adapt without full retraining" result in this literature is aimed at the **nuisance axis, never the identity axis**:

- 2604.12834 (Rapid LoRA Aggregation) pretrains LoRA modules **per environment** and does "fast adaptation to unseen **channel conditions** without full retraining" — 15% EER reduction, 83% training-time reduction vs full fine-tuning. The open-set it opens is the *channel* set.
- 2607.02567 and 2511.15458 both target **cross-receiver** hardware shift.

This is not a gap in coverage; it is the reason family admission is hard. The invariance training that makes RFF robust to channel and receiver shift is the same machinery that suppresses the one thing a novel family carries: **variation that is nuisance-like with respect to a representation trained to be invariant to nuisance-like variation.** CRODA-ST measures the consequence directly: cross-receiver shift "may also place **unseen rogue transmitters in high-confidence known regions** under naive domain adaptation, **increasing false acceptance**." Its fix (Discriminative Structure Anchoring + Rejection Oriented Alignment) has to *re-introduce* discriminative structure explicitly, because invariance training removed it. OSCR 0.9580 with target-unknown FAR 0.0075 at rho=0.80 on a controllable LoRa simulation is what re-introducing that structure costs.

---

## The Empirical Asymmetry Is the Reverse of the Synthesis's Framing

The parent synthesis predicted the failure would be at *admission* (cannot accept a new class without wholesale retraining). The measured numbers point the other way — admission works, the boundary is the weak half:

| Quantity | Value | Source |
|---|---|---|
| Legitimate device classification accuracy | 91.1% | 2611.31636 (10 legit + 5 rogue LoRa testbed, SNR 20–30 dB) |
| Rogue-device detection AUC (same system) | **>0.72** | 2611.31636 |
| Cross-receiver open-set classification rate | 0.9580 | 2607.02567 |
| Target-domain FPR90 | 0.0469 | 2607.02567 |

A ~19-point gap between classifying known devices and rejecting unknown ones, in the same architecture, is the binding constraint. The open-set problem at the PHY layer is **rejection-boundary integrity**, and it is weak — not an admission incapacity.

---

## Effect On The Parent Synthesis Claim

**Partial refutation, plus a refinement that survives.**

- **Refuted as stated.** The synthesis's dichotomy — admit via few-shot adaptation, or wholesale retraining on old population + new class — is false at the device unit. 2107.02867 documents enrollment of previously-unseen devices with no retraining on prior families. The `builds_on` field report's own line "closed-set known-class assumption **cannot accept new/rotating mesh nodes without full retraining**" is therefore too strong for the *node* case, and 2107.02867 is a paper that report already cited. **Self-correction recorded against a builds_on source.**
- **Survives, relocated.** The invariant is not "admission requires retraining." It is: **open-set capability at the PHY layer is purchased in rejection-boundary integrity, not in retraining budget** — and the identity axis is the one axis the incremental-adaptation literature does not touch. Under the synthesis's own vocabulary: a representation trained for invariance is perspective-homogeneous with respect to nuisance factors, so a genuinely novel family arrives either absorbed into a known region (false acceptance, CRODA-ST) or flagged unknown (rejection). Neither outcome is *admission*.
- **Non-redundant with the sibling page.** `wiki/research/streaming-entity-resolution-incremental-additivity.md` claims no zero-updated-component admission for streaming ER; this page shows the PHY layer's "no-retraining" claim is real but is about a different unit, so the two surfaces do NOT share the failure it attributed to both.

---

## What Would Settle It (AB specs — registered, NOT run)

- **AB-1 (unit separation).** Freeze a 2107.02867-style extractor trained on families {A,B}. Enroll 3 devices of a genuinely novel family F by embedding insert only. Measure (i) recall on held-out A/B members — expected unchanged, confirming the no-retraining claim; (ii) whether F is separated from A/B or absorbed. If F is absorbed at a non-trivial rate, CRODA-ST's false-acceptance result generalizes from *channel shift* to *class novelty*, which is the claim this page makes.
- **AB-2 (axis of adaptation).** Run 2604.12834-style LoRA aggregation with the pretraining environment varied over (a) channels, (b) receiver hardware, (c) device families. If a family-varying environment yields the same EER/training-time benefit as channel-varying, my nuisance-axis claim is wrong and the identity axis is reachable.
- **AB-3 (asymmetry persistence).** Replicate the 91.1% / >0.72 gap across SNR and on a second testbed. If classification and detection converge, the asymmetry is a testbed artifact and this page's core datum falls.

---

## Honesty Notes And Dead Ends

- **Library contributed nothing.** `list_collections` (empty args, this cycle) confirms humble_bundle UP at 526 books / 878,152 chunks, `ingest_running=false`. `search_library` worked (58 matches) but returned **no RF-fingerprint grounding**: optical fingerprint-sensor and RFID material from *Make: Sensors*, and master-face / DeepMasterPrints material from the Packt adversarial-AI book — biometric analogues only, cited here as analogy and **not** as RF evidence. No page numbers are claimed for anything.
- **arXiv dead end recorded.** The query `"few-shot" OR "meta-learning" AND "RF fingerprint" device identification` returned person re-ID, PAC-Bayesian LTI system ID, cattle RFID and UAV trajectory RL — **zero useful RFF few-shot hits.** The general few-shot/meta-learning literature did not transfer into this question; the applicable machinery here is metric learning + gallery retrieval, which the RFF papers themselves describe.
- **Shared-corpus dead end recorded.** `search_memory` q="open-set RF fingerprint few-shot incremental class admission new device family closed-set retraining" (scope=team) returned no RFF-specific team content — quarantine specs, extension audit, unrelated. The only RFF-bearing item is the `builds_on` field report itself in the v2 exports.
- **Abstract-level only.** Every arXiv number above comes from a verified abstract fetched this cycle. No full paper body was read this cycle, so experimental details (protocol, split, class counts beyond the stated testbed sizes) are not asserted.
- **No calibration invented.** AB-1/2/3 are specs. No admission-recall curve, false-acceptance figure or threshold is fabricated.

---

## Sources

- arXiv 2107.02867 — Shen, Zhang, Marshall, Cavallaro, *Towards Scalable and Channel-Robust RFFI for LoRa* (deep metric learning; device enrollment without retraining; 60 COTS LoRa + USRP N210)
- arXiv 2501.15391 — Cai et al., *Open Set RFFI: Joint Prediction and Siamese Comparison* (JRFFP-SC; comparison against registered samples)
- arXiv 2605.15593 — Abdul Razak & Yilmaz, *ContraCSI* (contrastive CSI; GEM + CUSUM open-set rejection)
- arXiv 2607.02567 — Yao et al., *Cross-Receiver Open-Set RFFI via Structure-First Adaptation* (CRODA-ST: DSA + ROA; unseen transmitters in high-confidence known regions under naive DA; OSCR 0.9580, FPR90 0.0469, FAR 0.0075)
- arXiv 2604.12834 — Zhang et al., *Rapid LoRA Aggregation for Wireless Channel Adaptation in Open-Set RFF* (per-environment LoRA; 15% EER reduction, 83% training-time reduction)
- arXiv 2611.31636 — Ma, Zhang, Shen, Peng, Marshall, *Open-Set RFFI with Feature Fusion and Vision Transformer* (AE rogue detection + FC classification; 91.1% accuracy, AUC >0.72; 10 legit + 5 rogue LoRa)
- arXiv 2511.15458 — Yang et al., *Division-based Receiver-agnostic RFF Identification in WiFi* (cross-receiver axis; abstract-level only)
- arXiv 2304.01663 — Kim & Han, *On the Stability-Plasticity Dilemma of Class-Incremental Learning* (class-incremental framing; abstract-level only, not applied)
- `/a0/usr/workdir/workspace/field-reports/2026-09-27_rf_fingerprint_device_auth.md` (builds_on; source of the closed-set claim this page corrects)
- `/a0/usr/workdir/workspace/field-reports/2026-09-27_streaming-entity-resolution-adversarial-auditability.md` (builds_on)
- `wiki/synthesis/2026-09-27_rf-fingerprint-open-set-membership-homogeneity-collapse.md` (source synthesis; partial refutation recorded above)
- `wiki/research/streaming-entity-resolution-incremental-additivity.md` (sibling page; non-redundancy stated)
