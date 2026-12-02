# Layout-Schicht

Die Layout-Schicht verteilt das Qt-freie `Dokument` auf Seiten. Sie liegt komplett in `src/core/layout/` und liest das Modell nur, verändert es also nie.

## Bestandteile

| Teil | Ort | Aufgabe |
|---|---|---|
| Seitenplan | `core/layout/seitenumbruch/seitenplan.py` (`Seitenplan`), `seitenplatz.py` | gliedert das Dokument in Bereiche mit Blattgröße, Rändern, Spalten (auch ungleich breit) und Beginn auf neuer Seite |
| Gesamtlauf | `core/layout/drucklayout/engine.py` (`LayoutEngine`), `seitenlayout.py`, `ergebnis.py` | setzt alle Abschnitte auf Blätter und liefert das Layoutergebnis |
| Absätze | `absatzlayout.py`, `textumfluss.py` | Zeilen über den Textsatz (`core/textsatz`), Umfluss um Objekte, Silbentrennung |
| Tabellen | `tabellenlayout.py` | Zeilen über Seiten, wiederholte Kopfzeilen, verschachtelte Tabellen |
| Noten, Kopf und Fuß | `fussnotenlayout.py`, `kopf_fusslayout.py` | Fußnoten am Seitenfuß, Kopf- und Fußzeilen je Abschnitt |
| Objekte | `objektlayout.py`, `objekte.py` | Lage von Bildern, Formen und Textfeldern im Text und frei auf der Seite |
| Navigation | `navigation.py`, `schreibmarke.py` | Ort im Text zu Seite und Punkt und zurück (Schreibmarke, Klick, Auswahl) |
| Ausgabe | `ausgabe/` (`DokumentRenderer`) | Zeichenanweisungen je Seite; `rasterziel.py` fürs Bildschirmbild, `pdfziel.py` für PDF und Druck |

Layout und Zeichnen bleiben getrennt. Zeichenfläche, PDF-Export und Druck verwenden dasselbe Layoutergebnis. Einen zweiten, eigenen Seitenumbruch irgendwo daneben gibt es nicht.

## Messnetz

`werkzeuge/pruefungen/layout_messnetz.py` merkt sich für jede Testdatei die Seitenzahl und auf welcher Seite welcher Absatz steht (`festhalten`). Einen späteren Stand vergleicht es dagegen (`vergleichen`). Eine Änderung am Layout ist erst fertig, wenn dieser Vergleich keine Verschlechterung zeigt.
