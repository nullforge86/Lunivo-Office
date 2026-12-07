# Projektaufbau

Lunivo Office ist eine Desktop-Anwendung, die mit Python 3.12 und PySide6 (Qt Widgets) entwickelt wird. Eine Weboberfläche gibt es nicht.

Aus dem Quellcode lässt sich Lunivo mit `python3 main.py` oder `./skripte/starten.sh` starten. Nach der Installation steht der Befehl `lunivo-writer` zur Verfügung. Der zugehörige Einstiegspunkt `vcl.oberflaeche.fenster.app:main` ist in der `pyproject.toml` definiert.

Die Datei `main.py` fügt das Verzeichnis `src/` zum Python-Suchpfad hinzu und startet anschließend `vcl/oberflaeche/fenster/app.py`. Sie dient ausschließlich dem Programmstart und enthält keine Dokumentlogik.

## Architekturübersicht

![Architektur: Oberfläche, Schreibhilfen, Dokumentbearbeitung, Layout und Darstellung sowie Dateien und Dienste mit ihren Beziehungen](../ressourcen/bilder/architektur.png)

## Schichten unter `src/`

```text
src/
  core/            Dokumentenkern mit dem maßgeblichen Dokumentmodell
    dokument/        Modell `Dokument`, Abschnitte, Kopf- und Fußzeilen, Formate
    bearbeitung/     `Bearbeitungssitzung`: Eingabe, Formatierung, Tabellen, Objekte, Bearbeitungsverlauf
    auswahl/, text/, suche/, listen/, formatierung/, formatvorlagen/
    tabellen/        Tabellenmodell, Zeilen, Zellen, Tabellenformat
    objekte/         Formen, SmartArt, WordArt, Anordnung
    diagramme/       Diagrammdaten, Typen, Achsen, Legenden, Formatierung
    textsatz/        Schnittstelle für den Textsatz (Zeilenumbruch, Bidi, Schriftmaße)
    layout/          `drucklayout/` (`LayoutEngine`, Seitenlayout, Ausgabe über ein Zeichen-Backend), `seitenumbruch/`
    geometrie/       Maße in Bildpunkten (96 dpi), Rechtecke, Pfade
    korrektur/       Rechtschreibung, Grammatik, Silbentrennung, Wörterbücher, Sprache
    referenzen/, verzeichnisse/, aenderungsverfolgung/
  framework/       Anwendungsschicht und zentrale Schnittstelle zum Dokumentenkern
    befehle/         öffentliche Dokumentbefehle nach Funktionsbereich (ansicht, bearbeiten, datei, diagramm, felder, ki, kopffuss, korrektur, objekte, ueberpruefen, verweise)
    dokumentverwaltung/  dateizugriff/ (Laden, Speichern, `sicher_schreiben.py`, Formatliste), ausgabe/, dokumentpflege/ (Bausteine, Vorlesen, Wiederherstellung), integrationen/ (LanguageTool)
    sitzungen/, ereignisse/, schnittstellen/ (Schnittstellenverträge und neutrale Datentypen in `datentypen/`)
    anbindung/       eigenes Paket mit öffentlicher Schnittstelle für jeden Dienst
    ki/              anbieter/, chat/, dienst/, suche/
    serienbriefe/    Datenquellen, Platzhalter, Erstellung
    zeichnen/        neutrale Zeichenbeschreibungen
  filter/          Formatumwandlung: docx/, odt/, rtf/, txt/, pdf/ (nur Export), xlsx/ (kleine Tabellenblätter)
  system/          betriebssystemabhängige Funktionen
    pfade/           zentrale Verwaltung der Programmpfade
    plattform/       Protokollierung, Prozesse, Dateisperren, Sprachausgabe
    konfiguration/   Speicherung der Einstellungen als JSON-Datei
    dateisystem/, daten/
    ressourcen/      `handbuch.md`, `register.json`, `bausteine_standard.json`, `vorlagenmuster.json`, `daten/`
  writer/          Steuerung des Writers; ordnet Bedienaktionen den Framework-Befehlen zu
    werkzeugleisten/ Registerband: `reiter/`, `gruppen/`, `plan.py` und ein Ordner je Funktionsbereich
    kontextmenues/   Kontext-Reiter für Bilder, Tabellen und Text
    funktionen/      Funktionen (ansicht, bearbeiten, ki, kopffuss, korrektur, objekte)
    anbindung/       Anbindung an die Framework-Dienste
    hauptfenster/, werte/, formatierungswerkzeuge/, referenzwerkzeuge/, serienbriefwerkzeuge/, ueberpruefung/, vorlagenkatalog/
  pdf/             Grundstruktur der Steuerschicht des PDF-Editors, entsprechend `writer/`
  praesentation/   Grundstruktur der Steuerschicht des Präsentationseditors, entsprechend `writer/`
  vcl/             Darstellung
    oberflaeche/     Fenster und Bedienelemente
      fenster/         `app.py`, Programmfenster (`fenster/`), Dateiaktionen (`dateien/`), Bandbefehle (`befehle/hauptreiter`, `befehle/kontextreiter`)
      widgets/         bausteine/ (Baukasten), ribbon/, menues/ (Backstage, Dropdowns), dialoge/, dokumentansicht/, seitenleisten/, statusleiste/, objektwerkzeuge/
      rendering/       Darstellung von Formen, Diagrammen, SmartArt, WordArt und Textfeldern
      eingabe/         KI- und Korrekturdienste der Oberfläche, Barrierefreiheit
      drucken/, schrift/
ressourcen/        Symbole (`icons/`: `lunivo-hybrid/`, `symbole.json`, `symbolkatalog.json`), Programmbilder (`symbole/varianten/`), Bilder, Schriftarten
dokumentation/     benutzerhandbuch/, architektur/, entwicklung/, konzepte/
installationspakete/  PyInstaller-Spezifikation und Anleitungen für Linux, Windows und macOS
skripte/           `starten.sh`, `schrift-holen.sh`, `stimme-holen.sh`
```

## Richtung der Abhängigkeiten

```text
Benutzereingabe → vcl/oberflaeche → writer (bzw. pdf, praesentation) → framework → core
core → framework (Zustand, Ereignis) → writer → vcl/oberflaeche (Darstellung)
```

Jedes Paket stellt seine öffentliche Schnittstelle in der jeweiligen `__init__.py` über `__all__` bereit.

## Einstiegspunkte

- **Banddefinition:** `src/system/ressourcen/register.json`. Die einzelnen Reiter befinden sich unter `src/writer/werkzeugleisten/reiter/`. Der Zusammenbau erfolgt in `src/writer/werkzeugleisten/reiterplan/plan.py`. Die Kontext-Reiter liegen unter `src/writer/kontextmenues/`.
- **Darstellung des Bands:** `src/vcl/oberflaeche/widgets/ribbon/` enthält `band_leiste.py` und die Ordner der einzelnen Funktionsbereiche. Die zugehörigen Befehle befinden sich unter `src/vcl/oberflaeche/fenster/befehle/`.
- **Programmfenster:** `src/vcl/oberflaeche/fenster/fenster/programmfenster.py`. Die Synchronisierung zwischen Dokument, Registerband und Statusleiste übernimmt `dokument_sync.py` im selben Verzeichnis.
- **Dokumentfenster:** Die Zeichenfläche befindet sich in `src/vcl/oberflaeche/widgets/dokumentansicht/ansicht/dokument_ansicht.py`. Für die Bedienung ist `src/vcl/oberflaeche/widgets/dokumentansicht/bearbeitung/kern_editor.py` zuständig.
- **Baukasten der Oberfläche:** `src/vcl/oberflaeche/widgets/bausteine/`. Von hier kommen Knöpfe, Felder, Rahmen, Menüs, Maße und Farben.
- **Laden und Speichern:** `src/framework/dokumentverwaltung/dateizugriff/` mit den Dateien `modell_laden.py`, `modell_speichern.py` und `sicher_schreiben.py`. Die Verarbeitung der einzelnen Dateiformate befindet sich unter `src/filter/`.
- **Optionen:** `src/vcl/oberflaeche/widgets/dialoge/optionen/optionen.py` und `optionen_seiten/`.
- **Integriertes Handbuch:** `src/system/ressourcen/handbuch.md`.

## Oberfläche und Darstellung

Die Oberfläche besteht aus Qt Widgets; HTML, JavaScript, CSS oder WebEngine kommen nicht vor. Hell und Dunkel laufen über den Stil „Fusion“ mit `QPalette`. Symbole stammen zuerst aus der eigenen Familie Lunivo Hybrid, sonst aus den Strichsymbolen (siehe [Symbolsystem](konzepte/symbolsystem/konzept.md)). KI-Aufrufe laufen im Hintergrund und melden ihre Ergebnisse über Qt-Signale zurück.

Die Layout-Schicht in `src/core/layout/` verteilt das `Dokument` auf Seiten und verändert es dabei nie:

| Teil | Ort | Aufgabe |
|---|---|---|
| Seitenplan | `seitenumbruch/` | Bereiche mit Blattgröße, Rändern und Spalten |
| Gesamtlauf | `drucklayout/` (`LayoutEngine`) | Absätze, Tabellen, Fußnoten, Kopf- und Fußzeilen, Objekte, Schreibmarke |
| Ausgabe | `drucklayout/ausgabe/` (`DokumentRenderer`) | Zeichenanweisungen je Seite für Bildschirm, PDF und Druck |

Zeichenfläche, PDF-Export und Druck verwenden dasselbe Layoutergebnis.

## Optionale Erweiterungen

Lunivo läuft auch ohne diese Zusätze. Sie werden getrennt installiert und liegen außerhalb des Projektordners.

| Erweiterung | Wofür | Einrichtung |
|---|---|---|
| **LanguageTool** | zusätzliche Grammatikprüfung über „Gründlich prüfen“ | LanguageTool samt Java in den Unterordner `languagetool/` des Anwendungsdatenordners legen (siehe [Speicherorte](benutzerhandbuch/einstellungen.md#speicherorte)) |
| **Piper-Stimmen** | aufgenommene Stimmen zum Vorlesen, offline | `./skripte/stimme-holen.sh` |
| **Leseschriften** | OpenDyslexic, Lexend, Atkinson Hyperlegible | `./skripte/schrift-holen.sh`, nur für deinen Benutzer |
| **Argos Translate** | Übersetzen ohne Internet | das optionale Python-Extra `offline` und passende Sprachpakete |
| **Ollama** | KI-Aufgaben mit einem lokalen Modell | Ollama und ein Modell installieren, dann in Lunivo auswählen |
| **Dokumentensuche** | eigene Dokumente als Quellen im KI-Chat | in den KI-Einstellungen im Reiter „Dokumente“ Ordner freigeben |
| **Online-KI** | Korrektur, Vorschläge und Übersetzung | Anbieter und API-Schlüssel in den KI-Einstellungen eintragen |

LanguageTool läuft als eigener Prozess auf deinem Rechner und schickt den Text nirgendwohin. Bei Online-KI geht der Text an den gewählten Anbieter. Die beiden Skripte (Linux) zeigen vor dem Herunterladen, was sie holen und wohin; mit `--weg` entfernen sie es wieder.

## Abhängigkeiten und Plattformen

- **Pakete:** Die benötigten Python-Pakete sind in `pyproject.toml` definiert. `requirements.txt` enthält dieselben Abhängigkeiten für `./skripte/starten.sh` und pip. Mit `uv sync --frozen --extra dev` lässt sich die in `uv.lock` festgelegte Entwicklungsumgebung reproduzieren. Qt wird über die Pakete `PySide6-Essentials`, `PySide6-Addons` und `PySide6-Pdf` eingebunden.
- **Python:** Das Projekt verwendet Python 3.12. Auch die Installationspakete werden mit dieser Version erstellt.
- **Installationspakete:** Der GitHub-Actions-Workflow `.github/workflows/build-installers.yml` erstellt Debian-Pakete, Windows-Installationsprogramme, macOS-Abbilder und portable Archive. Weitere Informationen stehen unter [installationspakete/README.md](../installationspakete/README.md).
- **Protokollierung:** Fehler beim Laden, Speichern und Prüfen werden in `logs/lunivo.log` im Zwischenspeicherverzeichnis des Benutzers festgehalten. Zuständig dafür ist `system/plattform/protokoll.py`.

---

[Zurück zur README](../README.md)
