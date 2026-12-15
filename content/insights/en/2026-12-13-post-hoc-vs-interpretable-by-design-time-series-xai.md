---
title: Post-Hoc Explanations vs. Interpretable Models by Design on Time Series
subtitle: An empirical comparison on the industrial FordA engine-noise benchmark—examining attribution disagreement, counterfactual limits, perturbation checks, concept bottlenecks (CBMs), and the accuracy–interpretability trade-off.
date: 2026-12-13
date_label: DEC 2026
read_time: 11 MIN READ
topic: EXPLAINABLE AI × TIME SERIES
tags: Explainable AI, Machine Learning, Data Science, Time Series
slug: post-hoc-vs-interpretable-by-design-time-series-xai
alt_slug: post-hoc-vs-interpretable-by-design-zeitreihen-xai
---

Deep neural networks achieve strong predictive accuracy on industrial, medical, and operational time series—yet the raw signal hides *why* a model fires. When teams need to trust or audit a classifier, two fundamentally different routes exist: **explaining a trained black-box model afterwards (post-hoc XAI)**, or **constraining the model architecture so its reasoning is transparent by construction (interpretable by design)**.

![Conceptual comparison of post-hoc explanation versus interpretable by design](/assets/img/insights/forda/two-routes-posthoc-vs-bydesign.png "Figure 1: Two architectural routes to explainability—post-hoc methods approximate a trained black box after the fact, whereas interpretable-by-design models expose their reasoning directly alongside the prediction.")

In this technical briefing, I walk through a controlled empirical comparison across both routes using **FordA**, a real-world industrial engine-noise classification benchmark from the UCR Time Series Archive, and show how **domain concepts and Concept Bottleneck Models (CBMs)** bridge raw waveforms and human reasoning.

:::callout Core Takeaway: Choose by Stakes
Audit existing black-box models post-hoc—and always test whether those explanations are faithful. Where operational, safety, or regulatory stakes are high, invest in models designed to be interpretable from the ground up, including concept bottlenecks grounded in domain knowledge.
:::

## 1. Why Time Series Make XAI Harder — and the FordA Benchmark

Unlike natural images or text, raw time-series oscillations rarely carry obvious semantic meaning for human readers. A predictive signal can sit at isolated timestamps, span multi-step shapes, emerge across correlated channels, or reside purely in the **frequency spectrum**. Moreover, most popular XAI techniques were originally created for computer vision and NLP, requiring rigorous verification before being trusted on temporal data.

### Inside the FordA Industrial Engine-Noise Dataset

To ground this comparison without synthetic toy assumptions, I evaluate every method on **FordA**, a classic industrial diagnostic benchmark originally introduced for the **IEEE World Congress on Computational Intelligence (WCCI 2008)** Ford Classification Challenge and curated in the **UCR Time Series Classification Archive** (Dau et al., 2019):

- **Industrial objective:** Each recording captures acoustic/vibration measurements of an automotive engine subsystem under typical operating conditions with minimal background noise (in contrast to its companion dataset *FordB*, whose test set introduces noisy operating conditions). The binary classification task is to determine whether a specific diagnostic symptom is present.
- **Signal structure:** Every instance is a univariate sequence of **`T = 500`** consecutive, equally spaced measurements that are z-normalized to zero mean and unit variance.
- **Train/test split & class balance:** The dataset comprises **`3,601` training recordings** (`1,846` Class 1 ≈ `51.3%`; `1,755` Class 2 ≈ `48.7%`) and **`1,320` balanced test recordings** (with a ~`52%` majority-class share, which explains the `52%` collapse baseline observed later under heavy perturbation). Because the archive encodes the two diagnostic states as `-1` and `1` without documenting which numeric sign denotes "symptom present", I refer to them neutrally as **Class 1** and **Class 2**.
- **Why FordA is an honest XAI stress test:** Visually, recordings from Class 1 and Class 2 look virtually indistinguishable to human experts. Because the waves are not phase-aligned across recordings, a linear logistic regression on raw time steps scores only **`49%`** (chance level). Instead, the **average power spectrum** reveals where the true signal resides: a slightly shifted dominant spectral peak near **`~0.04` cycles per step** alongside distinct secondary harmonic energy across **`0.05–0.11` cycles per step**—making FordA a demanding testbed for point-wise time-domain XAI.

![FordA example recordings and average frequency spectrum](/assets/img/insights/forda/forda-signal-spectrum.png "Figure 2: Raw FordA engine-noise recordings (left) appear visually indistinguishable across classes, while the average power spectrum (right) reveals systematic differences in frequency content near 0.04 and 0.05–0.11 cycles per step.")

## 2. Two Orthogonal Dimensions: Explanation Type and Route

Following the taxonomy in *Explainable AI for Time Series Classification* (Theissler et al., 2022), temporal explanations operate at the level of **time points** (attributions, attention, multivariate channel maps), **subsequences** (SAX patterns, shapelets, subsequence prototypes), or **whole instances** (feature summaries, prototypes, counterfactuals). Beyond raw signal coordinates, explanations can also operate at the level of **human-defined domain concepts**—bridging low-level waveforms and engineering semantics.

![Taxonomy of time-series explanation types: time points, subsequences, and instances](/assets/img/insights/forda/taxonomy-explanation-types.png "Figure 3: Conceptual overview of explanation types for time series—targeting individual time points, contiguous subsequences, or whole instances (Theissler et al., 2022).")

Crucially, the explanation *type* (what is shown) is independent of the *route* (how faithfully it reflects the model):

| Explanation Type | Post-Hoc Route (Explain After Training) | Interpretable by Design (Built-In Reasoning) |
| --- | --- | --- |
| Time points | Integrated Gradients | Rare / open research |
| Subsequences | TS-MULE on time segments | Shapelet rules |
| Instances | Native Guide counterfactuals | ProSeNet prototypes |
| Concepts | TCAV & post-hoc concept probing | Concept Bottleneck Models (CBMs) |

## 3. Post-Hoc Explanations on a 1D CNN

To benchmark post-hoc XAI, I train a 3-layer 1D convolutional neural network (CNN) on FordA. The explained model reaches **86% test accuracy** (`83–87%`, mean `85%` across three training runs).

### Attribution Disagreement on the Same Prediction

When explaining a single confident test prediction (`Class 1`, `p = 1.00`) using three standard post-hoc methods—**Saliency** (`|gradient|`), **Integrated Gradients**, and **Occlusion** (25-step sliding window)—the resulting maps disagree sharply:

- **Saliency** highlights nearly every oscillation across the entire recording.
- **Integrated Gradients** isolates sparse individual time steps scattered across the sequence.
- **Occlusion** concentrates relevance into broader windows near the beginning and around step `200`.

![Comparison of Saliency, Integrated Gradients, and Occlusion on a FordA CNN prediction](/assets/img/insights/forda/forda-three-attributions.png "Figure 4: Three post-hoc attribution methods explaining the exact same 1D CNN prediction (Class 1, p = 1.00) highlight incompatible regions of the oscillation.")

### Counterfactual Limits on Frequency-Driven Signals

What about instance-based *what-if* explanations? Using a **Native Guide**-style counterfactual—replacing the highest-relevance Integrated Gradients window with the nearest Class 2 training recording until the CNN flips its prediction—the network requires replacing **`381` of `500` time steps** just to cross the boundary to `p(class 2) = 0.52`.

Across `100` confidently classified Class 1 test recordings, the median counterfactual swaps **`381` steps** (middle half `300–450`, full range `141–500`). For a spectral classification problem, overwriting three-quarters of the recording provides no actionable diagnostic guidance.

![Native Guide counterfactual on FordA replacing 381 of 500 time steps](/assets/img/insights/forda/forda-counterfactual.png "Figure 5: A Native-Guide-style counterfactual must overwrite 381 of 500 steps to push the 1D CNN marginally across the decision threshold (p = 0.52).")

### Perturbation Faithfulness — and Model Fragility

Because visual attribution maps can mislead, I benchmark faithfulness quantitatively across all `1,320` test recordings (Schlegel et al., 2019): time steps are ranked by relevance, the top `k%` are set to zero, and test accuracy is measured against a **random-removal baseline**.

- At just **`1%` removed** (`5` time steps), accuracy drops from **`86%` to `69%`** under **Integrated Gradients**, compared with `84%` for random removal, `83%` for **Occlusion**, and `86%` for **Saliency**.
- Thus, only Integrated Gradients identifies time steps the CNN actually relies on, whereas Saliency and Occlusion select points that matter less than random masking (aligning with Ismail et al., 2020).
- **Important fragility caveat:** Above roughly `10%` of steps removed, *every* method—including random masking and local-mean replacement—collapses the CNN into predicting a single majority class (`52%` accuracy). As Baer et al. (2025) note, perturbation curves on fragile networks quickly reflect class-collapse artifacts rather than attribution quality.

![Perturbation faithfulness curve comparing Integrated Gradients, Occlusion, Saliency, and Random removal on FordA](/assets/img/insights/forda/forda-perturbation-faithfulness.png "Figure 6: Perturbation evaluation across 1,320 FordA test series. At 1–5% removal, only Integrated Gradients degrades accuracy faster than random masking.")

In practice, this post-hoc toolbox—spanning gradient methods (**Integrated Gradients**), perturbation checks (**Occlusion**), segmented surrogates (**TS-MULE**), counterfactuals (**Native Guide**), and **post-hoc concept probing** such as **TCAV** (Testing with Concept Activation Vectors, Kim et al., 2018) to test whether latent representations align with domain concepts—works on any trained model while preserving peak accuracy. Yet as Cynthia Rudin (2019) argues, a post-hoc explainer only approximates the black box; it is never the decision mechanism itself.

## 4. Interpretable Models by Design

In an interpretable-by-design architecture, the explanation *is* the model. On time-series data, core design mechanisms allow domain experts to inspect decisions directly: **Shapelet distance** (matching learned discriminative subsequences), **Learned prototypes** (comparing an input against representative full sequences as in **ProSeNet**), **Additive trend + season decomposition** (splitting forecasts into explicit structural blocks as in **N-BEATS**, alongside variable-selection architectures such as the **Temporal Fusion Transformer**), and **Concept Bottleneck Models (CBMs)**.

![Conceptual illustration of interpretable-by-design time-series models: shapelet distance, learned prototype, and trend plus season blocks](/assets/img/insights/forda/bydesign-concepts.png "Figure 7: Three structural interpretable-by-design paradigms for time series—matching a localized shapelet (left), comparing against a learned prototype sequence (center), or decomposing the signal into additive trend and seasonal components (right).")

To measure the concrete accuracy–interpretability trade-off of a minimal pattern-based rule on FordA, I evaluate a single **100-step shapelet rule** (Ye & Keogh, 2009—selected from roughly `2,000` candidates of lengths `25`, `50`, and `100` across `30` training recordings and scored on `300`):

> If the z-normalized Euclidean distance to the learned 100-step shapelet is below `0.68`, predict **Class 2**; otherwise predict **Class 1**.

![Single 100-step shapelet decision rule vs. 1-nearest neighbour on FordA](/assets/img/insights/forda/forda-shapelet-vs-nn.png "Figure 8: A single transparent 100-step shapelet rule reaches 78% test accuracy (top), compared with 67% for 1-nearest neighbour (bottom) and 86% for the 1D CNN.")

- **1D CNN (black box):** `86%` test accuracy (`85%` mean across three runs)
- **Single Shapelet Rule (by design):** `78%` test accuracy — an **8-percentage-point trade-off**
- **1-Nearest Neighbour:** `67%` test accuracy (matching series loosely on FordA)
- **Logistic Regression on raw values:** `49%` test accuracy (chance level)

Closing that 8-point gap without sacrificing transparency requires domain-informed engineering—for frequency-dominated tasks like FordA, designing **interpretable spectral features** or **concept bottlenecks** is the natural next step. I also caution teams against assuming every built-in neural component explains itself: as Jain & Wallace (2019) demonstrate, raw attention weights still require faithfulness validation.

### Concept Bottleneck Models (CBMs) and Domain Concepts

Rather than forcing experts to interpret `500` individual oscillations, **Concept Bottleneck Models (CBMs)** (Koh et al., 2020) factor prediction into an explicit two-stage `x -> c -> y` pipeline: a first stage maps the raw time-series input `x` onto a compact set of **human-defined, understandable concepts** `c`, and a second, transparent predictor (such as a sparse linear layer or shallow decision tree) computes the final decision `y` *solely* from those concept scores.

On industrial or sensor tasks like FordA, meaningful bottleneck concepts move explanations from raw timestamps into engineering language—such as **dominant spectral peak shift** (near `~0.04` cycles per step), **secondary harmonic band energy** (`0.05–0.11` cycles per step), **amplitude envelope stability**, **baseline drift**, or **transient impulse counts**.

CBMs introduce two decisive operational advantages alongside two engineering caveats I audit carefully:

- **Test-time concept interventions:** Because the intermediate layer `c` has real domain semantics, an engineer or clinician can inspect a predicted concept value, correct a misidentified concept at inference time, and immediately observe how the downstream decision `y` updates—turning explainability into interactive model steering.
- **Concept supervision & extractors:** Standard CBMs require concept labels during training (or reliable, domain-verified signal extractors—e.g., spectral descriptors or unsupervised concept discovery paired with human validation).
- **Guard against concept leakage:** As Mahinpei et al. (2021) show, continuous soft concept activations can inadvertently encode extra information beyond the named concepts—smuggling raw-signal shortcuts past the bottleneck unless constrained, binarized, or audited for leakage.

## 5. Choosing by Stakes: Post-Hoc vs. By Design

| Criterion | Post-Hoc Explanations | Interpretable by Design |
| --- | --- | --- |
| Faithfulness | Approximate | Faithful by construction |
| Accuracy | State-of-the-art preserved | May trade off without domain feature/concept design |
| Flexibility | Works on any trained model | Model-specific architecture |
| Evaluation | Perturbation checks (no ground truth) | Inspect & intervene on the model directly |
| Best suited for | Auditing existing black-box models | High-stakes operational & regulated decisions |

In my freelance consulting practice at Merowech Solutions, I translate these empirical findings into three practical guidelines:

1. **Audit existing models post-hoc with quantitative verification:** Never rely on a single heatmap or unvalidated saliency plot—pair Integrated Gradients, TS-MULE, TCAV concept probing, or counterfactuals with perturbation checks and shortcut audits.
2. **Invest in interpretable-by-design models where decisions carry risk:** Combine domain-meaningful representations—such as **Concept Bottleneck Models (CBMs)**, spectral concepts, trend/seasonal blocks, or prototype features—with transparent decision rules.
3. **Move toward verified hybrids:** Pair concept-bottleneck, prototype, or decomposition architectures with post-hoc leakage/sanity checks, ground-truth benchmarks, and visual evaluations with domain experts.

### Selected References & Further Reading

- **Visual XAI Demos & Research Portal:** [time-series-xai.dbvis.de](https://time-series-xai.dbvis.de/)
- **Taxonomy:** A. Theissler, F. Spinnato, U. Schlegel, R. Guidotti — *Explainable AI for Time Series Classification: A Review, Taxonomy and Research Directions*, IEEE Access, 2022.
- **Perturbation Evaluation:** U. Schlegel, H. Arnout, M. El-Assady, D. Oelke, D. A. Keim — *Towards a Rigorous Evaluation of XAI Methods on Time Series*, ICCV Workshop, 2019.
- **Time-Series Surrogates:** U. Schlegel, D. L. Vo, D. A. Keim, D. Seebacher — *TS-MULE: Local Interpretable Model-Agnostic Explanations for Time Series Forecast Models*, AIMLAI @ ECML PKDD, 2021.
- **Concepts & CBMs:** B. Kim et al. (ICML 2018, *TCAV*); P. W. Koh et al. (ICML 2020, *Concept Bottleneck Models*); A. Mahinpei et al. (2021, *Promises and Pitfalls of Black-Box Concept Learning Models*).
- **Additional Cited Works:** Ye & Keogh (KDD 2009, Shapelets); Simonyan et al. (ICLRW 2014, Saliency); Zeiler & Fergus (ECCV 2014, Occlusion); Sundararajan et al. (ICML 2017, Integrated Gradients); Ming et al. (KDD 2019, ProSeNet); Rudin (Nature Machine Intelligence 2019); Jain & Wallace (NAACL 2019); Dau et al. (JAS 2019, UCR Archive); Oreshkin et al. (ICLR 2020, N-BEATS); Ismail et al. (NeurIPS 2020); Lim et al. (IJF 2021, TFT); Delaney et al. (ICCBR 2021, Native Guide); Baer, Isel Grau, Zhang & Van Gorp (xAI 2025).
