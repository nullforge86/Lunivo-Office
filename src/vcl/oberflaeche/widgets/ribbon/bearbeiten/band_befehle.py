"""Baustein „Zwischenablage und Bearbeiten“ für ``Befehle`` (siehe ``vcl/oberflaeche/fenster/fenster/befehlsliste.py``): setzt die feinen Teile zusammen."""
from __future__ import annotations

from writer.werkzeugleisten.bearbeiten import BearbeitenAnschluss, SuchAktionen
from vcl.oberflaeche.widgets.ribbon.bearbeiten.auswahl_aktionen import AuswahlAktionen
from vcl.oberflaeche.widgets.ribbon.bearbeiten.klappen import BearbeitenKlappen
from vcl.oberflaeche.widgets.ribbon.bearbeiten.zwischenablage_aktionen import ZwischenablageAktionen


class BearbeitenBandBefehle(ZwischenablageAktionen, AuswahlAktionen, SuchAktionen, BearbeitenKlappen, BearbeitenAnschluss):
    """Alle Befehle des Reiters „Bearbeiten“."""
    pass
