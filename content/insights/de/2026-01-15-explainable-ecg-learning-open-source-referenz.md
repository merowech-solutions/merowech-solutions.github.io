---
title: Explainable ECG Learning: Concept Bottlenecks, Self-Organizing Maps und geprüfte 12-Kanal-EKG-Pipelines
subtitle: Eine offene Referenz-Suite für klinisch interpretierbare Herz-KI – von kuratierten 12-Kanal-EKG-Datensätzen (ecg-data-repo) über zeitpunktgenaue Concept Bottleneck & Embedding Models (ecg-heartbeat-cbm) bis zu entkoppelten Self-Organizing Maps (ecg-som).
date: 2026-01-15
date_label: JAN 2026
read_time: 10 MIN LESEZEIT
topic: EXPLAINABLE AI × MEDIZINISCHE ZEITREIHEN
tags: Explainable AI, EKG, Concept Bottleneck Models, Self-Organizing Maps, Zeitreihen
slug: explainable-ecg-learning-open-source-referenz
alt_slug: explainable-ecg-learning-open-source-reference
---

Die Auswertung klinischer **12-Kanal-Elektrokardiogramme (EKG)** zählt zu den anspruchsvollsten Einsatzfeldern für sequenzielles Machine Learning. Tiefe neuronale Netze erreichen hohe Diagnosegüten, doch reine Black-Box-Scores lassen zentrales Fragen offen: *Welche Wellenabschnitte haben eine Vorhersage getragen?*, *haben demografische Merkmale wie Alter oder Geschlecht die Repräsentation verzerrt?* und *wie sicher ist das Modell an unscharfen Wellengrenzen?*

Um zu zeigen, wie **Interpretable-by-Design Machine Learning** durchgängig funktioniert – von geprüften Rohsignalen bis zum interaktiven Browser-Explorer –, bündelt die Open-Source-Organisation **[Explainable ECG Learning](https://github.com/explainable-ecg-learning)** kuratierte 12-Kanal-EKG-Datenpipelines, zeitpunktgenaue **Concept Bottleneck & Concept Embedding Models**, entkoppelte **Self-Organizing Maps** sowie direkt nutzbare Web-Anwendungen.

:::callout Open-Source-Organisation & Interaktive Live-Explorer
Entdecken Sie sämtliche Repositories unter [github.com/explainable-ecg-learning](https://github.com/explainable-ecg-learning) ([ecg-data-repo](https://github.com/explainable-ecg-learning/ecg-data-repo), [ecg-heartbeat-cbm](https://github.com/explainable-ecg-learning/ecg-heartbeat-cbm), [ecg-som](https://github.com/explainable-ecg-learning/ecg-som)) oder starten Sie direkt die interaktiven Web-Explorer unter [ecg-heartbeat-cbm.vercel.app](https://ecg-heartbeat-cbm.vercel.app) und [ecg-som.vercel.app](https://ecg-som.vercel.app).
:::

![Zeitpunktgenaue Dense-Soft-Segmentation-Vorhersagen für DenseSoftSegCEM und DenseSoftSegCBM inklusive Grenzunsicherheit auf PTB-XL Test Record #9](/assets/img/insights/explainable-ecg/dense_softseg_cbm_vs_cem.png "Abbildung 1 — Zeitpunktgenaue 100-Hz-Wellenkonzepte (10 ms Auflösung: P, PQ, QRS, ST, T) von DenseSoftSegCEM und DenseSoftSegCBM im Vergleich zur Zenodo-7610236-Referenz auf PTB-XL Test Record #9, inklusive aleatorischer + epistemischer Grenzunsicherheit σ(t) exakt an den Wellenübergängen.")

## 1. Geprüfte 12-Kanal-EKG-Datenbasis (`ecg-data-repo`)

Erklärbare Modelle bleiben fragil, wenn Trainingskorpora unerkannte Null-Linien, Netzbrummen, Sentinel-Werte oder inkonsistente Splits enthalten. **[ecg-data-repo](https://github.com/explainable-ecg-learning/ecg-data-repo)** stellt eine einheitliche PyTorch-Datenschicht bereit, abgesichert durch `41` ausgeführte Prüf-Notebooks und versionierte Fehlertabellen je Aufzeichnung (`0_clean` bis `3_severe_error`):

| Datensatz | Geprüfte EKG-Aufnahmen | Saubere Aufnahmen (`0_clean`) | Rolle in der Referenz-Suite |
| --- | --- | --- | --- |
| **PTB-XL** | `21.799` | `10.154` (`46,6 %`) | Primärer Trainings- & Fold-10-Benchmark inkl. 24-Klassen-Zenodo-7610236-Masken |
| **MIMIC-IV-ECG** | `800.035` | `421.460` (`52,7 %`) | Großskalige Sentinel-Bereinigung & klinische Diversität |
| **Georgia 12-Lead ECG** | `10.344` | `8.770` (`84,8 %`) | Externe US-SNOMED-CT-Validierung (`8,77 Mio.` Zeitpunkte @ `100 Hz`) |
| **Chapman-Shaoxing** | `45.053` | `29.708` (`65,9 %`) | Externer 9-/14-Klassen-Transfer-Benchmark |
| **CODE-15%** | `345.779` | `79.857` (`23,1 %`) | Partielle-HDF5-Prüfung auf großskaligen klinischen Kohorten |
| **Combined Corpus** | `547.452` | `126.374` (`23,1 %`) | Vereinheitlichtes, neu abgetastetes und notch-gefiltertes Multi-Kohorten-Korpus |

Alle Loader bieten einheitliche Filter (`max_error_severity`, `exclude_error_flags`), sodass Teams Modelle wahlweise auf geprüften `0_clean`-Daten trainieren oder gezielt gegen reale Störsignale testen können.

## 2. Zeitpunktgenaue Concept Bottlenecks & Unsicherheit (`ecg-heartbeat-cbm`)

**[ecg-heartbeat-cbm](https://github.com/explainable-ecg-learning/ecg-heartbeat-cbm)** ([Live-Explorer](https://ecg-heartbeat-cbm.vercel.app)) ersetzt klassische Black-Box-Klassifikation durch eine **zeitpunktgenaue `100 Hz` (`10 ms`) Dense 1D U-Net Soft-Segmentation** über ein sich gegenseitig ausschließendes Wahrscheinlichkeits-Simplex klinischer Konzepte: `wave6` (`[P, PQ, QRS, ST, T, TP]` inklusive expliziter isoelektrischer Zwischenphase `TP`) sowie `fiducial24` (24 Start-, Peak- und Endpunkte). Vor den fünf PTB-XL-Diagnoseoberklassen (`NORM`, `MI`, `STTC`, `CD`, `HYP`) zerlegt das Modell die Vorhersageunsicherheit in **heteroskedastische aleatorische** und **MC-Dropout-epistemische** Unsicherheit `σ(t)` und erlaubt kausale Testzeit-Konzeptinterventionen.

- **Präzise Wellenabgrenzung ohne Ausfälle:** Auf PTB-XL Test Fold 10 (`2.198` Aufnahmen, `2,20 Mio.` Zeitpunkte, 3 Seeds) erreicht das gradientenisolierte **`dense_cbm_detached`** `97,01 %` Segmentierungsgenauigkeit, `0,9472` Hard Macro-Dice und `4,5 ms` T-Wellen-MAE bei `0,0 %` Ausfallrate (gegenüber `43,7 ms` bei klassischem NeuroKit2 DWT).
- **Einbettungskapazität vs. strikter Flaschenhals:** **`dense_cem`** erreicht Black-Box-Diagnosegüte (`0,9013` Pathology AUROC) bei führender Fehlererkennung (`0,8884` AUROC) und einem `2,23×`-Kontrast der Grenzunsicherheit `σ(t)`, während **`dense_cbm_detached`** überschüssiges zeitliches Leakage sogar auf `Δ = -0,0022` senkt.
- **Zero-Shot-Generalisierung auf Georgia 12-Lead ECG:** Ohne Nachtraining erreicht **`dense_cem`** über `8.770` geprüfte Georgia-EKGs (`Abbildung 2`) `0,969 / 0,948 / 0,805` F1 (`QRS / P / T`), `99,35 %` physiologisch valide Herzzyklus-Übergänge und `0,8276` 4-Klassen-Pathologie-AUROC (leicht vor `dense_blackbox` mit `0,8257`). Vorhergesagte Intervalle bilden Lehrbuch-Elektrophysiologie direkt ab – etwa verbreiterte `QRS`-Komplexe bei Linksschenkelblock (`LBBB`, AUROC `0,986`), verlängerte `PR`-Zeiten bei AV-Block I. Grades (`IAVB`, AUROC `0,903`) und verlängertes `QT` bei `LQT` (`0,760`).

![Zero-Shot-Validierung auf 8.770 Georgia-12-Kanal-EKGs mit Wellenbändern, Grenzunsicherheit und klinischen Intervallmaßen](/assets/img/insights/explainable-ecg/external_georgia_segmentation.png "Abbildung 2 — Zero-Shot-Validierung auf ungesehenen Georgia-12-Kanal-EKGs: Die gelernten Wellenbänder treffen Vorhofflimmern, Rechts- und Linksschenkelblock präzise (oben), halten das PTB-XL-Niveau bei der Wellenerkennung (unten links) und trennen diagnostische QRS-, PR- und QT-Intervalle über 8.770 klinische Aufnahmen (unten rechts).")

## 3. Entkoppelte unüberwachte EKG-Karten (`ecg-som`)

In der klinischen Praxis fehlen häufig feingranulare Labels für seltene Rhythmen, während demografische Faktoren wie Alter und Geschlecht latente Räume verzerren. **[ecg-som](https://github.com/explainable-ecg-learning/ecg-som)** ([Live-Explorer](https://ecg-som.vercel.app)) löst beides über eine **Deep Probabilistic Self-Organizing Map (DPSOM-ECG)** mit **drei getrennten Faltungs-Encodern**: `z` für die Herzmorphologie sowie `z_age` und `z_sex` für Demografie.

![DPSOM-ECG-Architektur mit getrennten Morphologie-, Alters- und Geschlechts-Encodern sowie Residualisierung](/assets/img/insights/explainable-ecg/dpsom_architecture.png "Abbildung 3 — Entkoppelte DPSOM-ECG-Architektur: Normierte Herzschläge speisen drei getrennte Encoder; vor der Zuweisung zur toroidalen SOM werden normierte Kreuzkovarianz-Richtungen von Alter und Geschlecht mittels Gram-Schmidt in FP32 aus dem Morphologie-Raum z herausprojiziert.")

Vor der Zuweisung zur toroidalen `8×8`- oder `16×16`-SOM werden die normierten Kreuzkovarianz-Richtungen `cov(μ, age)` und `cov(μ, sex)` orthogonalisiert und geschlossen aus `z` herausgerechnet:

- **Überlegener Zero-Shot-Kohortentransfer:** Das Entfernen demografischer Leckagen steigert die unüberwachte Cluster-Übereinstimmung (`Rec AMI` bei `k = 64`) auf beiden externen Kohorten deutlich – von `0,1680` auf `0,1914` (Georgia) und von `0,1822` auf `0,1989` (Chapman-Shaoxing), womit `DPSOM-ECG` sowohl `VAE + K-Means` (`0,1667` / `0,1438`) als auch überwachtes `1D-ResNet h + K-Means` (`0,1258` auf Chapman-Shaoxing) schlägt.
- **Erhaltene Demografie-Prädiktion in eigenen Köpfen:** Die separaten `z_age`/`z_sex`-Zweige erreichen `8,31` Jahre Alters-MAE und `0,884` Geschlechts-AUROC auf PTB-XL (`10,72` Jahre MAE auf Chapman-Shaoxing), ohne die Morphologiekarte zu verzerren.
- **Interaktive klinische Exploration (`Abbildung 4`):** Der [ECG-SOM Explorer](https://ecg-som.vercel.app) visualisiert alle 12-Kanal-Prototypen auf dem toroidalen Raster und erlaubt direkten Upload neuer `.hea`/`.npy`/`.csv`-Messungen.

![Interaktiver ECG-SOM Explorer mit 16x16 toroidalem Raster aus 12-Kanal-EKG-Prototypen](/assets/img/insights/explainable-ecg/ecg_som_explorer.png "Abbildung 4 — Der interaktive ECG-SOM Explorer (ecg-som.vercel.app): Jede Kachel zeigt den gelernten 12-Kanal-EKG-Prototyp inklusive Diagnoseverteilung auf dem 16×16-Raster – ideal für klinische Qualitätsprüfungen und Live-Projektionen neuer EKGs.")

## 4. Was diese Referenz-Suite für produktive ML-Projekte zeigt

Auch wenn EKG-Kurven hier als offener Benchmark dienen, lassen sich die Architekturprinzipien unmittelbar auf **industrielle Sensortelemetrie, Predictive Maintenance, Energieprognosen und regulierte Medizin-KI** übertragen:

1. **Datenqualität systematisch vorab prüfen:** Versionierte Qualitäts- und Fehlerlabels je Messung decken Resampling-Fehler, Sentinel-Werte und Störsignale auf, bevor sie Klassifikatoren verfälschen.
2. **Erklärbarkeit und Entkopplung in die Architektur integrieren:** Sowohl klinische Concept Bottlenecks (`ecg-heartbeat-cbm`, passend zu unseren Erkenntnissen bei [FordA-Concept-Bottlenecks](/de/insights/post-hoc-vs-interpretable-by-design-zeitreihen-xai/)) als auch Kreuzkovarianz-Residualisierung (`ecg-som`) übertreffen unter Domain-Shift vergleichbare Black-Box-Modelle.
3. **Interaktive Evidenz statt statischer Tabellen liefern:** Vorgebaute Explorer und Grenzunsicherheitskurven geben Fachärzten, Ingenieuren und Prüfern nach **EU AI Act Artikel 27** ([FRIA-Workflows](/de/insights/grundrechte-folgenabschaetzung-hochrisiko-ki/)) belastbare Kontrolle auf Ebene einzelner Signale.

### Open-Source-Repositories & Live-Explorer

- **GitHub-Organisation:** [github.com/explainable-ecg-learning](https://github.com/explainable-ecg-learning)
- **Geprüfte Multi-Kohorten-Datenpipelines:** [explainable-ecg-learning/ecg-data-repo](https://github.com/explainable-ecg-learning/ecg-data-repo)
- **Zeitpunktgenaue Soft-Segmentation CBM & CEM:** [explainable-ecg-learning/ecg-heartbeat-cbm](https://github.com/explainable-ecg-learning/ecg-heartbeat-cbm) · [Live-Explorer](https://ecg-heartbeat-cbm.vercel.app)
- **Entkoppelte Self-Organizing Maps (DPSOM-ECG):** [explainable-ecg-learning/ecg-som](https://github.com/explainable-ecg-learning/ecg-som) · [Live-Explorer](https://ecg-som.vercel.app)
