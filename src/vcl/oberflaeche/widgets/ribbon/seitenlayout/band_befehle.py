"""Baustein „Seitenlayout“ für ``Befehle`` (``vcl/oberflaeche/fenster/fenster/befehlsliste.py``): setzt die feinen Teile zusammen.

Aktionen und Klappen stehen in ``vcl/oberflaeche/widgets/ribbon/seitenlayout/aktionen``, feste Werte und Zustände Qt-frei in
``writer/werkzeugleisten/seitenlayout``."""
from __future__ import annotations

from vcl.oberflaeche.widgets.ribbon.seitenlayout.aktionen import SeitenlayoutAktionen
from vcl.oberflaeche.widgets.ribbon.seitenlayout.klappen import SeitenlayoutKlappen
from writer.werkzeugleisten.seitenlayout import SeitenlayoutWerte, SeitenlayoutZustaende


class SeitenlayoutBandBefehle(SeitenlayoutAktionen, SeitenlayoutZustaende, SeitenlayoutKlappen, SeitenlayoutWerte):
    """Alle Befehle des Reiters „Seitenlayout“."""
    pass
