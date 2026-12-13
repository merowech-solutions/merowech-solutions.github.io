---
title: Visual Explainable AI für Zeitreihen: Attributionen, Counterfactuals und Modellvertrauen
subtitle: Wie die Dissertation unseres Gründers Udo Schlegel an der Universität Konstanz unsere Beratungspraxis für erklärbares Machine Learning und Data Science prägt.
date: 2026-11-17
date_label: FORSCHUNGSFUNDAMENT
read_time: 11 MIN LESEZEIT
topic: EXPLAINABLE AI × MACHINE LEARNING
tags: Explainable AI, Machine Learning, Data Science, Time Series
slug: visual-explainable-ai-fuer-zeitreihen-dissertation
alt_slug: visual-explainable-ai-for-time-series-dissertation
---

Bei Merowech Solutions ruht unsere Arbeit in **Machine Learning**, **Data Science** und **Explainable AI (XAI)** unmittelbar auf begutachteter wissenschaftlicher Forschung. Ein zentraler Baustein dieses Fundaments ist die Informatik-Dissertation unseres Gründers Udo Schlegel an der Universität Konstanz (Arbeitsgruppe Data Analysis and Visualization — DBVIS): ***Visual Explainable AI for Time Series Classification: The potential of attributions and counterfactuals***.

Tiefe neuronale Netze und moderne Ensemble-Verfahren erzielen auf sequenziellen und operativen Daten – von industrieller Sensortelemetrie und Energielastgängen bis hin zur medizinischen Diagnostik – herausragende Klassifikations- und Prognosegüten. Gleichzeitig bleibt ihre interne Entscheidungslogik häufig eine Black Box. Im Folgenden stellen wir die Kernergebnisse der Dissertation anhand konkreter Diagnosebeispiele vor und zeigen, wie wir diese Methodik heute in produktive Machine-Learning-Projekte einbringen (eine ergänzende empirische Benchmark-Studie auf industriellen Motorensignalen finden Sie in unserem Beitrag [Post-hoc-Erklärungen vs. Interpretable by Design für Zeitreihen](/de/insights/post-hoc-vs-interpretable-by-design-zeitreihen-xai/)).

:::callout Open-Access-Dissertation, Forschungsportal & Quellcode
Die vollständige Dissertation ist frei zugänglich auf [KOPS (Universität Konstanz)](https://kops.uni-konstanz.de/entities/publication/4e108aaf-2cf9-4cfb-bc98-2730b512880b/full). Interaktive Übersichten und Publikationen finden Sie unter [time-series-xai.dbvis.de](https://time-series-xai.dbvis.de/), sämtliche PyTorch- und Visual-Analytics-Implementierungen unter [github.com/visual-xai-for-time-series](https://github.com/visual-xai-for-time-series).
:::

![Durchgängiger Visual-XAI-Regelkreis für die Zeitreihenklassifikation](/assets/img/insights/dissertation/dissertation-pipeline-overview.svg "Abbildung 1 — Der in der Dissertation entwickelte Visual-XAI-Diagnosezyklus: Sequenzielle Signale und Black-Box-Vorhersagen werden über komplementäre Attributionen („Warum?“) und Counterfactuals („Was-wäre-wenn?“) geprüft, quantitativ über Perturbations-Faithfulness und Stabilität (ASI) verifiziert und interaktiv von globalen Kohorten bis zur Einzelkurve analysiert.")

## 1. Warum klassische XAI-Verfahren auf Zeitreihen zu kurz greifen

Weit verbreitete Post-hoc-Erklärverfahren – etwa Saliency Maps, Integrated Gradients, LIME oder SHAP – wurden ursprünglich für statische Bilder, Text-Tokens oder unabhängige Tabellenmerkmale entworfen. Auf einem Foto macht eine hervorgehobene Objektkante sofort sichtbar, ob sich ein Modell am Bauteil oder am Hintergrund orientiert. Kontinuierliche Sensordaten folgen jedoch einer anderen Struktur:

- **Autokorrelation und Phasenverschiebungen:** Benachbarte Zeitpunkte sind stark gekoppelt, und dasselbe physikalische Ereignis kann leicht zeitversetzt auftreten. Isolierte Punktgewichte übersehen Steigungen, Frequenzbänder und mehrkanalige Übergänge.
- **Visuelle Überlastung bei naiven Heatmaps:** Tausende farbig hinterlegte Einzelzeitpunkte erzeugen auf mehrkanaligen Kurven oft visuelles Rauschen statt belastbarer Erkenntnisse für Fachexperten.
- **Strukturierte Taxonomie für Zeitreihen-XAI:** Aufbauend auf einer systematischen Taxonomie (Theissler, Spinnato, Schlegel & Guidotti, *IEEE Access* 2022) ordnet die Dissertation das Forschungsfeld in **zeitpunktbasierte**, **teilsequenzbasierte** und **instanzbasierte** Erklärungsansätze.

![Taxonomie der Zeitreihen-Erklärverfahren über Zeitpunkte, Teilsequenzen und Instanzen](/assets/img/insights/forda/taxonomy-explanation-types.png "Abbildung 2 — Konzeptionelle Taxonomie für erklärbare Zeitreihenklassifikation (nach Theissler, Spinnato, Schlegel & Guidotti, IEEE Access 2022): Erklärungen wirken auf Ebene einzelner Zeitpunkte, zusammenhängender Teilsequenzen oder ganzer Referenzinstanzen.")

Für den praktischen Einsatz entscheidet die Wahl der richtigen Erklärungsebene darüber, ob Fachabteilungen ein Ergebnis unmittelbar umsetzen können:

- **Zeitpunktbasierte Erklärungen** isolieren punktuelle Auslöser – etwa einzelne Spannungsspitzen in einem `500`-Schritte-Netzqualitätsprofil oder abrupte EKG-Ausreißer.
- **Teilsequenzbasierte Erklärungen** bündeln Relevanz auf physikalisch interpretierbare Verlaufsformen – wie einen `40`-Schritte-QRS-Komplex, eine Druckrampe beim Ventilschluss oder eine Lagerschwingung – und entsprechen damit direkt der Lesart von Ingenieuren.
- **Instanzbasierte Erklärungen** stellen die gesamte Messung repräsentativen **Prototypen** oder kontrastiven **Counterfactual-Kurven** gegenüber und beantworten: *„Welcher bekannte historische Betriebszyklus ähnelt diesem Fehler am stärksten – oder wie müsste die Kurve im Gutfall verlaufen?“*

## 2. Quantitative Prüfung von Faithfulness und Stabilität

Eine optisch glatte Relevanzkurve garantiert noch nicht, dass sie das tatsächliche Berechnungsverhalten des neuronalen Netzes korrekt abbildet. Ein Schwerpunkt der Dissertation liegt daher auf der **perturbationsbasierten Evaluierung** zeitlicher Erklärungen sowie Robustheitsmaßen wie dem **Attribution Stability Indicator (ASI)**.

![Perturbations-Faithfulness und Attribution Stability Indicator (ASI) im Vergleich](/assets/img/insights/dissertation/perturbation-and-asi.svg "Abbildung 3 — Quantitative Prüftore für zeitliche Attributionen: (A) Perturbations-Faithfulness misst, ob das Ersetzen hoch relevanter Fenster durch realistische Referenzen die Modellkonfidenz deutlich stärker senkt als zufälliges Maskieren; (B) der Attribution Stability Indicator (ASI) prüft, ob Relevanzspitzen unter geringfügigem Rauschen stabil auf demselben Signalmotiv bleiben.")

Ein zentrales Ergebnis dieser Forschung betrifft die **Wahl des Perturbations-Referenzwerts (Baseline)**. Werden hoch bewertete Zeitfenster naiv durch Nullen ersetzt, entstehen künstliche Sprungkanten im kontinuierlichen Signal – Out-of-Distribution-Artefakte, die Faltungsnetze fälschlich als neue Störung interpretieren. Erst strukturierte Referenzen wie **lokaler Mittelwert**, **lineare Interpolation**, **Invertierung** oder **Teilsequenz-Tausch** trennen echte Modellabhängigkeit von synthetischen Störeffekten.

Gleichzeitig schützt der **ASI** davor, instabilen Erklärungen zu vertrauen. Durch geringfügiges, fachlich plausibles Signalrauschen (`x + ε₁`, `x + ε₂`), das die Vorhersage selbst unverändert lässt, misst ASI, ob eine Erklärungsmethode verlässlich dasselbe physikalische Motiv markiert oder aufgrund verrauschter Gradienten unkontrolliert über die Zeitachse springt:

| Prüfdimension | Zentrale Forschungsfrage | Nutzen in unseren Beratungsprojekten |
| --- | --- | --- |
| Perturbations-Faithfulness | Sinkt die Modellkonfidenz erwartungsgemäß, wenn hoch relevante Zeitfenster durch realistische Referenzen ersetzt werden? | Schützt Ihr Team vor trügerischen, ungeprüften Post-hoc-Heatmaps |
| Attributionsstabilität (ASI) | Bleiben Erklärungen unter geringfügigen, fachlich plausiblen Signalvariationen konsistent? | Trennt echte gelernte Signalmuster von instabilen Gradienten-Artefakten |
| Visuelle Kodierung | Wie lassen sich Relevanzen über einzelne Kurven und große Datensätze hinweg verzerrungsfrei darstellen? | Dense-Pixel-Ansichten und abgestimmte Linienkodierungen verhindern Fehlinterpretationen |

In unseren Modell-Audits bei Merowech Solutions übertragen wir genau diesen Prüfstandard auf **tabellarische ebenso wie auf sequenzielle Machine-Learning-Systeme**: Keine Erklärungsoberfläche geht ohne quantitative Verifikation in den Betrieb.

## 3. Attributionen („Warum?“) und Counterfactuals („Was-wäre-wenn?“) vereinen

Attributionen zeigen, *wohin* ein Modell blickt – welche Zeitabschnitte oder Merkmalsfenster eine Klassifikation am stärksten beeinflusst haben. In Technik, Qualitätswesen und Fachbereichen zählt jedoch ebenso der kontrastive Gegenbeweis: ***Welche minimale, fachlich realistische Änderung des Verlaufs würde die Modellentscheidung umkehren?***

![Kombinierte Attributions- und Counterfactual-Analyse zur Unterscheidung valider Modelle und Clever-Hans-Shortcuts](/assets/img/insights/dissertation/attribution-plus-counterfactual.svg "Abbildung 4 — Kombination aus Attribution und Counterfactual am Beispiel eines Anomaliedetektors (p(Anomaly) = 0,94): In Case A treffen beide Erklärungen exakt auf den realen Defekt (t = 175–245); in Case B genügt das Glätten eines Messstart-Artefakts (t = 5–40) für den Klassenwechsel, während der eigentliche Fehler unangetastet bleibt – ein entlarvter Clever-Hans-Shortcut.")

Das konkrete Diagnosebeispiel in Abbildung 4 verdeutlicht diesen Mehrwert für einen Klassifikator, der auf einer `300`-Schritte-Sensorkurve mit einem klaren Defekt zwischen `t = 175` und `t = 245` **Anomaly (`p = 0,94`)** meldet:

1. **Case A — Fachlich konsistentes Modell:** Das Attributionsband markiert genau `t = 175–245`, und das minimale Counterfactual `x′` glättet ausschließlich diese Störschwingung – wodurch `p(Anomaly)` von `0,94` auf `0,42` (*Normal*) fällt. Beide Sichten bestätigen das physikalische Muster und machen sichtbar, ab welcher Amplitudenreduktion die Entscheidungsschwelle unterschritten wird.
2. **Case B — Entlarvter *Clever-Hans*-Shortcut:** Die Messung enthält denselben physikalischen Defekt bei `t = 175–245`, weist aber zusätzlich eine kleine Kalibrierungsstufe am Aufzeichnungsstart (`t = 5–40`) auf. Hier konzentriert sich die Attribution auf `t = 5–40`, und ein Counterfactual, das lediglich diesen Startbereich begradigt, kippt das Urteil auf *Normal* (`p = 0,39`), obwohl der reale Fehler unverändert vorliegt. Reine Testgenauigkeit hätte diese Scheinkorrelation nie aufgedeckt.

Damit Counterfactuals über Laborbenchmarks hinaus belastbar bleiben, formuliert die Dissertation vier Qualitätskriterien, die wir konsequent in Audit- und Entwicklungsprojekten anlegen:

- **Validität:** Die angepasste Zeitreihe `x′` überquert zuverlässig die Entscheidungsgrenze zur gewünschten Zielklasse.
- **Nähe & Sparsamkeit:** Änderungen bleiben amplitudenseitig minimal und auf ein kompaktes Zeitfenster begrenzt.
- **Plausibilität:** Die erzeugte Kurve bleibt glatt, physikalisch konsistent und im realistischen Datenbereich.
- **Handlungsorientierung:** Fachexperten können die Veränderung unmittelbar gegen reale Prozess- und Toleranzgrenzen abgleichen.

Modulare Algorithmen und Benchmarks aus diesem Themenfeld stehen unter [counterfactual-explanations-for-time-series](https://github.com/visual-xai-for-time-series/counterfactual-explanations-for-time-series) sowie [visual-explanations-on-time-series](https://github.com/visual-xai-for-time-series/visual-explanations-on-time-series) offen bereit.

## 4. Von lokalen Einzelprüfungen zu globaler Visual Analytics

Die isolierte Betrachtung einzelner Beispiele bricht zusammen, sobald tausende Produktionszyklen oder medizinische Messreihen auditiert werden sollen. Ein seltener Shortcut, der nur 3 % einer Schicht betrifft, bleibt beim Durchblättern einzelner Kurven nahezu unsichtbar. Durch die Verknüpfung **globaler 2D-Projektionen** mit **Dense-Pixel-Attributionsmatrizen** ([dense-time-series-attributions](https://github.com/visual-xai-for-time-series/dense-time-series-attributions)) und lokalen Einzelansichten schlägt die Dissertation die Brücke zwischen Datensatzskalierung und Detailtiefe.

![Koordinierte Local-to-Global Visual Analytics aus 2D-Projektion, Dense-Pixel-Matrix und lokaler Detaildiagnose](/assets/img/insights/dissertation/local-to-global-visual-analytics.svg "Abbildung 5 — Local-to-Global-Analyse über 1.200 Testzyklen: (1) Die 2D-Projektion aller Attributionsprofile macht ein Fehlcluster (n = 38) sichtbar; (2) die Dense-Pixel-Matrix entlarvt darin einen durchgehenden vertikalen Relevanzstreifen bei t = 15–45; (3) der Detailblick auf Zyklus #14 bestätigt einen Schicht-Anlaufspike als gemeinsame Ursache.")

In einem typischen Modell-Audit ermöglicht dieser Verbund eine systematische Ursachensuche in drei Schritten:

1. **Globale Modellstrategien kartieren:** Die zweidimensionale Projektion von `1.200` Attributionsprofilen gruppiert Zyklen danach, *wie* das Modell sie bewertet – und grenzt neben regulären Gut- und Fehlerstrategien ein kompaktes **Fehlcluster (`n = 38`)** ab.
2. **Gemeinsame Muster per Dense-Pixel-Matrix erkennen:** Indem jeder Zyklus dieses `38`-Elemente-Clusters als dichte Pixelzeile übereinanderliegt, werden `11.400` Zeitpunkte auf einen Blick vergleichbar. Ein ausgeprägter vertikaler Terrakotta-Streifen bei `t = 15–45` zeigt sofort, dass alle `38` Fehlklassifikationen auf dasselbe Zeitfenster zurückgehen.
3. **Ursache lokal verifizieren:** Ein Klick auf den repräsentativen **Zyklus #14** blendet das lokale Attributionsband samt Counterfactual-Verlauf ein und bestätigt einen Anlauf-Kalibrierungsspike zu Schichtbeginn, der gezielt bereinigt werden kann.

## 5. Wie diese Forschung unsere Mandate bei Merowech Solutions stärkt

Während die Zeitreihenklassifikation in der Dissertation als anspruchsvolles Prüffeld diente, prägt die zugrunde liegende Methodik – **quantitative XAI-Validierung, kontrastives Counterfactual-Auditing und nutzerzentrierte Visual Analytics** – heute unsere gesamte Beratungspraxis in Data Science und Machine Learning:

- **Predictive Maintenance & Akustik-/Schwingungsdiagnostik:** Validierung tiefer und Shapelet-basierter Sensorklassifikatoren mittels Perturbations- und ASI-Checks, damit Instandhaltungsteams Alarme sicher auf echten Verschleiß statt auf Sensor-Drift oder Prüfstandsresonanzen zurückführen.
- **Energielast-, Bedarfs- & tabellarisches operatives ML:** Auditierung von Gradient-Boosted-Trees und neuronalen Prognosemodellen mit kombinierten Attributionen und realistischen *What-If*-Counterfactuals zur Aufdeckung saisonaler Data Leakages.
- **Regulierte Entscheidungssysteme & EU-AI-Act-Reife:** Konzeption prüffähiger visueller Diagnosewerkzeuge und dokumentierter Audit-Prozesse, die technische Modellprüfung mit fachlicher Human-in-the-Loop-Kontrolle verbinden.

### Primärquellen & Open-Source-Ressourcen

- **Dissertation im Volltext (KOPS, Universität Konstanz):** [Visual Explainable AI for Time Series Classification: The potential of attributions and counterfactuals](https://kops.uni-konstanz.de/entities/publication/4e108aaf-2cf9-4cfb-bc98-2730b512880b/full)
- **Forschungsportal & Interaktive Übersichten:** [time-series-xai.dbvis.de](https://time-series-xai.dbvis.de/)
- **Open-Source GitHub-Organisation:** [github.com/visual-xai-for-time-series](https://github.com/visual-xai-for-time-series)
- **Ergänzender empirischer Vergleich (Merowech Solutions):** [Post-hoc-Erklärungen vs. Interpretable by Design für Zeitreihen](/de/insights/post-hoc-vs-interpretable-by-design-zeitreihen-xai/)
