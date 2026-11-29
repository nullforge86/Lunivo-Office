# UI-Technologie

Lunivo Writer ist eine native Desktop-Anwendung mit Python 3 und PySide6/Qt Widgets.

| Bereich | Aktueller Quellcode |
|---|---|
| Fenster und Dialoge | `src/vcl/qt/fenster/`, `src/vcl/qt/widgets/dialoge/` |
| Dokumentmodell und Bearbeitung | `src/core/dokument/`, `src/core/bearbeitung/` |
| Seitenlayout und Ausgabe | `src/core/layout/drucklayout/` |
| Dokumentansicht | `src/vcl/qt/widgets/dokumentansicht/` |
| Registerband | `src/system/ressourcen/register.json`, `src/writer/werkzeugleisten/` |
| Bausteine und Menüs | `src/vcl/qt/widgets/bausteine/`, `src/vcl/qt/widgets/menues/` |
| KI | `src/framework/ki/`, `src/writer/funktionen/ki/`, `src/vcl/qt/eingabe/ki_dienst.py` |

DOCX, ODT, FODT, RTF und TXT sind Dokumentformate; PDF und PNG dienen dem Export. Siehe [Speichern](../benutzerhandbuch/speichern.md).

Der Kern bleibt Qt-frei. Für Abhängigkeiten und Übergangsausnahmen gilt die bestehende Architekturprüfung. Siehe [Projektaufbau](../README.md) und [Layout-Schicht](layout-schicht.md).

Abhängigkeiten: `pyproject.toml`, `requirements.txt`. Einstieg: `python main.py` oder installiert `lunivo-writer`.
