"""Baustein „Diagrammtools“ für ``Befehle`` (siehe ``vcl/qt/widgets/menues/befehle/befehlsliste.py``): setzt die feinen Teile zusammen.

Anschluss ans Framework, Ereignisse, Aktionen und Klappen stehen je in einer eigenen Datei. Die übrigen ``diagramm…``-Befehle liegen noch in
``vcl/qt/fenster/befehle/kontextreiter/diagrammtools.py`` und werden nach und nach hierher überführt; dieser Baustein steht in ``Befehle`` vor ihnen."""
from __future__ import annotations

from vcl.qt.widgets.ribbon.diagramm.aktionen import DiagrammAktionen, DiagrammKlappen, DiagrammTabelle
from writer.werkzeugleisten.diagramm.aktionen import DiagrammEreignisse
from writer.werkzeugleisten.diagramm.band import DiagrammAnschluss


class DiagrammBandBefehle(DiagrammAktionen, DiagrammKlappen, DiagrammTabelle, DiagrammEreignisse, DiagrammAnschluss):
    pass
