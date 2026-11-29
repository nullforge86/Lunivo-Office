# Aufbau und aktueller Quellcode

Diese Seite beschreibt die Paketstruktur im Branch `umbau/baum-einsortiert`. Die Importgrenzen sind in `werkzeuge/pruefungen/architektur_grenze.py` festgelegt und werden zur Laufzeit über `src/framework/pruefung/importe.py` überwacht. Die Schichtentrennung befindet sich noch im Umbau; vorhandene Übergangsausnahmen sind keine dauerhaften Schnittstellen.

## Schichten

- `src/core/`: Qt-freies Dokumentmodell, Bearbeitung, Layout und Ausgabe.
- `src/framework/`: Anwendungsschnittstellen, Sitzungen und Dokumentverwaltung.
- `src/filter/`: Dateiformatverarbeitung.
- `src/system/`: systemnahe Dienste und Ressourcen.
- `src/writer/`: fachliche Writer-Funktionen und Werkzeugleisten.
- `src/vcl/`: Oberflächenbausteine und Plattformanbindung; Qt-Code unter `src/vcl/qt/`.

## Oberfläche

- [Aufbau des Bandes](aufbau-band.md)
- [Aufbau der Optionen](aufbau-optionen.md)
- [Baukasten der Oberfläche](../entwicklung/baukasten.md)

## Quellcode

- Registerdefinitionen: `src/system/ressourcen/register.json`; Zusammenbau: `src/writer/werkzeugleisten/plan.py`.
- Optionen: `src/vcl/qt/widgets/dialoge/optionen.py`.
- Dokumentmodell: `src/core/dokument/dokument.py`.
- Bearbeitung: `src/core/bearbeitung/bearbeitungssitzung.py`.
- Layout: `src/core/layout/drucklayout/seitenlayout.py`.
- Rendering: `src/core/layout/drucklayout/ausgabe/seite/seitenrenderer.py`.
- Dokumentansicht: `src/vcl/qt/widgets/dokumentansicht/ansicht/dokument_ansicht.py`.
- Editor-Anbindung: `src/vcl/qt/widgets/dokumentansicht/bearbeitung/`.
- Laden und Speichern: `src/framework/dokumentverwaltung/dateizugriff/modell_laden.py` und `modell_speichern.py`; Formatverarbeitung unter `src/filter/`.
- Fenster und Dokumentsynchronisierung: `src/vcl/qt/fenster/fenster/programmfenster.py` und `dokument_sync.py`.
- KI-Funktionen: `src/writer/funktionen/ki/`; Qt-Anbindung: `src/vcl/qt/eingabe/ki_dienst.py`.

Weitere Informationen: [Layout-Schicht](layout-schicht.md) und [Projektaufbau](../README.md).

## Historischer Stand

Die früheren Pfade `core/document`, `core/editing`, `core/rendering`, `adapter/qt` und `src/lunivo_writer` beschreiben nicht den aktuellen Projektbaum. Der frühere QTextDocument-Kompatibilitätspfad ist keine Beschreibung der aktiven Kernarchitektur. Historische Layout-Entwicklungsstände sind in der Layout-Dokumentation gesondert gekennzeichnet.
