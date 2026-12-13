---
title: Die Lücke schließen: Visuelle Erklärungen für Zeitreihenmodelle extrahieren und kommunizieren
subtitle: Basierend auf dem Pitch-Talk von Udo Schlegel für Munich Re & MCML im Dezember 2025 – wie Dense-Pixel-Visualisierungen (DAVOTS), globale Projektionen und Counterfactual-Reprojektionen komplexe Zeitreihenmodelle verständlich machen.
date: 2025-12-08
date_label: DEZ 2025
read_time: 10 MIN LESEZEIT
topic: VISUAL XAI × ZEITREIHEN
tags: Explainable AI, Visual Analytics, Zeitreihen, DAVOTS, Counterfactuals
slug: luecke-schliessen-visuelle-erklaerungen-zeitreihen
alt_slug: bridging-the-gap-visual-explanations-time-series
---

Sequenzielle Messdaten – von Windkraftanlagen-Telemetrie und industriellen Vibrationsprofilen bis hin zu EKG-Kurven und Risikokennzahlen – prägen moderne datengetriebene Prozesse. Tiefe neuronale Netze erzielen auf diesen Zeitreihen hohe Prognosegüten, doch *wie* ein Modell zu seinem Urteil gelangt, bleibt oft schwer greifbar. Gelernte Muster algorithmisch zu extrahieren ist bereits anspruchsvoll; **sie für Fachabteilungen, Aktuariate und Engineering-Teams nachvollziehbar zu kommunizieren, ist oft noch deutlich schwieriger**.

Aufbauend auf dem Pitch-Talk von Udo Schlegel vom 8. Dezember 2025 für **Munich Re & das Munich Center for Machine Learning (MCML)** (*Bridging the Gap: Extracting and Communicating Explanations for Time Series Models*) zeigen wir in diesem Beitrag, wie koordinierte Visual-Analytics-Verfahren lokale XAI-Erklärungen auf ganze Datensätze skalieren und Counterfactuals global prüfbar machen.

:::callout Interaktive Live-Demos & Forschungsportal
Testen Sie den interaktiven [DAVOTS Dense-Attribution-Workspace](https://davots.time-series-xai.dbvis.de/), erkunden Sie kombinierte Attributions- und Counterfactual-Projektionen unter [Visual Explanations on Time Series](https://visual-explanations.time-series-xai.dbvis.de/) und entdecken Sie sämtliche Open-Source-Werkzeuge unter [time-series-xai.dbvis.de](https://time-series-xai.dbvis.de/).
:::

![Pipeline von unsortierten Zeitreihen, Modellaktivierungen und Attributionen hin zu geordneten Dense-Pixel-Matrizen und Perzentil-Plots](/assets/img/insights/bridging-gap/davots-ordering-pipeline.png "Abbildung 1 — Vom unsortierten Datensatz zu sichtbaren Modellstrategien: Rohkurven, neuronale Aktivierungen und Attributionsvektoren ausrichten (A–B), anhand der Attributionsähnlichkeit ordnen (C) und erkannte Streifen gezielt als Perzentil-Plots auswerten (D).")

## 1. Warum das Extrahieren und Kommunizieren von Zeitreihen-Erklärungen schwierig ist

Werden klassische Post-hoc-XAI-Verfahren wie Saliency, LRP, DeepLIFT, LIME oder SHAP unmittelbar auf Zeitreihenmodelle angewandt, treten drei strukturelle Hürden zutage:

1. **Zeitreihen sind nicht unmittelbar lesbar:** Anders als auf einem Foto oder in einem Textdokument erkennt das menschliche Auge in einer `500`-Schritte-Sensorkurve keine intuitiven Objekte auf einen Blick.
2. **XAI-Verfahren stammen meist aus verständlichen Modalitäten:** Werden punktuelle Relevanzwerte als Farbstreifen über Rohsignale gelegt, verschmelzen echte Signalmotive rasch mit visuellem Rauschen.
3. **Standard-Attributionen wirken rein lokal:** Einzelbeispiele verraten nicht, ob eine Erklärung ein durchgängiges Modellprinzip oder bloß einen Ausreißer abbildet – zudem weichen verschiedene XAI-Verfahren oft sichtbar voneinander ab.

![Vergleich von fünf Post-hoc-Attributions-Heatmaps (Saliency, LRP, DeepLIFT, LIME, SHAP) auf einer FordA-Zeitreihe](/assets/img/insights/bridging-gap/five-attributions-comparison.png "Abbildung 2 — Fünf Attributionsverfahren auf derselben FordA-Testkurve: Saliency, LRP, DeepLIFT, LIME und SHAP betonen unterschiedliche Schwingungsfenster und liefern unübersichtliche Einzelfall-Streifen.")

Um Modellentscheidungen über hunderte oder tausende Zyklen hinweg vermittelbar zu machen, müssen Erklärungen über isolierte Einzelkurven hinauswachsen – strukturiert nach **zeitpunkt-**, **teilsequenz-** und **instanzbasierten** Erkläransätzen (Theissler, Spinnato, Schlegel & Guidotti, *IEEE Access* 2022).

## 2. Skalierung auf ganze Datensätze mit DAVOTS (Dense-Pixel-Visualisierungen)

Statt hunderte Liniencharts einzeln durchzusehen, verdichtet **DAVOTS** (*Dense Attributions and Activations Visualization Over Time Series*) sämtliche Zeitreihen, internen Modellaktivierungen und Attributionsprofile in synchronisierten **Dense-Pixel-Visualisierungen**. Jede Kurve wird zu einer kompakten horizontalen Pixelzeile (`x = Zeitschritte`, Farbe = Signal- oder Relevanzwert).

Unsortiert wirkt eine solche Pixelmatrix wie Rauschen (`Abbildung 1B`). Wird der Datensatz jedoch über eine **attributionsgetriebene Sortierstrategie** geordnet – etwa hierarchisches **Ward-Clustering mit euklidischer Distanz auf den Attributionen** statt auf den Rohsignalen –, gruppieren sich Zyklen danach, *wie das Modell sie bewertet*. Verborgene Signalmotive erscheinen sofort als markante horizontale Bänder (`Abbildung 1C`), die sich direkt markieren und in aggregierten **Perzentil-Plots** hinsichtlich Median, Streuung und Extremwerten prüfen lassen.

![Interaktiver DAVOTS-Workspace mit synchronisierten Dense-Pixel-Ansichten für Zeitreihendaten, Aktivierungen, Attributionen und Perzentil-Plots](/assets/img/insights/bridging-gap/davots-interactive-overview.png "Abbildung 3 — Interaktiver DAVOTS-Workspace: Synchronisierte Dense-Pixel-Matrizen für Rohzeitreihen, verdeckte Aktivierungen und DeepLIFT-Attributionen, ergänzt um Histogramme sowie schwebende Perzentil-Plots selektierter Kohorten.")

## 3. Globale Modellübersicht: Projektionsräume systematisch vergleichen

Während Dense-Pixel-Matrizen zeitliche Muster aufdecken, macht Dimensionsreduktion sichtbar, wie sauber verschiedene Merkmals- und Erklärungsräume Klassen global trennen. Durch Projektionen des gesamten Datensatzes mittels **PCA**, **t-SNE** und **UMAP** über Rohkurven, `FFT`-Spektren, `model-logits` und sechs Attributionsverfahren (Occlusion, `grad*input`, DeepLIFT, Integrated Gradients, Shapley Sampling, LIME) lässt sich die Trennschärfe über einen **Cluster Score (`CS`)** objektiv vergleichen.

![Drei-mal-neun-Projektionsmatrix über PCA, t-SNE und UMAP für Rohdaten, FFT, Model Logits und sechs Attributionsverfahren](/assets/img/insights/bridging-gap/global-projection-matrix.png "Abbildung 4 — Globale 2D-Projektionen im Vergleich über PCA, t-SNE und UMAP: Rohdaten (CS = 0,08–0,26) und FFT-Spektren (CS = 0,28–0,48) überlappen stark, während Attributionsräume wie Shapley Sampling, Occlusion und LIME Cluster Scores zwischen 0,71 und 1,00 erreichen.")

Zwei Erkenntnisse aus Abbildung 4 sind für Modell-Audits besonders wertvoll:

- **Rohsignalraum vs. Erklärungsgeometrie:** Auf Rohdaten überlagern sich Klassen (`CS = 0,08–0,26`), weil kleine Phasenverschiebungen klassische Distanzen dominieren; Attributionsprojektionen (`CS` bis `0,82–1,00`) ordnen die Zyklen dagegen exakt entlang der gelernten Entscheidungssignale.
- **Grenzfälle sofort erkennen:** Werden wahre Labels und Modellvorhersagen farblich gekoppelt, stechen fehlklassifizierte Grenzfälle direkt an den Clusterübergängen heraus.

## 4. Den Kreis schließen: Lokale Counterfactuals & globale Reprojektion

Identifiziert die globale Projektion einen auffälligen Ausreißer – wie die fehlklassifizierte Testinstanz **`ID 41`** (`Label: -1`, `Prediction: 1`) –, verbindet der letzte Schritt **lokale Diagnose** und **globale Reprojektion**:

![Lokale Attributions- und Counterfactual-Analyse für Instanz ID 41 und Gegenbeispiel cf-41](/assets/img/insights/bridging-gap/local-cf-attribution-id41.png "Abbildung 5 — Lokaler Counterfactual- und DeepLIFT-Vergleich für Instanz ID 41 (Prediction: 1) und Counterfactual cf-41 (Prediction: -1): Die Überlagerung beider Kurven isoliert eine kompakte Signaländerung bei t ≈ 285, die den Klassenwechsel auslöst.")

1. **Lokaler Counterfactual- & Attributionsvergleich:** In Abbildung 5 zeigt die direkte Gegenüberstellung von `ID 41` und Counterfactual `cf-41` (`Prediction: -1`), dass bereits eine gezielte Anpassung einer kleinen Auslenkung bei `t ≈ 285` das Modellurteil kippt – sichtbar begleitet von verschobenen DeepLIFT-Bändern.
2. **Globale Counterfactual-Reprojektion:** Werden `ID 41` und `cf-41` in die **IPCA-Projektion** zurückgeführt (`Abbildung 6`), lässt sich die Bewegung im `model-logits`-Raum (`CS: 0,58`, stark überlappend) direkt mit dem `deeplift`-Attributionsraum (`CS: 0,83`) vergleichen, in dem die Trajektorie sauber von einem Cluster in den Zielklassen-Cluster wandert.

![Globale IPCA-Reprojektion im Vergleich zwischen Model-Logits und DeepLIFT beim Übergang von ID 41 zu cf-41](/assets/img/insights/bridging-gap/counterfactual-reprojection-id41.png "Abbildung 6 — Reprojektion von Counterfactual cf-41 in globale IPCA-Ansichten: Im DeepLIFT-Attributionsraum (rechts, CS = 0,83) überquert die Trajektorie klar getrennte Klassencluster und verknüpft lokale Änderungsgröße mit globaler Dateneinbettung.")

Diese Rückprojektion verhindert Fehlinterpretationen: Teams prüfen unmittelbar, ob ein Counterfactual das Signal in eine fachlich dichte Zielregion bewegt oder bloß knapp über eine instabile lokale Grenze schiebt.

## 5. Zentrale Erkenntnisse für produktives ML und Risikoanalytik

Die vier Kernbotschaften des Munich Re & MCML Pitch-Talks prägen auch unsere Projektarbeit bei Merowech Solutions in Industrie, Risikoanalytik und regulierter KI:

- **Tiefe Modelle leisten auf Zeitreihen Starkes – doch Gütemaße allein täuschen:** Ohne strukturierte XAI-Prüfung bleiben Scheinkorrelationen leicht unentdeckt.
- **Erklärungsextraktion braucht gezielte visuelle Vermittlung:** Erst abgestimmte Darstellungen machen mathematische Relevanzen für Fachbereich, Risikomanagement und Engineering gemeinsam diskutierbar.
- **Die Kombination aus Algorithmen und interaktiven Ansichten schließt die Lücke:** Das Zusammenspiel aus **Dense-Pixel-Matrizen**, **globalen Attributionsprojektionen** und **reprojizierten Counterfactuals** verbindet datensatzweite Modell-Audits mit präziser Einzelanalyse – als Brücke zwischen unserem empirischen Vergleich [Post-hoc vs. Interpretable by Design](/de/insights/post-hoc-vs-interpretable-by-design-zeitreihen-xai/), [EU-AI-Act-Grundrechte-Folgenabschätzungen](/de/insights/grundrechte-folgenabschaetzung-hochrisiko-ki/) und unserer [Visual-XAI-Dissertation](/de/insights/visual-explainable-ai-fuer-zeitreihen-dissertation/).

### Primärquellen & Interaktive Demos

- **DAVOTS Interaktiver Prototyp:** [davots.time-series-xai.dbvis.de](https://davots.time-series-xai.dbvis.de/)
- **Visual Explanations & Counterfactual-Reprojektion:** [visual-explanations.time-series-xai.dbvis.de](https://visual-explanations.time-series-xai.dbvis.de/)
- **Forschungsportal & Open-Source-Code:** [time-series-xai.dbvis.de](https://time-series-xai.dbvis.de/)
- **Taxonomie-Überblick:** Theissler, Spinnato, Schlegel & Guidotti (2022), *Explainable AI for Time Series Classification: A review, taxonomy and research directions*, IEEE Access.
- **Evaluierungsfundament:** Schlegel, Arnout, El-Assady, Oelke & Keim (2019), *Towards A Rigorous Evaluation Of XAI Methods On Time Series*, IEEE/CVF ICCV Workshop.
