---
title: Grundrechte-Folgenabschätzung (FRIA) für Hochrisiko-KI: Von VIKING & DIN SPEC 91517 zu automatisierten Workflows
subtitle: Erkenntnisse aus dem Forschungsprojekt VIKING für polizeiliche KI, der technischen Normung (DIN SPEC 91517) und wie ontologiebasierte Workflows Artikel 27 des EU AI Act praxistauglich machen.
date: 2025-08-21
date_label: AUG 2025
read_time: 10 MIN LESEZEIT
topic: KI-GOVERNANCE × HOCHRISIKO-KI
tags: KI-Governance, EU AI Act, FRIA, DIN SPEC 91517, Vertrauenswürdige KI
slug: grundrechte-folgenabschaetzung-hochrisiko-ki
alt_slug: fundamental-rights-impact-assessment-high-risk-ai
---

Mit der schrittweisen Anwendung der **EU-KI-Verordnung (EU AI Act)** stehen Betreiber von Hochrisiko-KI-Systemen – insbesondere Behörden, Sicherheitsorgane, das Gesundheitswesen sowie regulierte Unternehmen – vor einer verbindlichen Prüfpflicht vor dem Produktivstart: der **Grundrechte-Folgenabschätzung (Fundamental Rights Impact Assessment, FRIA)** gemäß **Artikel 27**. Über reine Pflichtdokumentation hinaus verlangt eine belastbare FRIA nachvollziehbare Belege dafür, dass ein KI-System im konkreten Einsatzkontext genau, robust, fair und erklärbar arbeitet.

In meiner freiberuflichen Beratungspraxis bei Merowech Solutions stütze ich mich in **KI- & Datenstrategie** sowie **Explainable AI** unmittelbar auf angewandte Forschung in diesem Feld. Ausgehend von meinem Fachimpuls beim Online-Workshop [*Künstliche Intelligenz bei der Polizei: Grundrechte-Folgenabschätzung für Hochrisiko-KI*](https://www.institut-fuer-menschenrechte.de/veranstaltungen/detail/kuenstliche-intelligenz-bei-der-polizei-grundrechte-folgenabschaetzung-fuer-hochrisiko-ki) des Deutschen Instituts für Menschenrechte (unterstützt durch ENNHRI) am 21. August 2025, meinen Beiträgen im BMBF-Verbundprojekt **VIKING** (*Vertrauenswürdige Künstliche Intelligenz für polizeiliche Anwendungen*), der daraus entstandenen **DIN SPEC 91517** sowie aktueller Forschung zu automatisierten FRIA-Werkzeugen zeige ich, wie Organisationen regulatorische Anforderungen in wiederholbare Engineering-Prozesse überführen.

:::callout Veranstaltungskontext, Technischer Standard & Weiterführende Arbeiten
Grundlage ist der Workshop des Deutschen Instituts für Menschenrechte ([*Künstliche Intelligenz bei der Polizei: Grundrechte-Folgenabschätzung für Hochrisiko-KI*, 21. August 2025](https://www.institut-fuer-menschenrechte.de/veranstaltungen/detail/kuenstliche-intelligenz-bei-der-polizei-grundrechte-folgenabschaetzung-fuer-hochrisiko-ki)), ergänzt um den Vortrag von Udo Schlegel zum Projekt VIKING beim [BMBF-Symposium Europäischer Polizeikongress 2023 (Sifo PDF)](https://www.sifo.de/sifo/shareddocs/Downloads/ppts-EuropKongr-2023/Hr._Schlegel_VIKING.pdf?__blob=publicationFile&v=2), den Standard [DIN SPEC 91517](https://www.dinmedia.de/de/technische-regel/din-spec-91517/390603276) sowie aktuelle Arbeiten zu FRIA-Ontologien und Workflows ([arXiv:2501.10391](https://arxiv.org/abs/2501.10391), [arXiv:2501.14756](https://arxiv.org/abs/2501.14756), [arXiv:2503.18994](https://arxiv.org/abs/2503.18994)).
:::

![Umsetzungsarchitektur für Grundrechte-Folgenabschätzungen nach EU AI Act Artikel 27 über Standards, Ontologien und modulare Workflows](/assets/img/insights/fria/fria-implementation-blueprint.svg "Abbildung 1 — Architektur zur praktischen Umsetzung von Grundrechte-Folgenabschätzungen (FRIA): Technische Standards wie die DIN SPEC 91517, maschinenlesbare DPV-Ontologien mit Wiederverwendung von DSGVO-Datenschutz-Folgenabschätzungen (DSFA) sowie modulare Workflow-Gates überführen Artikel 27 in prüffähige Engineering-Praxis.")

## 1. Das VIKING-Framework: Ethik, Recht und Technik verbinden

Hochrisiko-KI im öffentlichen Raum lässt sich weder durch isolierte Modell-Benchmarks noch durch abstrakte Rechtsgutachten ohne Einblick in das konkrete Verfahren absichern. Das interdisziplinäre Forschungsprojekt **VIKING** hat genau diese Lücke für polizeiliche Anwendungen adressiert – ein Einsatzfeld, in dem Fehlentscheidungen unmittelbare Folgen für Grundrechte, Rechtsstaatlichkeit und gesellschaftliches Vertrauen haben.

Ziel von VIKING war ein **gesamtheitliches Bewertungs-Framework**, mit dem neue KI-Anwendungen bereits *vor* ihrem operativen Einsatz systematisch auf ihre Einsetzbarkeit geprüft werden können. Dafür erarbeitete das Konsortium konkrete Handlungsempfehlungen entlang dreier untrennbarer Säulen:

- **Ethische Anforderungen:** Fairness, Verantwortlichkeit, Verhältnismäßigkeit, Nichtdiskriminierung und Wahrung menschlicher Kontrolle.
- **Allgemeine & technische Anforderungen:** Statistische Güte, Robustheit gegenüber Störsignalen, Unsicherheitskalibrierung, **Explainable AI (XAI)** und gerichtsverwertbare Nachvollziehbarkeit.
- **Rechtliche Anforderungen:** Verfassungs- und polizeirechtliche Grenzen, Grundrechtsschutz sowie Pflichten aus dem **EU AI Act**.

![Gesamtarchitektur des VIKING-Frameworks aus ethischen, technischen und rechtlichen Anforderungen über vier Anwendungsfelder hin zur DIN SPEC 91517](/assets/img/insights/fria/viking-holistic-framework.svg "Abbildung 2 — Konzeptionelle Architektur des VIKING-Frameworks: Ethische, allgemeine/technische und rechtliche Anforderungen werden auf vier zentrale Modalitäten (Gesichtserkennung, Textauswertung, Spracherkennung und Objekterkennung) heruntergebrochen und münden in konkrete Leitlinien sowie die DIN SPEC 91517.")

Anstelle allgemeiner Leitsätze übertrug VIKING diese Dimensionen direkt auf vier anspruchsvolle Modalitäten: **Gesichtserkennung**, **automatisierte Textauswertung** großer Ermittlungsdatenmengen, **Spracherkennung** und **Objekterkennung**. Die erarbeiteten Kriterien flossen maßgeblich in die im Mai 2025 veröffentlichte Spezifikation **[DIN SPEC 91517](https://www.dinmedia.de/de/technische-regel/din-spec-91517/390603276)** (*Anforderungen an vertrauenswürdige KI-Methoden in polizeilichen Anwendungen*) ein – und schaffen damit für Entwicklung, Beschaffung und Aufsicht eine gemeinsame technische Referenz.

## 2. Warum KI-Folgenabschätzungen in der Praxis häufig stocken

Obwohl breiter Konsens über vertrauenswürdige KI besteht, geraten Organisationen bei der Umsetzung einer **Grundrechte-Folgenabschätzung** nach Artikel 27 in der Praxis regelmäßig an drei strukturelle Hürden:

| Praxisherausforderung | Operativer Engpass | Technische & methodische Lösung |
| --- | --- | --- |
| Viele verändernde Anforderungen | Sich wandelnde Rechtsauslegungen, neue Normen und laufende Modell-Updates entwerten statische Textdokumente | Verankerung in stabilen Leitplanken (`DIN SPEC 91517`) sowie modularen Prüfschritten für gezielte Delta-Reviews |
| Unklare Handlungsempfehlungen | Abstrakte Prinzipien benennen selten konkrete Metriken, Fehlertoleranzen oder XAI-Prüfungen | Kopplung von Governance-Vorgaben an quantitative ML-Tests (Kalibrierung, Subgruppenfehler, XAI-Faithfulness) |
| Erschwerter Erfahrungsaustausch | Strenge Geheimhaltungs- und Sicherheitsvorgaben zwischen Polizeibehörden oder Fachbereichen bremsen gemeinsames Lernen | Nutzung standardisierter semantischer Schemata und abstrahierter Workflows ohne Offenlegung sensibler Falldaten |

Bleibt die Folgenabschätzung ein monolithischer Freitext-Fragebogen, sprechen Rechtsabteilung und Machine-Learning-Team dauerhaft verschiedene Sprachen – und die Dokumentation hinkt dem produktiven Systemstand hinterher.

## 3. Drei technische Bausteine für praxistaugliche FRIAs

Die Forschung rund um vertrauenswürdige KI und technische Regulierung zeigt drei ineinandergreifende Ansätze, um Grundrechte-Folgenabschätzungen systematisch und mit vertretbarem Aufwand umzusetzen:

1. **Technische Standards als Leitplanken:** Normen wie die in VIKING erarbeitete **DIN SPEC 91517** definieren klare Prüfpfade. Statt Begriffen wie *„Transparenz“* bei jedem Projekt neu nachzuspüren, prüfen Teams definierte Kriterien für Datenqualität, Human-Oversight-Schnittstellen, Robustheitstests und XAI-Nachweise.
2. **Ontologiebasierte, maschinenlesbare Modelle & DSFA-Wiederverwendung:** Organisationen, die Hochrisiko-KI betreiben, führen meist bereits eine **Datenschutz-Folgenabschätzung (DSFA / GDPR DPIA)** mit Angaben zu Zwecken, Datenflüssen und Schutzmaßnahmen. Semantische Web-Ontologien auf Basis des *Data Privacy Vocabulary (DPV)* – wie von *Rintamäki & Pandit* ([arXiv:2501.10391](https://arxiv.org/abs/2501.10391), [arXiv:2501.14756](https://arxiv.org/abs/2501.14756)) vorgeschlagen – bilden FRIA-Inhalte maschinenlesbar ab und befüllen gemeinsame Felder automatisiert aus bestehenden DSFAs vor.
3. **Workflow-Automatisierung durch modulare FRIA-Werkzeuge:** Indem der FRIA-Prozess in strukturierte Teilabschnitte (*Gates*) zerlegt und als Workflow modelliert wird – vergleichbar dem Gate-Framework **HH4AI** (*Ceravolo et al.*, [arXiv:2503.18994](https://arxiv.org/abs/2503.18994)) –, entsteht eine geführte Bewertung, die am Ende vereinfacht, aber nachvollziehbar qualitativ evaluiert werden kann.

![Ontologiebasierter und automatisierter FRIA-Workflow mit DSFA-Wiederverwendung über vier modulare Prüfschritte](/assets/img/insights/fria/automated-fria-workflow.svg "Abbildung 3 — Automatisierter FRIA-Workflow: Eine DPV-basierte Ontologie übernimmt vorhandene DSFA-Nachweise und ML-Spezifikationen in vier modulare Prüfschritte (Systemkontext, Grundrechte-Screening, Auswirkungsschwere und Schutzmaßnahmen), um zu einer vereinfachten, prüffähigen qualitativen Gesamtbewertung zu gelangen.")

## 4. Von abstrakter Governance zu belastbarer Engineering-Praxis

In meiner Beratung verstehe ich KI-Governance nicht als nachgelagerte Pflichtübung, sondern als produktiven Regelkreis zwischen **Strategie, rechtlichen Leitplanken und empirischer Modell-Diagnostik**. Zeigt eine FRIA potenzielle Verzerrungen, Erklärbarkeitslücken oder blinde Flecken bei der menschlichen Aufsicht auf, erfolgt die Klärung direkt im Modell- und Validierungs-Stack:

- **Belastbare technische Evidenz für Gate 3 & Gate 4:** Empirische Prüfverfahren aus meiner XAI-Praxis – vom Vergleich zwischen [Post-hoc-Erklärungen und Interpretable by Design](/de/insights/post-hoc-vs-interpretable-by-design-zeitreihen-xai/) bis hin zur Prüfung sequenzieller Klassifikatoren über [Perturbations-Faithfulness und Counterfactuals](/de/insights/visual-explainable-ai-fuer-zeitreihen-dissertation/) – liefern genau die technischen Nachweise, die Artikel 27 verlangt.
- **Normgerechte Modell-Audits:** Ich gleiche bestehende DSFA-Dokumentationen, ML-Evaluierungspipelines und Monitoring-Metriken gezielt mit **DIN SPEC 91517** und den Anforderungen des EU AI Act ab, sodass Fachbereich, Recht und Engineering auf derselben Faktenbasis arbeiten.
- **Praxistaugliche Human-in-the-Loop-Kontrolle:** Ich gestalte domänenspezifische Diagnoseansichten und klare Eskalationsschwellen, damit Fachkräfte fundiert entscheiden – statt undurchsichtige Scores lediglich abzunicken.

### Primärquellen & Weiterführende Literatur

- **Veranstaltung (Deutsches Institut für Menschenrechte, 21. August 2025):** [Künstliche Intelligenz bei der Polizei: Grundrechte-Folgenabschätzung für Hochrisiko-KI](https://www.institut-fuer-menschenrechte.de/veranstaltungen/detail/kuenstliche-intelligenz-bei-der-polizei-grundrechte-folgenabschaetzung-fuer-hochrisiko-ki)
- **VIKING-Projektvortrag (Europäischer Polizeikongress / Sifo 2023):** [Udo Schlegel — Vertrauenswürdige KI für polizeiliche Anwendungen (PDF)](https://www.sifo.de/sifo/shareddocs/Downloads/ppts-EuropKongr-2023/Hr._Schlegel_VIKING.pdf?__blob=publicationFile&v=2)
- **Technischer Standard (DIN Media, Mai 2025):** [DIN SPEC 91517 — Anforderungen an vertrauenswürdige KI-Methoden in polizeilichen Anwendungen](https://www.dinmedia.de/de/technische-regel/din-spec-91517/390603276)
- **FRIA-Ontologie (Rintamäki & Pandit, 2025):** [Developing an Ontology for AI Act Fundamental Rights Impact Assessments (arXiv:2501.10391)](https://arxiv.org/abs/2501.10391)
- **Automatisierte FRIA & DSFA-Wiederverwendung (Rintamäki & Pandit, 2025):** [Towards An Automated AI Act FRIA Tool That Can Reuse GDPR’s DPIA (arXiv:2501.14756)](https://arxiv.org/abs/2501.14756)
- **Gate-basierte Methodik (Ceravolo et al., 2025):** [HH4AI: A methodological Framework for AI Human Rights impact assessment under the EU AI Act (arXiv:2503.18994)](https://arxiv.org/abs/2503.18994)
