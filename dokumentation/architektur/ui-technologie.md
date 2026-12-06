# UI-Technologie

Lunivo Office ist ein Desktop-Programm aus **Python 3.12 und PySide6 (Qt Widgets)**. HTML, JavaScript, CSS oder WebEngine kommen nicht vor. Qt steht nur in `src/vcl/oberflaeche/`.

## Bausteine

| Bereich | Technik | Ort |
|---|---|---|
| Fenster, Dialoge, Seitenleisten | Qt Widgets (`QMainWindow`, `QDialog`, `QWidget`) im Raster (`RasterLayout` auf `QGridLayout`) | `vcl/oberflaeche/fenster/`, `vcl/oberflaeche/widgets/dialoge/`, `vcl/oberflaeche/widgets/seitenleisten/` |
| Dokumenttext | Qt-freies `Dokument` mit `Bearbeitungssitzung`; Schreibmarke, Auswahl und Eingabe über die eigene Zeichenfläche | `core/dokument`, `core/bearbeitung`, `vcl/oberflaeche/widgets/dokumentansicht/` |
| Seitenansicht | `LayoutEngine` setzt die Seiten, `DokumentRenderer` zeichnet sie über `RasterZiel`; Qt zeigt nur das fertige Bild | `core/layout/drucklayout/`, `vcl/oberflaeche/widgets/dokumentansicht/ansicht/dokument_ansicht.py` |
| Registerband | Aufbau aus `system/ressourcen/register.json` und `writer/werkzeugleisten/reiter/`; Befehle gehen über `writer` an das `framework` | `vcl/oberflaeche/widgets/ribbon/`, `writer/werkzeugleisten/` |
| Gemeinsame Bausteine | Knöpfe, Haken, Optionen, Felder, Rahmen, Menüs, Maße, Farben | `vcl/oberflaeche/widgets/bausteine/`, [baukasten.md](../entwicklung/baukasten.md) |
| Aussehen hell/dunkel | Stil „Fusion“ mit `QPalette`; Stile nur über Rollen, nicht über eigene Stylesheets in Funktionsdateien | `vcl/oberflaeche/widgets/bausteine/farben/thema/thema.py` |
| Symbole | zuerst die eigene Familie Lunivo Hybrid (farbige SVG-Dateien, 32er-Raster, je hell und dunkel); ohne Hybrid-Entsprechung ein Strichsymbol im 24er-Raster aus `symbole.json` oder dem Lucide-Katalog, Strich `STRICH` = 1,4. Einzelheiten in [Symbolsystem](../konzepte/symbolsystem/konzept.md) | `vcl/oberflaeche/widgets/bausteine/symbole/bauteile/` (`symbole.py`, `symbole_hybrid.py`), `ressourcen/icons/` |
| Hilfe- und Infotexte | Markdown mit `QTextBrowser.setMarkdown` (nur Anzeige) | `system/ressourcen/handbuch.md` |
| Formen, Diagramme, SmartArt, WordArt | Geometrie und Zeichnung aus dem Kern, Qt für Einfügen und Bedienung | `core/objekte/`, `core/diagramme/`, `vcl/oberflaeche/rendering/` |
| Drucken und PDF | Vektor-PDF des Kerns (`PdfZiel`), Druck über dieses PDF | `filter/pdf/`, `vcl/oberflaeche/drucken/` |
| Hintergrundarbeit | KI-Aufrufe laufen in `QThreadPool`/`QRunnable`, Ergebnisse kommen über Qt-Signale zurück | `vcl/oberflaeche/eingabe/ki/`, `framework/ki/` |

## Dateiformate

DOCX, ODT, RTF und TXT liest und schreibt Lunivo selbst (`src/filter/`), ohne fremde Programme. DOTX, DOCM und FODT werden nur gelesen, PDF und PNG gibt es nur als Export. Die Einzelheiten stehen in [speichern.md](../benutzerhandbuch/speichern.md). Eigene Daten wie Textbausteine speichert Lunivo als JSON ohne Markup, die Einstellungen ebenfalls in einer JSON-Datei (`system/konfiguration/speicher.py`, unter Linux `~/.config/lunivo/einstellungen.json`).

## Abhängigkeiten

`PySide6-Essentials`, `-Addons`, `-Pdf`, `python-docx`, `lxml`, `uharfbuzz`, `freetype-py`, `pillow`, `pyphen`, `pypdf` und `msoffcrypto-tool`, nachzulesen in `requirements.txt` und `pyproject.toml`. Gestartet wird mit `python3 main.py` oder `./skripte/starten.sh`.

## Schichten

Aufrufe gehen `vcl/oberflaeche → writer → framework → core`, zurück kommt alles nur über das `framework`. Die Ordnerübersicht steht in [README.md](../README.md), alle Module, Klassen und Funktionen in [interne-funktionen.md](../entwicklung/interne-funktionen.md).
