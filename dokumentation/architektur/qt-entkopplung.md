# Qt-Entkopplung des Dokumentenkerns

Dokumentmodell, Bearbeitung, Textsatz, Seitenlayout und Ausgabe kommen ohne Qt aus. PySide6 ist nur noch für die Oberfläche da und taucht ausschließlich in `src/vcl/qt/` auf. Den Zustand eines Dokuments hält weder ein `QTextDocument` noch ein `QTextCursor` oder ein `QTextEdit`.

## Weg eines Dokuments

```text
filter/<format>  →  core/dokument (Dokument)  →  core/bearbeitung (Bearbeitungssitzung)
                                     ↓
                    core/textsatz + core/formatierung/schrift (HarfBuzz, FreeType)
                                     ↓
                    core/layout/drucklayout (LayoutEngine)  →  ausgabe/ (DokumentRenderer)
                                     ↓
          RasterZiel (Pixelbild für die Zeichenfläche)   PdfZiel (PDF, Druck)
```

| Schritt | Ort | Aufgabe |
|---|---|---|
| Modell | `core/dokument/dokument.py` (`Dokument`) | Absätze, Formate, Abschnitte, Kopf- und Fußzeilen, Tabellen, Objekte, Noten |
| Bearbeitung | `core/bearbeitung/sitzung/bearbeitungssitzung.py` (`Bearbeitungssitzung`) | Eingabe, Format, Tabellen, Objekte, Suchen, Zwischenablage, Verlauf |
| Textsatz | `core/textsatz/` (`TextLayoutEngine`), `core/formatierung/schrift/engine.py` (`HarfBuzzEngine`) | Messen, Formen, Zeilenumbruch, Bidi, Tabstopps |
| Seitenlayout | `core/layout/drucklayout/engine.py` (`LayoutEngine`), `core/layout/seitenumbruch/` (`Seitenplan`) | Abschnitte, Spalten, Tabellen, Fußnoten, Kopf- und Fußzeilen, Objekte, Textumfluss |
| Ausgabe | `core/layout/drucklayout/ausgabe/` (`DokumentRenderer`, `RenderBackend`) | Zeichenanweisungen je Seite; `rasterziel.py` und `pdfziel.py` setzen sie um |
| Dateiformate | `filter/docx`, `odt`, `rtf`, `txt`, `pdf`, `xlsx` | lesen und schreiben direkt das `Dokument` |

Die Oberfläche bekommt das Dokument selbst nie in die Finger. `vcl/qt` meldet Eingaben an `writer`, `writer` ruft Befehle des `framework` auf, und das `framework` ändert den Kern und gibt unveränderliche Zustandsbeschreibungen zurück. Die Zeichenfläche (`vcl/qt/widgets/dokumentansicht/ansicht/dokument_ansicht.py`) zeigt das fertige Seitenbild und reicht Maus und Tastatur weiter. `kern_editor.py` im Nachbarordner `bearbeitung/` macht aus Bandbefehlen Framework-Aufrufe.

Bildschirm, PDF und Druck arbeiten mit denselben Layoutdaten. Gedruckt wird das Vektor-PDF des Kerns (`vcl/qt/drucken/drucken.py`), und die PDF-Datei schreibt `filter/pdf/pdf_ausgabe.py`.

## Regeln und Wächter

`core` importiert nur `core` und niemals Qt. Maße sind Bildpunkte bei 96 dpi, und y wächst nach unten (`core/geometrie/`). Jedes Qt außerhalb von `vcl/qt` ist ein Verstoß, auch wenn es über Umwege hereinkommt, etwa über dynamische Importe, Typannotationen oder Re-Exporte.

Geprüft wird das von `werkzeuge/pruefungen/architektur_grenze.py` anhand des Syntaxbaums. Beim Programmstart wacht zusätzlich `framework/pruefung/importe.py` über die Importe.

## Offene Altlast

In `werkzeuge/pruefungen/architektur_grenze_stand.json` zählt die Sperre noch, was nicht sauber ist: Importe an der Paket-Tür vorbei, veränderbare Werte an Framework-Schnittstellen, offene Schnittstellen (`object`/`Any`), einige dynamische Importe und ein paar Richtungsfehler (`filter → framework`, `vcl → filter`). Qt-Importe außerhalb von `vcl/qt` gibt es keine mehr. Jede dieser Zahlen darf nur kleiner werden.
