"""Baustein „Zwischenablage und Bearbeiten“ für ``Befehle`` (siehe ``vcl/qt/fenster/fenster/befehlsliste.py``): setzt die feinen Teile zusammen."""
from __future__ import annotations

from writer.werkzeugleisten.bearbeiten import BearbeitenAnschluss, SuchAktionen
from vcl.qt.widgets.ribbon.bearbeiten.auswahl_aktionen import AuswahlAktionen
from vcl.qt.widgets.ribbon.bearbeiten.klappen import BearbeitenKlappen
from vcl.qt.widgets.ribbon.bearbeiten.zwischenablage_aktionen import ZwischenablageAktionen


class BearbeitenBandBefehle(ZwischenablageAktionen, AuswahlAktionen, SuchAktionen, BearbeitenKlappen, BearbeitenAnschluss):
    pass
