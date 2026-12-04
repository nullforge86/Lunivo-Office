"""Baustein „Diagrammtools“ für ``Befehle`` (siehe ``vcl/qt/fenster/fenster/befehlsliste.py``): setzt die feinen Teile zusammen.

Anschluss ans Framework, Ereignisse, Aktionen und Klappen stehen je in einer eigenen Datei. Die übrigen ``diagramm…``-Befehle liegen noch in
``vcl/qt/fenster/befehle/kontextreiter/diagrammtools.py`` und werden nach und nach hierher überführt; dieser Baustein steht in ``Befehle`` vor ihnen."""
from __future__ import annotations

from vcl.qt.widgets.ribbon.diagramm.aktionen import DiagrammAktionen
from vcl.qt.widgets.ribbon.diagramm.klappen import DiagrammKlappen
from vcl.qt.widgets.ribbon.diagramm.tabelle import DiagrammTabelle
from writer.werkzeugleisten.diagramm import DiagrammAnschluss, DiagrammEreignisse


class DiagrammBandBefehle(DiagrammAktionen, DiagrammKlappen, DiagrammTabelle, DiagrammEreignisse, DiagrammAnschluss):
    pass
