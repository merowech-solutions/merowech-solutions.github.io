---
title: Explainable ECG Learning: Concept Bottlenecks, Self-Organizing Maps, and Audited 12-Lead Cardiac Data Pipelines
subtitle: An open-source reference suite for clinically interpretable cardiac AI—uniting audited 12-lead ECG data pipelines (ecg-data-repo), per-timestamp Concept Bottleneck & Embedding Models (ecg-heartbeat-cbm), and disentangled toroidal Self-Organizing Maps (ecg-som).
date: 2026-01-15
date_label: JAN 2026
read_time: 10 MIN READ
topic: EXPLAINABLE AI × MEDICAL TIME SERIES
tags: Explainable AI, ECG, Concept Bottleneck Models, Self-Organizing Maps, Time Series
slug: explainable-ecg-learning-open-source-reference
alt_slug: explainable-ecg-learning-open-source-referenz
---

Clinical **12-lead electrocardiogram (ECG)** analysis is one of the highest-stakes domains for sequential Machine Learning. While deep convolutional and recurrent networks achieve high diagnostic accuracy on waveform classification, black-box risk scores give cardiologists little verification of *which waves drove a diagnosis*, *whether demographic confounders polluted latent features*, or *how uncertain the model is at ambiguous cycle boundaries*.

To demonstrate how **interpretable-by-design Machine Learning** works end-to-end—from audited raw telemetry to live visual inspection—the open-source organization I founded, **[Explainable ECG Learning](https://github.com/explainable-ecg-learning)**, brings together curated 12-lead ECG data pipelines, per-timestamp **Concept Bottleneck & Concept Embedding Models**, disentangled **Self-Organizing Maps**, and browser-ready interactive explorers.

:::callout Open-Source Organization & Live Interactive Explorers
Browse the repositories at [github.com/explainable-ecg-learning](https://github.com/explainable-ecg-learning) ([ecg-data-repo](https://github.com/explainable-ecg-learning/ecg-data-repo), [ecg-heartbeat-cbm](https://github.com/explainable-ecg-learning/ecg-heartbeat-cbm), [ecg-som](https://github.com/explainable-ecg-learning/ecg-som)) or launch the live web explorers directly at [ecg-heartbeat-cbm.vercel.app](https://ecg-heartbeat-cbm.vercel.app) and [ecg-som.vercel.app](https://ecg-som.vercel.app).
:::

![Per-timestamp dense soft-segmentation Concept Bottleneck and Concept Embedding predictions with boundary uncertainty on PTB-XL Test Record #9](/assets/img/insights/explainable-ecg/dense_softseg_cbm_vs_cem.png "Figure 1 — Per-timestamp 100 Hz (10 ms) wave concepts (P, PQ, QRS, ST, T) predicted by DenseSoftSegCEM and DenseSoftSegCBM against Zenodo 7610236 ground truth on PTB-XL Test Record #9, with aleatoric + epistemic uncertainty σ(t) peaking cleanly at wave onsets and offsets.")

## 1. Audited 12-Lead ECG Data Foundations (`ecg-data-repo`)

Interpretable models remain brittle if underlying clinical cohorts contain unflagged flatlines, baseline wander, mains interference, or unaligned splits. **[ecg-data-repo](https://github.com/explainable-ecg-learning/ecg-data-repo)** establishes a reproducible PyTorch data layer backed by `41` executed audit notebooks and versioned per-record error tables (`0_clean` through `3_severe_error`):

| Corpus | Audited Records | Clean Records (`0_clean`) | Key Role in Suite |
| --- | --- | --- | --- |
| **PTB-XL** | `21,799` | `10,154` (`46.6%`) | Primary training & Fold-10 benchmark with 24-class Zenodo 7610236 delineations |
| **MIMIC-IV-ECG** | `800,035` | `421,460` (`52.7%`) | Large-scale sentinel cleaning & hospital cohort diversity |
| **Georgia 12-Lead ECG** | `10,344` | `8,770` (`84.8%`) | External US SNOMED-CT validation cohort (`8.77M` timestamps @ `100 Hz`) |
| **Chapman-Shaoxing** | `45,053` | `29,708` (`65.9%`) | External 9-class / 14-class rhythm & morphology transfer testbed |
| **CODE-15%** | `345,779` | `79,857` (`23.1%`) | Partial-HDF5 guarded large-scale Latin American corpus |
| **Combined Corpus** | `547,452` | `126,374` (`23.1%`) | Unified `0_clean`, resampled, notch-filtered multi-cohort benchmark |

Every dataset loader exposes unified `max_error_severity` and `exclude_error_flags` switches so researchers and practitioners can test models on clean baselines or intentionally stress-test them against noisy recordings.

## 2. Per-Timestamp Concept Bottlenecks & Uncertainty (`ecg-heartbeat-cbm`)

**[ecg-heartbeat-cbm](https://github.com/explainable-ecg-learning/ecg-heartbeat-cbm)** ([live explorer](https://ecg-heartbeat-cbm.vercel.app)) replaces opaque 1D classification with **per-timestamp `100 Hz` (`10 ms`) Dense 1D U-Net Soft-Segmentation** trained over mutually exclusive cardiac simplex concepts: `wave6` (`[P, PQ, QRS, ST, T, TP]` where `TP` explicitly tracks inter-beat isoelectric intervals) and fine-grained `fiducial24` (onset, peak, and offset classes). Upstream of the five diagnostic superclasses (`NORM`, `MI`, `STTC`, `CD`, `HYP`), the architecture decomposes boundary confidence into **heteroscedastic aleatoric** and **MC-Dropout epistemic** uncertainty `σ(t)` while supporting causal test-time concept interventions.

- **Sharpest delineation & low failure rates:** On PTB-XL Test Fold 10 (`2,198` records, `2.20M` timestamps, 3 seeds), gradient-isolated **`dense_cbm_detached`** achieves `97.01%` segmentation accuracy, `0.9472` Hard Macro-Dice, and a `4.5 ms` T-wave MAE with a `0.0%` failure rate (versus `43.7 ms` for classical NeuroKit2 DWT).
- **Rich embeddings vs. strict bottlenecks:** **`dense_cem`** matches black-box discriminative power (`0.9013` Pathology AUROC) with the highest segmentation error-detection AUROC (`0.8884`) and a `2.23×` boundary-to-interior `σ` peak contrast, while detached `dense_cbm_detached` reduces excess temporal leakage below zero (`Δ = -0.0022`).
- **Zero-shot clinical validity on Georgia 12-Lead ECG:** Evaluated zero-shot across `8,770` audited Georgia recordings (`Figure 2`), **`dense_cem`** achieves `0.969 / 0.948 / 0.805` F1 (`QRS / P / T`), `99.35%` valid canonical cardiac cycle transitions, and `0.8276` 4-class pathology AUROC (ahead of the matched `dense_blackbox` at `0.8257`). Predicted wave spans directly recover textbook electrophysiology—detecting widened `QRS` in left bundle branch block (`LBBB`, AUROC `0.986`), prolonged `PR` intervals in 1st-degree AV block (`IAVB`, AUROC `0.903`), and elongated `QT` in `LQT` (`0.760`).

![Zero-shot external validation on 8,770 audited Georgia 12-Lead ECG recordings showing wave bands, boundary uncertainty, and clinical interval recovery](/assets/img/insights/explainable-ecg/external_georgia_segmentation.png "Figure 2 — Zero-shot external validation on unseen Georgia 12-Lead ECGs: predicted wave bands track atrial fibrillation, RBBB, and LBBB beats closely (top), match in-domain PTB-XL peak F1 (bottom left), and recover diagnostic QRS/PR/QT intervals across 8,770 clinical traces (bottom right).")

## 3. Disentangled Unsupervised Cardiac Maps (`ecg-som`)

Labels are scarce across rare rhythms, and demographic shortcuts such as patient age and sex often leak into cardiac embeddings. **[ecg-som](https://github.com/explainable-ecg-learning/ecg-som)** ([live explorer](https://ecg-som.vercel.app)) addresses both challenges via a **Deep Probabilistic Self-Organizing Map (DPSOM-ECG)** with **three dedicated lead-wise convolutional encoders**: `z` for cardiac morphology, `z_age`, and `z_sex`.

![DPSOM-ECG disentangled architecture with separate morphology, age, and sex encoders and closed-form demographic residualization](/assets/img/insights/explainable-ecg/dpsom_architecture.png "Figure 3 — DPSOM-ECG architecture: normalized beats feed three separate encoders; closed-form Gram–Schmidt cross-covariance residualization projects demographic directions out of morphology latent z prior to toroidal SOM clustering while dedicated heads retain age and sex prediction.")

Before assigning heartbeats to a toroidal `8×8` or `16×16` Self-Organizing Map, normalized cross-covariance directions `cov(μ, age)` and `cov(μ, sex)` are orthonormalized via Gram–Schmidt in FP32 and projected out of `z`:

- **Stronger zero-shot cross-cohort transfer:** Removing demographic directions boosts unsupervised record-level Adjusted Mutual Information (`Rec AMI` at `k = 64`) on both unseen test cohorts—lifting Georgia from `0.1680` to `0.1914` and Chapman-Shaoxing from `0.1822` to `0.1989`, outperforming both `VAE + K-Means` (`0.1667` / `0.1438`) and supervised `1D-ResNet h + K-Means` (`0.1258` on Chapman-Shaoxing).
- **Retained demographic signal where wanted:** Dedicated `z_age` and `z_sex` branches reach `8.31` yr Age MAE and `0.884` Sex AUROC on PTB-XL (`10.72` yr MAE on Chapman-Shaoxing), cleanly isolating demographic variation instead of entangling it with rhythm morphology.
- **Interactive clinical inspection (`Figure 4`):** The zero-cold-start [ECG-SOM Explorer](https://ecg-som.vercel.app) renders mean 12-lead node prototypes across the toroidal grid and allows specialists to inspect class distributions or upload new `.hea`/`.npy`/`.csv` recordings directly.

![Interactive ECG-SOM Explorer displaying a 16x16 toroidal grid of 12-lead ECG node prototypes and diagnostic class overlays](/assets/img/insights/explainable-ecg/ecg_som_explorer.png "Figure 4 — The interactive ECG-SOM Explorer (ecg-som.vercel.app): each tile visualizes the learned 12-lead ECG prototype waveform and class distribution across a 16×16 toroidal Self-Organizing Map, enabling immediate visual inspection and live ECG placement.")

## 4. What This Reference Suite Demonstrates for Applied ML Consulting

Although ECG telemetry provides the open benchmark for this suite, its architectural lessons transfer directly to high-stakes **industrial sensor analytics, predictive maintenance, energy forecasting, and regulated healthcare AI**:

1. **Audit data integrity systematically before training:** Per-record error labels and artifact audits catch resampling glitches, sentinel values, and distribution mismatches long before they corrupt downstream classifiers.
2. **Design interpretability and disentanglement directly into the trunk:** Whether via structured concept bottlenecks (`ecg-heartbeat-cbm`, echoing my findings on [FordA concept bottlenecks](/en/insights/post-hoc-vs-interpretable-by-design-time-series-xai/)) or demographic residualization (`ecg-som`), interpretable-by-design representations regularly match or surpass black boxes under external shift.
3. **Deliver interactive evidence—not static accuracy tables:** Precomputed static explorers and uncertainty curves give clinicians, plant engineers, and **EU AI Act Article 27** governance reviewers ([FRIA workflows](/en/insights/fundamental-rights-impact-assessment-high-risk-ai/)) inspectable proof at the level of every cycle.

### Open-Source Repositories & Live Explorers

- **GitHub Organization:** [github.com/explainable-ecg-learning](https://github.com/explainable-ecg-learning)
- **Audited Multi-Cohort Data Pipelines:** [explainable-ecg-learning/ecg-data-repo](https://github.com/explainable-ecg-learning/ecg-data-repo)
- **Per-Timestamp Soft-Segmentation CBM & CEM:** [explainable-ecg-learning/ecg-heartbeat-cbm](https://github.com/explainable-ecg-learning/ecg-heartbeat-cbm) · [Live Explorer](https://ecg-heartbeat-cbm.vercel.app)
- **Disentangled Self-Organizing Maps (DPSOM-ECG):** [explainable-ecg-learning/ecg-som](https://github.com/explainable-ecg-learning/ecg-som) · [Live Explorer](https://ecg-som.vercel.app)
