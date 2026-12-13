---
title: Bridging the Gap: Extracting and Communicating Visual Explanations for Time Series Models
subtitle: From Udo Schlegel’s December 2025 pitch talk for Munich Re & MCML—how dense pixel visualizations (DAVOTS), global attribution projections, and counterfactual reprojections make black-box time-series models intelligible at dataset scale.
date: 2025-12-08
date_label: DEC 2025
read_time: 10 MIN READ
topic: VISUAL XAI × TIME SERIES
tags: Explainable AI, Visual Analytics, Time Series, DAVOTS, Counterfactuals
slug: bridging-the-gap-visual-explanations-time-series
alt_slug: luecke-schliessen-visuelle-erklaerungen-zeitreihen
---

Sequential telemetry—from wind-turbine sensor streams and industrial vibration logs to ECG waveforms and financial risk indicators—is everywhere across modern operations. Deep learning models excel at extracting predictive patterns from these sequences, yet understanding *how* a trained model reaches its decisions remains difficult. Finding learned temporal patterns mathematically is already challenging; **communicating them clearly to engineers, actuaries, and decision-makers is often even harder**.

Drawing on Udo Schlegel’s December 8, 2025 pitch talk for **Munich Re & the Munich Center for Machine Learning (MCML)**—*Bridging the Gap: Extracting and Communicating Explanations for Time Series Models*—this insight walks through practical visual analytics workflows that scale local XAI explanations to entire datasets and turn counterfactual edits into global diagnostic evidence.

:::callout Interactive Live Prototypes & Research Portal
Explore the interactive [DAVOTS Dense Attribution Workspace](https://davots.time-series-xai.dbvis.de/), experiment with combined attribution and counterfactual projections in [Visual Explanations on Time Series](https://visual-explanations.time-series-xai.dbvis.de/), and browse all open-source tools and publications at [time-series-xai.dbvis.de](https://time-series-xai.dbvis.de/).
:::

![Pipeline converting raw time series, model activations, and unordered attributions into ordered dense pixel matrices and percentile pattern summaries](/assets/img/insights/bridging-gap/davots-ordering-pipeline.png "Figure 1 — From unordered raw sequences to revealed model strategies: aligning time series, neural activations, and attribution vectors (A–B), reordering samples by attribution similarity (C), and brushing coherent strips into interactive percentile plots (D).")

## 1. Why Extracting & Communicating Time-Series Explanations Is Hard

When teams apply standard post-hoc Explainable AI techniques—such as Saliency, LRP, DeepLIFT, LIME, or SHAP—to sequential models, three structural obstacles appear immediately:

1. **Time series are not directly intelligible:** Unlike a photograph of a locomotive or a natural-language sentence, a `500`-step oscillating sensor trace does not carry obvious semantic objects for human eyes.
2. **XAI tools were built for intelligible data:** Coloring every point along a raw waveform turns an attribution vector into dense stripes that fail to separate signal mechanics from gradient noise.
3. **Standard attributions remain purely local:** Inspecting one sample at a time reveals nothing about whether a decision reflects a global fault signature or a brittle edge case. Moreover, different XAI methods frequently highlight conflicting intervals on the very same curve.

![Comparison of five post-hoc attribution heatmaps (Saliency, LRP, DeepLIFT, LIME, SHAP) on a single FordA waveform](/assets/img/insights/bridging-gap/five-attributions-comparison.png "Figure 2 — Five attribution methods evaluated on the same FordA test sequence: Saliency, LRP, DeepLIFT, LIME, and SHAP disagree across key oscillation windows while generating visually dense, single-sample ribbons.")

To communicate what a model actually learned across hundreds or thousands of operating cycles, explanations must move beyond isolated single-series overlays—across **time-point**, **subsequence**, and **instance-based** perspectives (Theissler, Spinnato, Schlegel & Guidotti, *IEEE Access* 2022).

## 2. Scaling to Full Datasets with DAVOTS (Dense Pixel Visualizations)

Instead of scrolling sequentially through hundreds of line charts, **DAVOTS** (*Dense Attributions and Activations Visualization Over Time Series*) renders every recording, internal activation profile, and attribution vector simultaneously inside synchronized **Dense Pixel Visualizations**. Each time series becomes a compact horizontal pixel row (`x = time steps`, color = signal value or attribution magnitude).

On an unsorted dataset, those dense pixels look like static noise (`Figure 1B`). Applying an **attribution-driven ordering strategy**—for example, hierarchical **Ward Euclidean clustering on attribution vectors** rather than raw amplitude—immediately groups cycles by *how the classifier reasons about them*. Hidden temporal motifs and anomalous sub-regimes snap into crisp, horizontally aligned bands (`Figure 1C`) that analysts can brush directly into aggregated **Percentile Plots** showing the median, interquartile spread, and outlier envelopes of each discovered pattern.

![Interactive DAVOTS workspace showing synchronized dense pixel views of time series data, activations, attributions, histograms, and floating percentile plots](/assets/img/insights/bridging-gap/davots-interactive-overview.png "Figure 3 — Full interactive DAVOTS workspace: synchronized dense pixel matrices for raw time-series data, hidden layer activations, and DeepLIFT attributions paired with marginal histograms and interactive percentile plots for brushed cohorts.")

## 3. Global Summary Exploration: Comparing Projection Spaces

Dense pixel matrices excel at surfacing temporal structure, while dimensionality reduction helps analysts compare *global decision geometry* across competing feature and explanation representations. By projecting an entire dataset via **PCA**, **t-SNE**, and **UMAP** across raw time series, frequency spectra (`FFT`), `model-logits`, and seven attribution extractors (Occlusion, `grad*input`, DeepLIFT, Integrated Gradients, Shapley Sampling, and LIME), we can score class separability quantitatively using a **Cluster Score (`CS`)**.

![Three-by-nine projection matrix comparing PCA, t-SNE, and UMAP across raw signals, FFT, model logits, and six attribution extractors](/assets/img/insights/bridging-gap/global-projection-matrix.png "Figure 4 — Global 2D projection comparison across PCA, t-SNE, and UMAP: projecting raw waves (CS = 0.08–0.26) or FFT spectra (CS = 0.28–0.48) leaves classes entangled, whereas attribution spaces such as Shapley Sampling, Occlusion, and LIME reach Cluster Scores between 0.71 and 1.00.")

Two practical diagnostics stand out from Figure 4:

- **Raw signals vs. learned explanation geometry:** Projecting raw curves (`CS = 0.08–0.26`) shows tangled class overlap because small phase shifts dominate Euclidean distances, whereas attribution projections (`CS` up to `0.82–1.00`) organize instances along the exact features the classifier separates.
- **Spotting boundary cases at a glance:** Color-coding true labels against model predictions highlights misclassified points sitting near cluster bridges or deep inside opposite-class territory—turning them into immediate audit targets.

## 4. Closing the Loop: Local Counterfactuals & Global Reprojection

Once a global projection flags a suspicious outlier—for example, misclassified test instance **`ID 41`** (`Label: -1`, `Prediction: 1`)—analysts can close the loop between **local explanations** and **global projection geometry**:

![Local attribution and counterfactual inspection comparing sample ID 41 and counterfactual cf-41](/assets/img/insights/bridging-gap/local-cf-attribution-id41.png "Figure 5 — Local counterfactual and DeepLIFT inspection for sample ID 41 (Prediction: 1) versus counterfactual cf-41 (Prediction: -1): overlaying both signals isolates the minimal localized modification around t ≈ 285 that reverses the model’s decision.")

1. **Local Attribution + Counterfactual Inspection:** In Figure 5, overlaying original signal `ID 41` with counterfactual `cf-41` (`Prediction: -1`) reveals that altering only a small local dip around `t ≈ 285` flips the classifier’s output, while surrounding DeepLIFT bands shift accordingly.
2. **Global Counterfactual Reprojection:** Reprojecting both `ID 41` and `cf-41` back into the **IPCA** embedding (`Figure 6`) compares how the transition looks in `model-logits` space (`Cluster Score: 0.58`, where classes still overlap heavily) versus `deeplift` attribution space (`Cluster Score: 0.83`), where the trajectory cleanly crosses from one well-separated cluster into the opposite-class region.

![Global IPCA reprojection comparing model-logits and DeepLIFT spaces as counterfactual cf-41 crosses the decision boundary](/assets/img/insights/bridging-gap/counterfactual-reprojection-id41.png "Figure 6 — Reprojecting counterfactual cf-41 back into global IPCA views: in DeepLIFT attribution space (right, CS = 0.83), the trajectory bridges cleanly across separated class clusters, revealing both local edit magnitude and global class alignment.")

Combining local counterfactuals with global reprojection ensures engineers never over-interpret a single plot: we immediately see whether a minimal fix moves the sample into a genuinely dense in-distribution region or merely across a fragile local boundary.

## 5. Key Takeaways for Production ML & Risk Analytics

As summarized at the close of the Munich Re & MCML pitch talk, four practical lessons govern how we build trustworthy sequential and operational Machine Learning systems at Merowech Solutions:

- **Deep models perform strongly on time series—until validation lags:** Neural networks and gradient ensembles capture subtle multi-scale patterns, but standard accuracy metrics cannot detect spurious shortcuts.
- **XAI extracts learned patterns—yet visualization dictates adoption:** Algorithmic attributions only create organizational value when encoded visually so domain specialists, risk officers, and engineers can reason over cohorts together.
- **Uniting algorithms with coordinated views closes the understanding gap:** Linking **dense pixel matrices**, **global attribution projections**, and **reprojected counterfactuals** connects dataset-wide strategy audits with millimeter-level signal inspection—forming a practical bridge between [post-hoc vs. interpretable-by-design modeling](/en/insights/post-hoc-vs-interpretable-by-design-time-series-xai/), [EU AI Act FRIA governance](/en/insights/fundamental-rights-impact-assessment-high-risk-ai/), and our foundational [Time-Series XAI dissertation research](/en/insights/visual-explainable-ai-for-time-series-dissertation/).

### Primary References & Interactive Demos

- **DAVOTS Interactive Prototype:** [davots.time-series-xai.dbvis.de](https://davots.time-series-xai.dbvis.de/)
- **Visual Explanations & Counterfactual Reprojection Demo:** [visual-explanations.time-series-xai.dbvis.de](https://visual-explanations.time-series-xai.dbvis.de/)
- **Research Portal & Open-Source Code:** [time-series-xai.dbvis.de](https://time-series-xai.dbvis.de/)
- **Taxonomy Review:** Theissler, Spinnato, Schlegel & Guidotti (2022), *Explainable AI for Time Series Classification: A review, taxonomy and research directions*, IEEE Access.
- **Attribution Evaluation Foundation:** Schlegel, Arnout, El-Assady, Oelke & Keim (2019), *Towards A Rigorous Evaluation Of XAI Methods On Time Series*, IEEE/CVF ICCV Workshop.
