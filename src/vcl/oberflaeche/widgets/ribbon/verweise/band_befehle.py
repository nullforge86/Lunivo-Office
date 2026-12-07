"""Baustein „Verweise“ für ``Befehle`` (siehe ``vcl/oberflaeche/fenster/fenster/befehlsliste.py``): setzt die feinen Teile zusammen.

Anschluss ans Farmwork, Aktionen und Klappen stehen je in einer eigenen Datei dieses Ordners, jeder Dialog in seiner eigenen."""
from __future__ import annotations

from vcl.oberflaeche.widgets.ribbon.verweise.aktionen import VerweiseAktionen
from writer.referenzwerkzeuge.band import VerweiseAnschluss
from vcl.oberflaeche.widgets.ribbon.verweise.klappen import VerweiseKlappen


class VerweiseBandBefehle(VerweiseAktionen, VerweiseKlappen, VerweiseAnschluss):
    """Alle Befehle des Reiters „Verweise“."""
    pass
