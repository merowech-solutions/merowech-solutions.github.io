---
title: Fundamental Rights Impact Assessments (FRIA) for High-Risk AI: From VIKING & DIN SPEC 91517 to Automated Workflows
subtitle: Lessons from trustworthy AI in law enforcement (VIKING), technical standardization (DIN SPEC 91517), and how ontology-driven workflows operationalize EU AI Act Article 27 assessments.
date: 2025-08-21
date_label: AUG 2025
read_time: 10 MIN READ
topic: AI GOVERNANCE × HIGH-RISK AI
tags: AI Governance, EU AI Act, FRIA, DIN SPEC 91517, Trustworthy AI
slug: fundamental-rights-impact-assessment-high-risk-ai
alt_slug: grundrechte-folgenabschaetzung-hochrisiko-ki
---

With the **European Union Artificial Intelligence Act (EU AI Act)** entering application, deployers of high-risk AI systems—spanning public authorities, law enforcement agencies, healthcare institutions, and critical infrastructure operators—face a mandatory governance checkpoint before go-live: the **Fundamental Rights Impact Assessment (FRIA)** under **Article 27**. Beyond formal legal documentation, a credible FRIA requires verifiable proof that an AI system is accurate, robust, fair, and explainable inside its real operational environment.

In my freelance work at Merowech Solutions, my perspective on **AI & Data Strategy** and **Explainable AI** builds directly on applied research in this space. Drawing on my invited technical talk at the August 21, 2025 online workshop [*Artificial Intelligence in Policing: Fundamental Rights Impact Assessment for High-Risk AI*](https://www.institut-fuer-menschenrechte.de/veranstaltungen/detail/kuenstliche-intelligenz-bei-der-polizei-grundrechte-folgenabschaetzung-fuer-hochrisiko-ki) hosted by the German Institute for Human Rights (supported by ENNHRI), my work in the BMBF project **VIKING** (*Vertrauenswürdige Künstliche Intelligenz für polizeiliche Anwendungen* — Trustworthy Artificial Intelligence for Police Applications), alongside technical standardization in **DIN SPEC 91517** and recent literature on automated FRIA tooling, I outline how organizations can turn abstract regulatory mandates into repeatable engineering workflows.

:::callout Event Context, Technical Standard & Open Literature
Based on the German Institute for Human Rights workshop ([*Künstliche Intelligenz bei der Polizei: Grundrechte-Folgenabschätzung für Hochrisiko-KI*, Aug 21, 2025](https://www.institut-fuer-menschenrechte.de/veranstaltungen/detail/kuenstliche-intelligenz-bei-der-polizei-grundrechte-folgenabschaetzung-fuer-hochrisiko-ki)), Udo Schlegel’s VIKING presentation at the [BMBF Sifo European Congress 2023](https://www.sifo.de/sifo/shareddocs/Downloads/ppts-EuropKongr-2023/Hr._Schlegel_VIKING.pdf?__blob=publicationFile&v=2), the standard [DIN SPEC 91517: Requirements for trustworthy AI methods in police applications](https://www.dinmedia.de/de/technische-regel/din-spec-91517/390603276), and FRIA ontology/workflow papers ([arXiv:2501.10391](https://arxiv.org/abs/2501.10391), [arXiv:2501.14756](https://arxiv.org/abs/2501.14756), [arXiv:2503.18994](https://arxiv.org/abs/2503.18994)).
:::

![Operationalizing EU AI Act Article 27 FRIA via standards, ontologies, and modular workflows](/assets/img/insights/fria/fria-implementation-blueprint.svg "Figure 1 — Architectural blueprint for operationalizing Fundamental Rights Impact Assessments (FRIA): technical standards such as DIN SPEC 91517, DPV-based machine-readable ontologies reusing GDPR DPIA artifacts, and modular gate workflows convert Article 27 duties into auditable engineering practice.")

## 1. The VIKING Framework: Uniting Ethics, Law, and Technology

High-stakes public-sector AI systems cannot be evaluated by software accuracy benchmarks alone, nor by detached legal memos written without inspecting the underlying model. The interdisciplinary **VIKING** research project tackled this gap directly for law enforcement—a domain where errors carry severe consequences for fundamental rights, due process, and public trust.

The overarching goal of VIKING was to construct a **holistic assessment framework** that evaluates candidate AI applications *prior to operational deployment* and produces actionable recommendations spanning three inseparable pillars:

- **Ethical Requirements:** Fairness, accountability, proportionality, non-discrimination, and preservation of human agency.
- **General & Technical Requirements:** Statistical accuracy, out-of-distribution robustness, uncertainty calibration, **Explainable AI (XAI)**, and traceable evidence trails.
- **Legal Requirements:** Statutory limits under police and constitutional law, fundamental rights safeguards, and **EU AI Act** compliance obligations.

![VIKING Holistic Framework architecture uniting requirement dimensions and police AI modalities into DIN SPEC 91517](/assets/img/insights/fria/viking-holistic-framework.svg "Figure 2 — Conceptual architecture of the VIKING Holistic Framework: ethical, technical, and legal requirements intersect across four high-stakes modalities (face detection, automated text evaluation, speech recognition, and object detection) to form concrete guidelines and feed into DIN SPEC 91517.")

Rather than staying abstract, VIKING grounded these dimensions in four concrete investigative AI modalities: **face detection and biometric identification**, **automated text evaluation** for large digital evidence corpora, **speech recognition**, and **object detection**. By translating cross-disciplinary findings into operational criteria, the consortium anchored its recommendations in **[DIN SPEC 91517](https://www.dinmedia.de/de/technische-regel/din-spec-91517/390603276)** (*Requirements for trustworthy AI methods in police applications*, published May 2025)—giving developers, procurement leads, and oversight bodies a shared technical reference for court-proof, traceable AI systems.

## 2. Why Real-World AI Impact Assessments Stall in Practice

Despite growing consensus on trustworthy AI principles, organizations implementing a **Fundamental Rights Impact Assessment** under Article 27 frequently hit three recurring operational bottlenecks:

| Practical Challenge | Operational Bottleneck | Engineering & Governance Remedy |
| --- | --- | --- |
| Rapidly shifting requirements | Evolving legal interpretations, harmonised standards, and model updates quickly invalidate static Word/PDF reports | Anchor assessments to baseline standards (`DIN SPEC 91517`) and modular gates that support delta re-evaluation |
| Ambiguous recommendations | High-level ethical guidance rarely specifies concrete accuracy bounds, subgroup tolerances, or verification checks | Pair governance criteria with quantitative Machine Learning tests (calibration, subgroup error bounds, XAI faithfulness) |
| Restricted cross-team exchange | In sensitive sectors such as policing or regulated finance, strict confidentiality limits sharing worked FRIA templates | Use standardized semantic schemas and abstracted workflow patterns to share reusable structure without exposing case data |

When impact assessments remain monolithic, free-text compliance questionnaires, engineering and legal teams end up speaking different languages—and assessments lag behind every model update.

## 3. Three Technical Levers to Operationalize FRIA

Research in trustworthy AI and regulatory engineering points to three complementary technical levers that bridge legal accountability and practical Machine Learning engineering:

1. **Technical standards as engineering guardrails:** Specifications such as **DIN SPEC 91517** act as concrete checkpoints. Instead of debating abstract terms like *“transparency”* on every project, teams evaluate defined criteria for data quality, human oversight interfaces, robustness stress-testing, and XAI documentation.
2. **Ontology-based, machine-readable models & GDPR DPIA reuse:** Most organizations deploying high-risk AI already maintain **Data Protection Impact Assessments (DPIAs)** under the GDPR covering processing purposes, data categories, and technical safeguards. Semantic web ontologies built on the W3C Data Privacy Vocabulary (DPV)—as proposed by *Rintamäki & Pandit* ([arXiv:2501.10391](https://arxiv.org/abs/2501.10391), [arXiv:2501.14756](https://arxiv.org/abs/2501.14756))—represent FRIA concepts in machine-readable form, pre-populating shared fields from existing DPIAs rather than duplicating compliance effort from scratch.
3. **Workflow automation via modular FRIA tools:** Splitting Article 27 obligations into structured sequential gates—along the lines of the **HH4AI** gate-based methodology (*Ceravolo et al.*, [arXiv:2503.18994](https://arxiv.org/abs/2503.18994))—turns an overwhelming compliance exercise into an auditable step-by-step workflow culminating in a simplified, traceable qualitative evaluation.

![Ontology-driven automated FRIA workflow reusing GDPR DPIA artifacts across four modular gates](/assets/img/insights/fria/automated-fria-workflow.svg "Figure 3 — Automated FRIA workflow combining ontology-based GDPR DPIA reuse with four modular assessment gates (system context, fundamental rights screening, impact severity, and technical/human safeguards) to produce a traceable qualitative evaluation and targeted delta updates.")

## 4. Turning Governance into Actionable Engineering Practice

In my consulting practice, I treat AI governance not as paperwork bolted onto a finished model, but as a structured feedback loop between **strategy, legal risk bounds, and empirical Machine Learning diagnostics**. When a FRIA flags a potential bias risk, opacity barrier, or human-oversight blind spot, resolution happens inside the modeling and validation stack:

- **Measurable technical evidence for Gate 3 & Gate 4:** Empirical checks from my XAI and robustness toolkit—whether comparing [post-hoc explanations against interpretable-by-design models](/en/insights/post-hoc-vs-interpretable-by-design-time-series-xai/) or auditing sequential classifiers via [perturbation faithfulness and counterfactuals](/en/insights/visual-explainable-ai-for-time-series-dissertation/)—provide the concrete verification artifacts that Article 27 assessments demand.
- **Standards-aligned model audits:** I map your existing GDPR DPIA documentation, ML evaluation pipelines, and monitoring controls against **DIN SPEC 91517** and EU AI Act obligations so engineering and compliance teams work from a single source of truth.
- **Operator-ready human oversight:** I design domain-specific diagnostic views and clear escalation thresholds so human reviewers retain genuine control—not rubber-stamping opaque risk scores.

### Primary References & Further Reading

- **Workshop (German Institute for Human Rights, Aug 21, 2025):** [Künstliche Intelligenz bei der Polizei: Grundrechte-Folgenabschätzung für Hochrisiko-KI](https://www.institut-fuer-menschenrechte.de/veranstaltungen/detail/kuenstliche-intelligenz-bei-der-polizei-grundrechte-folgenabschaetzung-fuer-hochrisiko-ki)
- **VIKING Project Presentation (BMBF Sifo European Congress 2023):** [Udo Schlegel — Vertrauenswürdige KI für polizeiliche Anwendungen (PDF)](https://www.sifo.de/sifo/shareddocs/Downloads/ppts-EuropKongr-2023/Hr._Schlegel_VIKING.pdf?__blob=publicationFile&v=2)
- **Technical Standard (DIN Media, May 2025):** [DIN SPEC 91517 — Requirements for trustworthy AI methods in police applications](https://www.dinmedia.de/de/technische-regel/din-spec-91517/390603276)
- **FRIA Ontology (Rintamäki & Pandit, 2025):** [Developing an Ontology for AI Act Fundamental Rights Impact Assessments (arXiv:2501.10391)](https://arxiv.org/abs/2501.10391)
- **Automated FRIA & DPIA Reuse (Rintamäki & Pandit, 2025):** [Towards An Automated AI Act FRIA Tool That Can Reuse GDPR’s DPIA (arXiv:2501.14756)](https://arxiv.org/abs/2501.14756)
- **Gate-Based Assessment Methodology (Ceravolo et al., 2025):** [HH4AI: A methodological Framework for AI Human Rights impact assessment under the EU AI Act (arXiv:2503.18994)](https://arxiv.org/abs/2503.18994)
