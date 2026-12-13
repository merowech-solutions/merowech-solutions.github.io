---
title: Visual Explainable AI for Time Series: Attributions, Counterfactuals, and Model Trust
subtitle: How our founder Udo Schlegel’s doctoral dissertation at the University of Konstanz shapes how we audit, debug, and explain machine learning models in practice.
date: 2026-11-17
date_label: RESEARCH FOUNDATION
read_time: 11 MIN READ
topic: EXPLAINABLE AI × MACHINE LEARNING
tags: Explainable AI, Machine Learning, Data Science, Time Series
slug: visual-explainable-ai-for-time-series-dissertation
alt_slug: visual-explainable-ai-fuer-zeitreihen-dissertation
---

At Merowech Solutions, our approach to **Machine Learning**, **Data Science**, and **Explainable AI (XAI)** rests directly on peer-reviewed research. A cornerstone of that foundation is our founder Udo Schlegel’s doctoral dissertation in Computer Science at the University of Konstanz (Data Analysis and Visualization Group — DBVIS): ***Visual Explainable AI for Time Series Classification: The potential of attributions and counterfactuals***.

Deep neural networks and modern ensemble architectures achieve state-of-the-art accuracy on sequential and operational data—from industrial sensor telemetry and energy load profiles to medical diagnostics. Yet their internal decision logic remains largely opaque, limiting trust in high-stakes environments. Below, we walk through the core scientific contributions of the dissertation, illustrate each methodology with concrete diagnostic examples, and show how we translate these ideas into production Machine Learning consulting (for a complementary hands-on benchmark on industrial sensor waves, see our empirical study comparing [post-hoc explanations and interpretable-by-design models](/en/insights/post-hoc-vs-interpretable-by-design-time-series-xai/)).

:::callout Open-Access Dissertation, Interactive Portal & Code
Explore the full open-access thesis on [KOPS (University of Konstanz)](https://kops.uni-konstanz.de/entities/publication/4e108aaf-2cf9-4cfb-bc98-2730b512880b/full), browse interactive visual demonstrations at [time-series-xai.dbvis.de](https://time-series-xai.dbvis.de/), and inspect the accompanying PyTorch and visual analytics repositories at [github.com/visual-xai-for-time-series](https://github.com/visual-xai-for-time-series).
:::

![End-to-end Visual XAI Loop for Time Series Classification](/assets/img/insights/dissertation/dissertation-pipeline-overview.svg "Figure 1 — The Visual XAI diagnostic loop developed across the dissertation: sequential signals and black-box predictions are audited through complementary attributions (“Why?”) and counterfactuals (“What-If?”), verified quantitatively via perturbation faithfulness and stability (ASI), and explored interactively from global cohort structure down to single cycles.")

## 1. Why Classical XAI Falls Short on Sequential Data

Most widely adopted post-hoc explanation techniques—such as saliency maps, Integrated Gradients, LIME, or SHAP—were originally designed for static images, text tokens, or independent tabular features. In computer vision, highlighting an object boundary immediately tells a human reviewer whether the classifier focused on a wheel or the sky. Continuous temporal telemetry behaves fundamentally differently:

- **Autocorrelation and phase shifts:** Neighboring timestamps are strongly coupled, and the same physical event may occur slightly earlier or later across recordings. Highlighting isolated single time points ignores slopes, frequency content, and multi-channel phase transitions.
- **Cognitive overload in raw heatmaps:** Coloring thousands of consecutive timestamps on a multi-sensor waveform quickly creates noisy ribbons of color instead of crisp, actionable engineering insights.
- **Taxonomy of temporal explanations:** To bring conceptual rigor to this landscape, the dissertation builds upon a systematic taxonomy (Theissler, Spinnato, Schlegel & Guidotti, *IEEE Access* 2022) organizing time-series XAI into **time-point**, **subsequence**, and **instance-based** explanation levels.

![Taxonomy of time-series explanation paradigms across time-point, subsequence, and instance levels](/assets/img/insights/forda/taxonomy-explanation-types.png "Figure 2 — Conceptual taxonomy of explainable time-series classification (adapted from Theissler, Spinnato, Schlegel & Guidotti, IEEE Access 2022): explanations operate at the level of individual time points, contiguous subsequences, or full reference instances.")

In applied consulting, choosing the right level of this taxonomy directly determines whether domain teams can act on an explanation:

- **Time-point explanations** pinpoint sharp instantaneous triggers—for example, highlighting single-sample voltage spikes on a `500`-step power-quality trace or momentary arrhythmias in an ECG lead.
- **Subsequence explanations** group relevance into physically meaningful shapes—such as a contiguous `40`-step QRS complex, a valve-closure pressure ramp, or a bearing resonance burst—mirroring how plant engineers read oscillograms.
- **Instance-based explanations** compare an entire recording against representative **prototypes** or contrastive **counterfactual sequences**, answering *“Which known historical operating cycle looks most like this fault, or how would this trace look if healthy?”*

## 2. Benchmarking Attribution Faithfulness and Stability

An attribution curve that looks smooth and plausible on a dashboard is not automatically faithful to what a neural network actually computes inside its hidden layers. A central pillar of the dissertation is rigorous **perturbation-based verification** tailored specifically to sequential structure, paired with robustness measures such as the **Attribution Stability Indicator (ASI)**.

![Perturbation faithfulness curves and Attribution Stability Indicator comparison](/assets/img/insights/dissertation/perturbation-and-asi.svg "Figure 3 — Quantitative verification gates for temporal attributions: (A) Perturbation faithfulness checks whether masking top-attributed intervals with realistic baselines degrades model confidence sharply compared to random masking; (B) Attribution Stability Indicator (ASI) checks whether importance peaks stay locked on the same physical motif under minor signal jitter.")

A critical lesson from this line of research is that **perturbation baseline choice matters enormously**. Replacing high-importance steps naively with exact zeros injects artificial step edges into a continuous sensor wave—an out-of-distribution discontinuity that convolutional or residual networks often misread as a new defect. Comparing structured baselines such as **local mean**, **linear interpolation**, **inverse/negation**, and **subsequence swap** isolates genuine feature reliance from synthetic distortion.

At the same time, **ASI** prevents teams from trusting brittle explanations. By injecting small, domain-plausible jitter (`x + ε₁`, `x + ε₂`) that leaves the classifier’s decision intact, ASI quantifies whether an attribution method still highlights the exact same temporal motif or scatters across unrelated timestamps due to noisy gradients:

| Dimension | Core Research Question | Practical Consulting Takeaway |
| --- | --- | --- |
| Perturbation Faithfulness | Does replacing high-relevance time points or subsequences with realistic baselines degrade confidence as predicted? | Prevents teams from trusting unverified post-hoc heatmaps |
| Attribution Stability (ASI) | Do explanations remain consistent under minor, domain-plausible perturbations? | Separates genuine learned motifs from noisy gradient artifacts |
| Visual Encoding | How should attributions be rendered across single series and large cohorts? | Dense pixel views and enhanced line encodings prevent misinterpretation |

In our client audits at Merowech Solutions, this verification-first mindset applies across **both tabular Machine Learning and temporal models**: we never deploy an explanation interface without quantitatively measuring faithfulness and stability first.

## 3. Combining Attributions ("Why?") with Counterfactuals ("What-If?")

Attributions highlight *where* a model concentrates—identifying which timestamps or waveform intervals contributed most to a classification. Yet engineers, clinicians, and quality leads equally need contrastive proof: ***What minimal, physically plausible change in the signal would flip the model’s decision to another class?***

![Paired attribution and counterfactual comparison showing domain-aligned validation versus a Clever-Hans shortcut](/assets/img/insights/dissertation/attribution-plus-counterfactual.svg "Figure 4 — Combining attributions and counterfactuals to audit an anomaly detector predicting p(Anomaly) = 0.94: in Case A, both explanations converge on the real defect (t = 175–245); in Case B, flattening a minor start-of-recording calibration step (t = 5–40) flips the decision while leaving the true fault untouched, exposing a Clever-Hans shortcut.")

Consider a concrete anomaly-detection example from Figure 4, where a deep classifier predicts **Anomaly (`p = 0.94`)** on a `300`-step vibration trace containing a clear physical defect between `t = 175` and `t = 245`:

1. **Case A — Domain-aligned decision:** The attribution band highlights `t = 175–245`, and the minimal counterfactual `x′` smoothly suppresses only that abnormal oscillation—lowering `p(Anomaly)` from `0.94` to `0.42` (*Normal*). Both views agree on the physical fault and even quantify the amplitude tolerance that separates healthy operation from an alarm.
2. **Case B — *Clever-Hans* shortcut uncovered:** Visually, the signal contains the same defect at `t = 175–245` plus a minor sensor calibration step at recording start (`t = 5–40`). Here, attributions concentrate on `t = 5–40`, and a counterfactual that merely flattens those opening steps flips the class to *Normal* (`p = 0.39`) while leaving the actual fault untouched. An accuracy metric alone would never have caught that the classifier learned a preprocessing artifact instead of machine physics.

To ensure generated counterfactuals remain useful outside toy benchmarks, the dissertation formalizes four design criteria that guide our implementation work:

- **Validity:** The edited trace `x′` reliably crosses the classifier’s decision boundary to the target class.
- **Proximity & Sparsity:** Modifications remain minimal in amplitude and localized to a compact temporal window rather than rewriting the entire sequence.
- **Plausibility:** Edited curves stay smooth and realistic relative to physical signal dynamics and in-distribution neighbors.
- **Actionability:** Domain specialists can interpret the counterfactual shift against real engineering or clinical tolerances.

Modular algorithms and evaluation suites from this work are openly maintained in [counterfactual-explanations-for-time-series](https://github.com/visual-xai-for-time-series/counterfactual-explanations-for-time-series) and [visual-explanations-on-time-series](https://github.com/visual-xai-for-time-series/visual-explanations-on-time-series).

## 4. From Local Inspection to Global Visual Analytics

Inspecting one prediction at a time quickly breaks down when auditing thousands of operating cycles or medical recordings. A rare shortcut affecting 3% of production batches is nearly impossible to discover by scrolling through individual line charts. By linking **global 2D projections** with **dense pixel attribution matrices** ([dense-time-series-attributions](https://github.com/visual-xai-for-time-series/dense-time-series-attributions)) and local sample views, the dissertation closes the loop between dataset scale and local precision.

![Coordinated local-to-global visual analytics linking 2D attribution projection, dense pixel matrix, and local cycle drill-down](/assets/img/insights/dissertation/local-to-global-visual-analytics.svg "Figure 5 — Local-to-global visual analytics workflow across 1,200 test cycles: (1) projecting attribution vectors into 2D surfaces an unexpected error pocket (n = 38); (2) rendering those 38 cycles as a dense pixel matrix reveals a consistent vertical terracotta band at t = 15–45; (3) drilling into Cycle #14 confirms a shared shift warm-up spike.")

In practice, this coordinated workflow lets analysts diagnose systemic issues in three focused steps:

1. **Spot cohort strategies globally:** Projecting `1,200` attribution profiles into a 2D map groups recordings by *how* the model classified them—separating standard normal and known-fault strategies from an isolated **error pocket (`n = 38`)**.
2. **Expose shared patterns via Dense Pixel views:** Plotting every cycle in that `38`-record pocket as a single pixel row collapses `11,400` timestamps into one glanceable matrix. A crisp vertical terracotta stripe at `t = 15–45` reveals immediately that all `38` errors share the exact same temporal focus.
3. **Verify root causes locally:** Selecting a representative trace such as **Cycle #14** pairs its raw attribution band with a counterfactual trace, confirming a shift warm-up calibration spike that can be trimmed or normalized before retraining.

## 5. How This Research Powers Our Work at Merowech Solutions

While sequential classification served as the demanding scientific testbed of the dissertation, its underlying principles—**quantitative XAI verification, contrastive counterfactual auditing, and local-to-global visual diagnostics**—translate directly across our **Data Science**, **Machine Learning**, and **Explainable AI** engagements:

- **Predictive maintenance & acoustic/vibration diagnostics:** Verifying deep and shapelet-based sensor classifiers against perturbation and ASI checks so engineering teams can trace alarms to genuine mechanical wear rather than sensor drift or fixture resonance.
- **Energy load, demand & tabular operational ML:** Auditing boosted trees and temporal neural forecasters with paired feature attributions and realistic *what-if* counterfactuals to detect seasonal data leakage and calibrate operating thresholds.
- **Regulated decision systems & EU AI Act readiness:** Building human-centered visual diagnostic tools and documented model-audit trails that bridge technical validation with compliance and domain-expert oversight.

### Primary References & Open Resources

- **Doctoral Dissertation (KOPS, University of Konstanz):** [Visual Explainable AI for Time Series Classification: The potential of attributions and counterfactuals](https://kops.uni-konstanz.de/entities/publication/4e108aaf-2cf9-4cfb-bc98-2730b512880b/full)
- **Research Portal & Interactive Demos:** [time-series-xai.dbvis.de](https://time-series-xai.dbvis.de/)
- **Open-Source GitHub Organization:** [github.com/visual-xai-for-time-series](https://github.com/visual-xai-for-time-series)
- **Companion Empirical Study (Merowech Solutions):** [Post-Hoc Explanations vs. Interpretable Models by Design on Time Series](/en/insights/post-hoc-vs-interpretable-by-design-time-series-xai/)
