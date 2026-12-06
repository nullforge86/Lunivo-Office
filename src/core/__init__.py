"""Qt-unabhängiger Kern von Lunivo: Dokumentmodell, Bearbeitung, Geometrie, Textsatz, Seitenlayout und Ausgabe.

Regel (Architektur, siehe ``dokumentation/architektur/qt-entkopplung.md``): ``core`` importiert nur ``core``, nie PySide6, PyQt oder Qt-Datentypen,
weder im Code noch in öffentlichen Schnittstellen, auch nicht über Zwischenmodule. Kein Qt-Dokumentmodell, kein Qt-Textlayout, kein Qt-Rückfallweg.
Abhängigkeitsrichtung der Anwendung: ``vcl/oberflaeche → writer → framework → core``; innerhalb von ``core``: dokument → bearbeitung → textsatz → layout → ausgabe.
Technische Durchsetzung: ``werkzeuge/pruefungen/architektur_grenze.py`` (statisch, auch transitiv) und der Importwächter ``framework/pruefung/importe.py``."""


__all__ = [
    "document",
    "geometry",
    "textlayout",
    "editing",
    "layout",
    "rendering",
]
