"""Baustein „Zwischenablage und Bearbeiten“ für ``Befehle`` (siehe ``vcl/qt/widgets/menues/befehle/befehlsliste.py``): setzt die feinen Teile zusammen."""
from __future__ import annotations

from writer.werkzeugleisten.bearbeiten.band import BearbeitenAnschluss
from vcl.qt.widgets.ribbon.bearbeiten.aktionen import AuswahlAktionen
from vcl.qt.widgets.ribbon.bearbeiten.aktionen import BearbeitenKlappen
from writer.werkzeugleisten.bearbeiten.aktionen import SuchAktionen
from vcl.qt.widgets.ribbon.bearbeiten.aktionen import ZwischenablageAktionen


class BearbeitenBandBefehle(ZwischenablageAktionen, AuswahlAktionen, SuchAktionen, BearbeitenKlappen, BearbeitenAnschluss):
    pass
