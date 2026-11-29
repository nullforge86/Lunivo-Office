# Projektaufbau

Lunivo Writer ist eine native Desktop-Anwendung mit Python 3 und PySide6/Qt Widgets. Einstieg: `python main.py` oder installiert `lunivo-writer`.

## Aktuelle Schichten

| Pfad | Zuständigkeit |
|---|---|
| `src/core/` | Qt-freies Dokumentmodell, Bearbeitung, Layout und Ausgabe |
| `src/framework/` | Anwendungsschnittstellen, Sitzungen und Dokumentverwaltung |
| `src/filter/` | Dateiformate |
| `src/system/` | Systemdienste und Ressourcen |
| `src/writer/` | Writer-Funktionen und Werkzeugleisten |
| `src/vcl/` | Oberflächenbausteine und Qt-Anbindung |
| `werkzeuge/` | Entwicklungs- und Prüfwerkzeuge |
| `installationspakete/` | Installationspakete |
| `ressourcen/`, `skripte/` | Ressourcen und Hilfsskripte |

Verbindliche Importregeln: `werkzeuge/pruefungen/architektur_grenze.py`. Laufzeitwächter: `src/framework/pruefung/importe.py`. Die laufende Umstellung enthält dokumentierte Übergangsausnahmen.

Aktuelle Quellcodepfade: [Aufbau und Ist-Stand](architektur/aufbau-ist-stand.md).

## Entwicklung

Python ab 3.10; Abhängigkeiten: `pyproject.toml`, `requirements.txt`, `uv.lock`. Fehlerprüfung: `ruff check .`. Vorhandene Prüfwerkzeuge: `werkzeuge/pruefungen/`. Installationsworkflow: `.github/workflows/build-installers.yml`. Ein eigenständiger allgemeiner Prüfworkflow ist in diesem Branch nicht vorhanden. Das Vorhandensein eines Prüfskripts bedeutet nicht, dass die dazugehörigen Tests in diesem Branch automatisch ausgeführt werden.

Generierte Inventare können ältere Projektstände enthalten. Plattformen: [Plattformen](entwicklung/plattformen.md).

## Weitere Dokumentation

- [Qt-Entkopplung](architektur/qt-entkopplung.md): historischer Entwicklungsbericht.
- [Layout-Schicht](architektur/layout-schicht.md): Ziel, Schichten, Phasen, Messnetz und Stand der eigenen Layout-Schicht (Seitenplan, Absatzfluss, Display-Liste).
- [UI-Technologie](architektur/ui-technologie.md): Qt Widgets, Zeichnung der Seiten, Theme, Symbole, Formate, Abhängigkeiten.
- [Interne Funktionen](entwicklung/interne-funktionen.md): generierter Bestandsbericht mit veraltetem Stand. Wird mit `werkzeuge/erstellung/inventar_bauen.py` aus dem Quelltext erzeugt.
- [Lies mich](benutzerhandbuch/liesmich.md), [Installation](benutzerhandbuch/installation.md), [Lesen und Schreiben](benutzerhandbuch/lesen-und-schreiben.md), [Prüfung, Vorhersage und KI](benutzerhandbuch/pruefung-und-ki.md), [Schreiben und Dokumente](benutzerhandbuch/schreiben-und-dokumente.md), [Tabellen und Steuerung](benutzerhandbuch/tabellen-und-steuerung.md): Benutzerdokumentation.
- [Aufbau: Registerband](architektur/aufbau-band.md), [Aufbau: Ist-Stand](architektur/aufbau-ist-stand.md), [Aufbau: Optionen](architektur/aufbau-optionen.md), [Konzept: Optionen](konzepte/konzept-optionen.md), [Erweiterungen](entwicklung/erweiterungen.md): Aufbau und Konzepte.
- [Entstehung](entwicklung/entstehung.md) und [Wohin Lunivo gehen soll](konzepte/richtung.md): Hintergrund und Richtung.
