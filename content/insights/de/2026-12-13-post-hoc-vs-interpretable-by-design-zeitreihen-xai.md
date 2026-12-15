---
title: Post-hoc-Erklärungen vs. Interpretable by Design für Zeitreihen
subtitle: Ein empirischer Vergleich am industriellen FordA-Datensatz – zu abweichenden Attributionen, Grenzen von Counterfactuals, Perturbations-Checks, Concept Bottleneck Models (CBMs) und dem Trade-off zwischen Genauigkeit und Erklärbarkeit.
date: 2026-12-13
date_label: DEZ 2026
read_time: 11 MIN LESEZEIT
topic: EXPLAINABLE AI × ZEITREIHEN
tags: Explainable AI, Machine Learning, Data Science, Time Series
slug: post-hoc-vs-interpretable-by-design-zeitreihen-xai
alt_slug: post-hoc-vs-interpretable-by-design-time-series-xai
---

Tiefe neuronale Netze erreichen auf industriellen, medizinischen und operativen Zeitreihen hohe Prognose- und Klassifikationsgüten – doch das Rohsignal verbirgt das *Warum*. Wenn Teams ein Modell im Betrieb verantworten oder auditieren müssen, stehen zwei grundlegend verschiedene Wege zur Wahl: **ein trainiertes Black-Box-Modell nachträglich erklären (Post-hoc-XAI)** oder **die Architektur so gestalten, dass ihre Entscheidungslogik von Grund auf transparent ist (Interpretable by Design)**.

![Konzeptvergleich zwischen Post-hoc-Erklärung und Interpretable by Design](/assets/img/insights/forda/two-routes-posthoc-vs-bydesign.png "Abbildung 1: Zwei architektonische Wege zur Erklärbarkeit – Post-hoc-Verfahren nähern eine trainierte Black Box nachträglich an, während Interpretable-by-Design-Modelle ihre Begründung direkt mit der Vorhersage liefern.")

In diesem Fachbeitrag vergleiche ich beide Ansätze empirisch anhand von **FordA**, einem realen industriellen Benchmark zur Klassifikation von Motorgeräuschen aus dem UCR Time Series Archive, und zeige, wie **Domänenkonzepte und Concept Bottleneck Models (CBMs)** die Lücke zwischen Rohsignalen und fachlicher Nachvollziehbarkeit schließen.

:::callout Kernaussage: Nach Tragweite entscheiden
Prüfen Sie bestehende Black-Box-Modelle nachträglich mittels Post-hoc-Verfahren – und verifizieren Sie stets die Faithfulness dieser Erklärungen. Wo operative, sicherheitskritische oder regulatorische Konsequenzen hoch sind, lohnt sich die Investition in von Grund auf interpretierbare Modelle wie domänenbasierte Concept Bottlenecks.
:::

## 1. Warum Zeitreihen XAI erschweren – und das Beispiel FordA

Anders als bei Bildern oder Texten erschließt sich die Bedeutung roher Zeitreihen-Schwingungen für Menschen nicht auf den ersten Blick. Relevante Signale können in einzelnen Zeitpunkten, in mehrschrittigen Verlaufsformen, über mehrere Sensorkanäle hinweg oder rein im **Frequenzspektrum** liegen. Zudem stammen die meisten gängigen XAI-Methoden ursprünglich aus Computer Vision und NLP – ihre Übertragbarkeit auf zeitliche Daten muss deshalb kritisch geprüft werden.

### Der industrielle Datensatz FordA im Detail

Für einen realitätsnahen Vergleich ohne synthetische Spielzeugdaten nutze ich **FordA**, einen etablierten Industrie-Benchmark aus der **IEEE-WCCI-2008-Challenge** (kuratiert im **UCR Time Series Classification Archive**, Dau et al., 2019):

- **Industrielle Aufgabenstellung:** Jede Aufnahme erfasst akustische bzw. Schwingungs-Messungen eines Fahrzeug-Subsystems im regulären Betrieb mit geringem Hintergrundrauschen (im Unterschied zum Begleitdatensatz *FordB*, dessen Testdaten unter verrauschten Betriebsbedingungen erfasst wurden). Die binäre Aufgabe besteht darin zu erkennen, ob ein bestimmtes Symptom vorliegt.
- **Signalstruktur:** Jede Zeitreihe ist eine univariate Sequenz aus **`T = 500`** aufeinanderfolgenden, äquidistanten Messwerten, die per z-Normalisierung auf Mittelwert `0` und Standardabweichung `1` skaliert sind.
- **Aufteilung & Klassenbalance:** Der Datensatz umfasst **`3.601` Trainingsaufnahmen** (`1.846` Klasse 1 ≈ `51,3 %`; `1.755` Klasse 2 ≈ `48,7 %`) sowie **`1.320` ausbalancierte Testaufnahmen** (mit ~`52 %` Mehrheitsanteil – genau dieser Anteil erklärt den späteren `52 %`-Kollaps bei starker Perturbation). Da das Archiv die Zustände `-1` und `1` kodiert, ohne offenzulegen, welches Vorzeichen „Symptom vorhanden“ bedeutet, bezeichne ich die beiden Klassen neutral als **Klasse 1** und **Klasse 2**.
- **Warum FordA ein ehrlicher Härtetest für XAI ist:** Mit bloßem Auge lassen sich Klasse 1 und Klasse 2 in den Rohkurven nicht unterscheiden. Da die Schwingungen nicht phasenstarr ausgerichtet sind, erreicht eine logistische Regression direkt auf den Rohwerten lediglich **`49 %`** (Zufallsniveau). Erst das **mittlere Leistungsspektrum** legt den Unterschied offen: einen leicht verschobenen Hauptpeak nahe **`~0,04` Zyklen pro Schritt** sowie unterschiedliche Nebenenergie zwischen **`0,05` und `0,11` Zyklen pro Schritt** – eine anspruchsvolle Ausgangslage für punktbasierte Zeitbereichs-XAI.

![Beispielaufnahmen und mittleres Frequenzspektrum von FordA](/assets/img/insights/forda/forda-signal-spectrum.png "Abbildung 2: Rohe FordA-Motorgeräusche (links) wirken visuell kaum unterscheidbar, während das gemittelte Leistungsspektrum (rechts) systematische Frequenzunterschiede bei ca. 0,04 sowie 0,05–0,11 Zyklen pro Schritt zeigt.")

## 2. Zwei orthogonale Dimensionen: Erklärungstyp und Route

Entsprechend der Taxonomie in *Explainable AI for Time Series Classification* (Theissler et al., 2022) richten sich Zeitreihen-Erklärungen auf **Zeitpunkte** (Attributionen, Attention, mehrkanalige Relevanzen), **Teilsequenzen** (SAX-Muster, Shapelets, Teilsequenz-Prototypen) oder **ganze Instanzen** (Merkmals-Zusammenfassungen, Prototypen, Counterfactuals). Darüber hinaus können Erklärungen auf Ebene **menschlich definierter Domänenkonzepte** ansetzen und so eine Brücke zwischen Rohsignalen und Ingenieurwissen schlagen.

![Taxonomie der Erklärungstypen für Zeitreihen: Zeitpunkte, Teilsequenzen und Instanzen](/assets/img/insights/forda/taxonomy-explanation-types.png "Abbildung 3: Konzeptuelle Übersicht der Erklärungstypen für Zeitreihen – auf Ebene einzelner Zeitpunkte, zusammenhängender Teilsequenzen oder ganzer Instanzen (Theissler et al., 2022).")

Entscheidend ist: Der Erklärungs-*Typ* (was gezeigt wird) ist unabhängig von der *Route* (wie verlässlich die Erklärung das Modell abbildet):

| Erklärungstyp | Post-hoc-Route (nachträglich erklären) | Interpretable by Design (eingebaute Logik) |
| --- | --- | --- |
| Zeitpunkte | Integrated Gradients | Selten / offene Forschung |
| Teilsequenzen | TS-MULE auf Zeitsegmenten | Shapelet-Regeln |
| Instanzen | Native-Guide-Counterfactuals | ProSeNet-Prototypen |
| Konzepte | TCAV & Post-hoc-Konzeptprüfung | Concept Bottleneck Models (CBMs) |

## 3. Post-hoc-Erklärungen auf einem 1D-CNN

Als Black-Box-Referenz trainiere ich ein dreischichtiges 1D-Convolutional Neural Network (CNN) auf FordA. Das untersuchte Modell erzielt **86 % Testgenauigkeit** (`83–87 %`, Mittelwert `85 %` über drei Trainingsläufe).

### Widersprüchliche Attributionen für dieselbe Vorhersage

Erklärt man eine einzelne sichere Testvorhersage (`Klasse 1`, `p = 1.00`) mit drei etablierten Post-hoc-Verfahren – **Saliency** (`|gradient|`), **Integrated Gradients** und **Occlusion** (25-Schritte-Fenster) –, liefern alle drei Methoden deutlich abweichende Schwerpunkte:

- **Saliency** markiert nahezu jede Schwingung über die gesamte Aufnahme hinweg.
- **Integrated Gradients** hebt einzelne, über das Signal verstreute Zeitpunkte hervor.
- **Occlusion** bündelt Relevanz in breiteren Blöcken nahe dem Start sowie um Schritt `200`.

![Vergleich von Saliency, Integrated Gradients und Occlusion auf einer FordA-CNN-Vorhersage](/assets/img/insights/forda/forda-three-attributions.png "Abbildung 4: Drei Post-hoc-Attributionsverfahren für exakt dieselbe 1D-CNN-Vorhersage (Klasse 1, p = 1.00) betonen unterschiedliche Zeitabschnitte der Schwingung.")

### Grenzen von Counterfactuals bei Frequenzaufgaben

Auch instanzbasierte *Was-wäre-wenn*-Erklärungen stoßen bei spektralen Signalen an Grenzen. Erzeugt man nach **Native Guide** ein Counterfactual – indem ausgehend vom nächstgelegenen Trainingsbeispiel der Klasse 2 das Fenster mit der höchsten Integrated-Gradients-Relevanz schrittweise kopiert wird –, müssen **`381` von `500` Zeitschritten** ersetzt werden, um die Entscheidung gerade auf `p(Klasse 2) = 0.52` zu kippen.

Über `100` sicher klassifizierte Testaufnahmen der Klasse 1 liegt der Median bei **`381` Schritten** (mittlere 50 %: `300–450`, Spanne `141–500`). Ein Gegenbeispiel, das drei Viertel des gesamten Signals überschreibt, liefert Fachexperten keinen handlungsleitenden Hinweis.

![Native-Guide-Counterfactual auf FordA mit 381 ersetzten von 500 Zeitschritten](/assets/img/insights/forda/forda-counterfactual.png "Abbildung 5: Ein Counterfactual nach Native Guide muss 381 von 500 Zeitschritten ersetzen, damit das 1D-CNN knapp in Richtung Klasse 2 wechselt (p = 0.52).")

### Perturbations-Faithfulness – und Modellfragilität

Da visuelle Karten leicht täuschen, prüfe ich die Faithfulness quantitativ über alle `1.320` Testaufnahmen (Schlegel et al., 2019): Zeitschritte werden nach Attribution sortiert, die wichtigsten `k %` auf null gesetzt und die resultierende Testgenauigkeit mit **zufälligem Entfernen** verglichen.

- Bereits bei **`1 %` Entfernung** (`5` Zeitschritte) fällt die Genauigkeit unter **Integrated Gradients** von **`86 %` auf `69 %`** – gegenüber `84 %` beim Zufalls-Baseline, `83 %` bei **Occlusion** und `86 %` bei **Saliency**.
- Nur Integrated Gradients identifiziert somit tatsächlich tragende Signalpunkte, während Saliency und Occlusion im Schnitt schlechter abschneiden als zufälliges Maskieren (im Einklang mit Ismail et al., 2020).
- **Wichtige Einschränkung:** Ab etwa `10 %` entfernter Werte kollabiert das CNN unter *jeder* Methode – einschließlich Zufallsentfernung und Ersetzen durch einen lokalen Mittelwert – auf eine konstante Ein-Klassen-Vorhersage (`52 %`). Wie Baer et al. (2025) zeigen, spiegeln Perturbationskurven bei fragilen Modellen ab diesem Punkt eher Klassen-Kollaps als Erklärungsqualität wider.

![Perturbations-Faithfulness-Kurve für Integrated Gradients, Occlusion, Saliency und Zufall auf FordA](/assets/img/insights/forda/forda-perturbation-faithfulness.png "Abbildung 6: Perturbationsprüfung über alle 1.320 FordA-Testreihen. Zwischen 1 % und 5 % entferntem Signal senkt nur Integrated Gradients die Genauigkeit deutlich schneller als zufälliges Maskieren.")

Meine Post-hoc-Toolbox – von Gradientenverfahren (**Integrated Gradients**) über Perturbationstests (**Occlusion**), segmentierte Surrogate (**TS-MULE**), Counterfactuals (**Native Guide**) bis hin zur **Post-hoc-Konzeptprüfung** wie **TCAV** (Testing with Concept Activation Vectors, Kim et al., 2018), um zu testen, ob latente Repräsentationen auf Fachkonzepte ansprechen – lässt sich flexibel auf jedes trainierte Modell anwenden und bewahrt volle Vorhersagegüte. Doch wie Cynthia Rudin (2019) betont, bleibt eine nachträgliche Erklärung stets nur eine Näherung der Black Box.

## 4. Interpretable by Design: Das Modell selbst ist die Erklärung

Bei von Grund auf interpretierbaren Architekturen ist der Entscheidungsweg selbst für Menschen direkt prüfbar. Zentrale Mechanismen auf Zeitreihen sind **Shapelet-Distanzen** (Abgleich mit gelernten Teilsequenz-Mustern), **gelernte Prototypen** (Vergleich mit repräsentativen Gesamtverläufen wie bei **ProSeNet**), **additive Trend- und Saisonalitäts-Zerlegung** (explizite Strukturblöcke wie bei **N-BEATS**, ergänzt durch Variablenauswahl wie im **Temporal Fusion Transformer**) sowie **Concept Bottleneck Models (CBMs)**.

![Konzeptgrafik für Interpretable-by-Design-Zeitreihenmodelle: Shapelet-Distanz, gelernter Prototyp sowie Trend- und Saisonblöcke](/assets/img/insights/forda/bydesign-concepts.png "Abbildung 7: Drei strukturelle Interpretable-by-Design-Prinzipien für Zeitreihen – Abgleich eines lokalisierten Shapelets (links), Ähnlichkeit zu einer gelernten Prototyp-Sequenz (Mitte) oder additive Zerlegung in Trend- und Saisonkomponenten (rechts).")

Um den Trade-off zwischen Genauigkeit und Transparenz einer minimalen Musterregel auf FordA konkret zu messen, prüfe ich eine einzelne **100-Schritte-Shapelet-Regel** (Ye & Keogh, 2009 – ausgewählt aus rund `2.000` Kandidaten der Längen `25`, `50` und `100` aus `30` Trainingsaufnahmen, bewertet auf `300`):

> Liegt die z-normalisierte euklidische Distanz zum gelernten 100-Schritte-Shapelet unter `0.68`, prognostiziere **Klasse 2**, andernfalls **Klasse 1**.

![Einzelne 100-Schritte-Shapelet-Regel im Vergleich zu 1-Nearest-Neighbour auf FordA](/assets/img/insights/forda/forda-shapelet-vs-nn.png "Abbildung 8: Eine einzige nachvollziehbare 100-Schritte-Shapelet-Regel erzielt 78 % Testgenauigkeit (oben), verglichen mit 67 % für 1-Nearest-Neighbour (unten) und 86 % für das 1D-CNN.")

- **1D-CNN (Black Box):** `86 %` Testgenauigkeit (`85 %` Mittelwert über drei Läufe)
- **Einzelne Shapelet-Regel (By Design):** `78 %` Testgenauigkeit – ein Abstand von **acht Prozentpunkten**
- **1-Nearest-Neighbour:** `67 %` Testgenauigkeit (nur grobe Ähnlichkeit auf den Rohkurven)
- **Logistische Regression auf Rohwerten:** `49 %` Testgenauigkeit (Zufallsniveau)

Um diese acht Prozentpunkte ohne Verlust an Nachvollziehbarkeit zu schließen, braucht es gezieltes Domänen-Engineering – bei frequenzbasierten Daten wie FordA bieten sich **interpretierbare spektrale Merkmale** oder **Concept Bottlenecks** an. Gleichzeitig gilt: Nicht jede eingebaute Modellkomponente ist automatisch selbsterklärend; wie Jain & Wallace (2019) zeigen, ersetzen ungeprüfte Attention-Gewichte keine validierte Erklärung.

### Concept Bottleneck Models (CBMs) und Domänenkonzepte

Statt Fachexperten `500` einzelne Schwingungswerte zuzumuten, zerlegen **Concept Bottleneck Models (CBMs)** (Koh et al., 2020) die Vorhersage in eine explizite zweistufige Architektur `x -> c -> y`: Die erste Stufe überführt das Rohsignal `x` in eine kompakte Menge **menschlich definierter, verständlicher Konzepte** `c`; erst die zweite, transparente Stufe (etwa eine sparse lineare Gewichtung oder ein flacher Entscheidungsbaum) berechnet die Zielvorhersage `y` *ausschließlich* aus diesen Konzeptwerten.

Bei Industrie- und Sensordaten wie FordA übersetzen Bottleneck-Konzepte rohe Verläufe in vertraute Ingenieurbegriffe – etwa **Verschiebung des dominanten Spektralpeaks** (nahe `~0,04` Zyklen pro Schritt), **Energie in sekundären Oberwellen-Bändern** (`0,05–0,11` Zyklen pro Schritt), **Stabilität der Amplitudenhüllkurve**, **Basislinien-Drift** oder **transiente Impulshäufigkeit**.

CBMs bieten zwei starke Vorteile in der Praxis, erfordern jedoch auch zwei sorgfältige Prüfungen:

- **Testzeit-Interventionen durch Fachexperten:** Da die Zwischenschicht `c` klare fachliche Bedeutung trägt, können Ingenieure oder Mediziner einen erkannten Konzeptwert zur Laufzeit prüfen, korrigieren und sofort sehen, wie sich die Endentscheidung `y` anpasst – Erklärbarkeit wird zur interaktiven Steuerung.
- **Konzept-Supervision & Extraktoren:** Klassische CBMs benötigen Konzept-Annotationen im Training (oder fachlich validierte Signal-Extraktoren, etwa spektrale Deskriptoren bzw. unüberwachte Konzepterkennung mit Experten-Review).
- **Absicherung gegen Concept Leakage:** Wie Mahinpei et al. (2021) nachweisen, können kontinuierliche Konzept-Aktivierungen unbemerkt zusätzliche Rohsignal-Informationen durchschleusen – und so Black-Box-Shortcuts am Bottleneck vorbeischmuggeln, sofern sie nicht gezielt geprüft oder eingeschränkt werden.

## 5. Nach Tragweite entscheiden: Post-hoc vs. By Design

| Kriterium | Post-hoc-Erklärungen | Interpretable by Design |
| --- | --- | --- |
| Faithfulness | Näherungsweise | Durch Konstruktion gegeben |
| Genauigkeit | Volle State-of-the-Art-Güte | Möglicher Trade-off ohne Domänen-Features/-Konzepte |
| Flexibilität | Auf jedes trainierte Modell anwendbar | Modellspezifische Architektur |
| Evaluierung | Perturbations-Checks (ohne Ground Truth) | Direkte Inspektion & Intervention am Modell |
| Besonders geeignet für | Auditing bestehender Black-Box-Modelle | Kritische & regulierte Entscheidungen |

In meiner freiberuflichen Beratungspraxis bei Merowech Solutions übersetze ich diese Erkenntnisse in drei Leitlinien:

1. **Bestehende Modelle post-hoc auditieren – aber quantitativ absichern:** Verlassen Sie sich niemals auf eine einzelne Heatmap, sondern kombinieren Sie Integrated Gradients, TS-MULE, TCAV-Konzeptprüfungen oder Counterfactuals mit Perturbationstests und Shortcut-Prüfungen.
2. **Bei hoher Entscheidungstragweite in interpretierbare Designs investieren:** Verbinden Sie domänengerechte Repräsentationen – wie **Concept Bottleneck Models (CBMs)**, spektrale Konzepte, Trend-/Saisonalitäts-Blöcke oder Prototyp-Merkmale – mit klaren Entscheidungsregeln.
3. **Verifizierte Hybride aufbauen:** Kombinieren Sie Concept-Bottleneck-, Prototyp- oder Zerlegungsmodelle mit gezielten Leakage- und Post-hoc-Checks, Ground-Truth-Benchmarks sowie visuellen Evaluationen gemeinsam mit Ihren Fachexperten.

### Ausgewählte Literatur & Ressourcen

- **Visual-XAI-Forschungsportal & Demos:** [time-series-xai.dbvis.de](https://time-series-xai.dbvis.de/)
- **Taxonomie:** A. Theissler, F. Spinnato, U. Schlegel, R. Guidotti — *Explainable AI for Time Series Classification: A Review, Taxonomy and Research Directions*, IEEE Access, 2022.
- **Perturbationsevaluierung:** U. Schlegel, H. Arnout, M. El-Assady, D. Oelke, D. A. Keim — *Towards a Rigorous Evaluation of XAI Methods on Time Series*, ICCV Workshop, 2019.
- **Zeitreihen-Surrogate:** U. Schlegel, D. L. Vo, D. A. Keim, D. Seebacher — *TS-MULE: Local Interpretable Model-Agnostic Explanations for Time Series Forecast Models*, AIMLAI @ ECML PKDD, 2021.
- **Konzepte & CBMs:** B. Kim et al. (ICML 2018, *TCAV*); P. W. Koh et al. (ICML 2020, *Concept Bottleneck Models*); A. Mahinpei et al. (2021, *Promises and Pitfalls of Black-Box Concept Learning Models*).
- **Weitere zitierte Arbeiten:** Ye & Keogh (KDD 2009, Shapelets); Simonyan et al. (ICLRW 2014, Saliency); Zeiler & Fergus (ECCV 2014, Occlusion); Sundararajan et al. (ICML 2017, Integrated Gradients); Ming et al. (KDD 2019, ProSeNet); Rudin (Nature Machine Intelligence 2019); Jain & Wallace (NAACL 2019); Dau et al. (JAS 2019, UCR Archive); Oreshkin et al. (ICLR 2020, N-BEATS); Ismail et al. (NeurIPS 2020); Lim et al. (IJF 2021, TFT); Delaney et al. (ICCBR 2021, Native Guide); Baer, Isel Grau, Zhang & Van Gorp (xAI 2025).
