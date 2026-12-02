# Projektaufbau

Lunivo Office ist eine Desktop-Anwendung, die mit Python 3.12 und PySide6 (Qt Widgets) entwickelt wird. Eine Weboberfläche gibt es nicht. Das frühere Paket `lunivo_writer` ist nicht mehr Bestandteil des Projekts.

Aus dem Quellcode lässt sich Lunivo mit `python3 main.py` oder `./skripte/starten-qt.sh` starten. Nach der Installation steht der Befehl `lunivo-writer` zur Verfügung. Der zugehörige Einstiegspunkt `vcl.qt.fenster.app:main` ist in der `pyproject.toml` definiert.

Die Datei `main.py` fügt das Verzeichnis `src/` zum Python-Suchpfad hinzu, aktiviert den Importwächter (`framework/pruefung/importe.py`) und startet anschließend `vcl/qt/fenster/app.py`. Sie dient ausschließlich dem Programmstart und enthält keine Dokumentlogik.

## Schichten unter `src/`

```text
src/
  core/            Qt-freier Dokumentenkern mit dem maßgeblichen Dokumentmodell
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
    pruefung/        Prüfung der Schichtengrenzen und Überwachung der Importe
  filter/          Qt-freie Formatumwandlung: docx/, odt/, rtf/, txt/, pdf/ (nur Export), xlsx/ (kleine Tabellenblätter)
  system/          betriebssystemabhängige Funktionen
    pfade/           zentrale Verwaltung der Programmpfade
    plattform/       Protokollierung, Prozesse, Dateisperren, Sprachausgabe
    konfiguration/   Speicherung der Einstellungen als JSON-Datei
    dateisystem/, daten/
    ressourcen/      `handbuch.md`, `register.json`, `bausteine_standard.json`, `vorlagenmuster.json`, `daten/`
  writer/          Qt-freie Steuerung des Writers; ordnet Bedienaktionen den Framework-Befehlen zu
    werkzeugleisten/ Registerband: `reiter/`, `gruppen/`, `plan.py` und ein Ordner je Funktionsbereich
    kontextmenues/   Kontext-Reiter für Bilder, Tabellen und Text
    funktionen/      Qt-freie Funktionen (ansicht, bearbeiten, ki, kopffuss, korrektur, objekte)
    anbindung/       Anbindung an die Framework-Dienste
    hauptfenster/, werte/, formatierungswerkzeuge/, referenzwerkzeuge/, serienbriefwerkzeuge/, ueberpruefung/, vorlagenkatalog/
  pdf/             Grundstruktur der Steuerschicht des PDF-Editors, entsprechend `writer/`
  praesentation/   Grundstruktur der Steuerschicht des Präsentationseditors, entsprechend `writer/`
  vcl/             Darstellung
    rendering/       Qt-freie Schnittstellen für die Darstellung (`seitenlayout/`)
    qt/              einziger Bereich mit Qt-Abhängigkeiten
      fenster/         `app.py`, Programmfenster (`fenster/`), Dateiaktionen (`dateien/`), Bandbefehle (`befehle/hauptreiter`, `befehle/kontextreiter`)
      widgets/         bausteine/ (Baukasten), ribbon/, menues/ (Backstage, Dropdowns), dialoge/, dokumentansicht/, seitenleisten/, statusleiste/, objektwerkzeuge/
      rendering/       Darstellung von Formen, Diagrammen, SmartArt, WordArt und Textfeldern
      eingabe/         KI- und Korrekturdienste der Oberfläche, Barrierefreiheit
      drucken/, schrift/
ressourcen/        Symbole (`icons/`: `lunivo-hybrid/`, `symbole.json`, `symbolkatalog.json`), Programmbilder (`symbole/varianten/`), Bilder, Schriftarten
dokumentation/     benutzerhandbuch/, architektur/, entwicklung/, konzepte/
werkzeuge/         pruefungen/ (Architekturprüfung und weitere Prüfwerkzeuge), erstellung/ (Inventar, Bildschirmfotos, .deb), symbole/, kompatibilitaetspruefer/
installationspakete/  PyInstaller-Spezifikation und Anleitungen für Linux, Windows und macOS
skripte/           `starten-qt.sh`, `schrift-holen.sh`, `stimme-holen.sh`
```

## Richtung der Abhängigkeiten

```text
Benutzereingabe → vcl/qt → writer (bzw. pdf, praesentation) → framework → core
core → framework (Zustand, Ereignis) → writer → vcl/qt (Darstellung)
```

Qt wird ausschließlich innerhalb von `vcl/qt/` verwendet. Alle übrigen Schichten (`core`, `framework`, `filter`, `system`, `writer`, `pdf`, `praesentation` und `vcl/rendering`) arbeiten unabhängig von Qt.

Für die Abhängigkeiten zwischen den Schichten gelten feste Regeln. Der Dokumentenkern (`core`) importiert ausschließlich eigene Module. Das Framework darf auf `core`, `filter` und `system` zugreifen.

Die Steuerschichten `writer`, `pdf` und `praesentation` verwenden ausschließlich das Framework, die Systemschicht und den Qt-freien Teil von `vcl`. Ein direkter Zugriff auf `core` oder `filter` ist nicht vorgesehen. Auch zwischen den drei Editoren gibt es keine gegenseitigen Importe.

Jedes Paket definiert seine öffentliche Schnittstelle in der jeweiligen `__init__.py` über `__all__`. Andere Pakete importieren ausschließlich über diese Schnittstelle und greifen nicht direkt auf einzelne Dateien innerhalb des Pakets zu.

Die Einhaltung dieser Regeln wird durch `werkzeuge/pruefungen/architektur_grenze.py` geprüft. Das Werkzeug analysiert den Syntaxbaum des Quellcodes und berücksichtigt dabei auch indirekte Abhängigkeiten.

Bereits bekannte Verstöße sind in `werkzeuge/pruefungen/architektur_grenze_stand.json` erfasst. Ihre Anzahl darf sich nur verringern (`--stand-senken`). Zusätzlich überwacht `framework/pruefung/importe.py` die Importe während der Programmausführung.

## Einstiegspunkte

- **Banddefinition:** `src/system/ressourcen/register.json`. Die einzelnen Reiter befinden sich unter `src/writer/werkzeugleisten/reiter/`. Der Zusammenbau erfolgt in `src/writer/werkzeugleisten/plan.py`. Die Kontext-Reiter liegen unter `src/writer/kontextmenues/`.
- **Darstellung des Bands in Qt:** `src/vcl/qt/widgets/ribbon/` enthält `band_leiste.py` und die Ordner der einzelnen Funktionsbereiche. Die zugehörigen Befehle befinden sich unter `src/vcl/qt/fenster/befehle/`.
- **Programmfenster:** `src/vcl/qt/fenster/fenster/programmfenster.py`. Die Synchronisierung zwischen Dokument, Registerband und Statusleiste übernimmt `dokument_sync.py` im selben Verzeichnis.
- **Dokumentfenster:** Die Zeichenfläche befindet sich in `src/vcl/qt/widgets/dokumentansicht/ansicht/dokument_ansicht.py`. Für die Bedienung ist `src/vcl/qt/widgets/dokumentansicht/bearbeitung/kern_editor.py` zuständig.
- **Baukasten der Oberfläche:** `src/vcl/qt/widgets/bausteine/`. Die zugehörigen Regeln sind in [baukasten.md](entwicklung/baukasten.md) beschrieben.
- **Laden und Speichern:** `src/framework/dokumentverwaltung/dateizugriff/` mit den Dateien `modell_laden.py`, `modell_speichern.py` und `sicher_schreiben.py`. Die Verarbeitung der einzelnen Dateiformate befindet sich unter `src/filter/`.
- **Optionen:** `src/vcl/qt/widgets/dialoge/optionen.py` und `optionen_seiten/`.
- **Integriertes Handbuch:** `src/system/ressourcen/handbuch.md`.

## Abhängigkeiten, Prüfungen, Plattformen

- **Pakete:** Die benötigten Python-Pakete sind in `pyproject.toml` definiert. `requirements.txt` enthält dieselben Abhängigkeiten für `./skripte/starten-qt.sh` und pip. Mit `uv sync --frozen --extra dev` lässt sich die in `uv.lock` festgelegte Entwicklungsumgebung reproduzieren. Qt wird über die Pakete `PySide6-Essentials`, `PySide6-Addons` und `PySide6-Pdf` eingebunden.
- **Python:** Das Projekt verwendet Python 3.12. Auch die Installationspakete werden mit dieser Version erstellt.
- **Architekturprüfung:** Die Schichtengrenzen lassen sich mit `python3 werkzeuge/pruefungen/architektur_grenze.py` prüfen. Zusätzlich steht der Git-Hook `.githooks/pre-commit` zur Verfügung. Er wird mit `git config core.hooksPath .githooks` eingerichtet.
- **Tests:** Das Verzeichnis `tests/` ist nur lokal vorhanden und nicht Bestandteil des Repositorys.
- **Installationspakete:** Der GitHub-Actions-Workflow `.github/workflows/build-installers.yml` erstellt Debian-Pakete, Windows-Installationsprogramme, macOS-Abbilder und portable Archive. Weitere Informationen stehen unter [installationspakete/README.md](../installationspakete/README.md).
- **Protokollierung:** Fehler beim Laden, Speichern und Prüfen werden in `logs/lunivo.log` im Zwischenspeicherverzeichnis des Benutzers festgehalten. Zuständig dafür ist `system/plattform/protokoll.py`.

## Weitere Dokumentation

- [Qt-Entkopplung](architektur/qt-entkopplung.md) und [Layout-Schicht](architektur/layout-schicht.md): Zusammenspiel von Dokumentmodell, Layoutberechnung und Ausgabe unabhängig von Qt.
- [UI-Technologie](architektur/ui-technologie.md): Qt Widgets, Seitendarstellung, Gestaltung der Oberfläche, Symbole und Formate.
- [Aufbau: Registerband](architektur/aufbau-band.md), [Aufbau: Optionen](architektur/aufbau-optionen.md), [Dropdown-Architektur](architektur/dropdown-architektur.md), [Dropdown-Bestand](architektur/dropdown-bestand.md).
- [Baukasten](entwicklung/baukasten.md), [Plattformen](entwicklung/plattformen.md), [Erweiterungen](entwicklung/erweiterungen.md), [Prüfung der Illustrationen](entwicklung/pruefung-illustrationen.md).
- [Interne Funktionen](entwicklung/interne-funktionen.md): Übersicht aller Module, Klassen und Funktionen unter `src/`. Sie wird mit `werkzeuge/erstellung/inventar_bauen.py` erzeugt.
- [Entstehung](entwicklung/entstehung.md), [Wohin Lunivo gehen soll](konzepte/richtung.md), [Konzept: Optionen](konzepte/konzept-optionen.md), [Symbolsystem](konzepte/symbolsystem/konzept.md), [Optimierungspotenzial](konzepte/optimierungspotenzial.md).
- Benutzerhandbuch: [Lies mich](benutzerhandbuch/liesmich.md), [Installation](benutzerhandbuch/installation.md), [Oberfläche](benutzerhandbuch/oberflaeche.md), [Lesen und Schreiben](benutzerhandbuch/lesen-und-schreiben.md), [Schreiben und Dokumente](benutzerhandbuch/schreiben-und-dokumente.md), [Tabellen und Steuerung](benutzerhandbuch/tabellen-und-steuerung.md), [Prüfung, Vorhersage und KI](benutzerhandbuch/pruefung-und-ki.md), [Einstellungen](benutzerhandbuch/einstellungen.md), [Speichern](benutzerhandbuch/speichern.md), [Dateiformate](benutzerhandbuch/formate.md).
