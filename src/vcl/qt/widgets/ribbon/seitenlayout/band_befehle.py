"""Baustein „Seitenlayout“ für ``Befehle`` (``vcl/qt/fenster/fenster/befehlsliste.py``): setzt die feinen Teile zusammen.

Aktionen und Klappen stehen in ``vcl/qt/widgets/ribbon/seitenlayout/aktionen``, feste Werte und Zustände Qt-frei in
``writer/werkzeugleisten/seitenlayout``."""
from __future__ import annotations

from vcl.qt.widgets.ribbon.seitenlayout.aktionen import SeitenlayoutAktionen
from vcl.qt.widgets.ribbon.seitenlayout.klappen import SeitenlayoutKlappen
from writer.werkzeugleisten.seitenlayout import SeitenlayoutWerte, SeitenlayoutZustaende


class SeitenlayoutBandBefehle(SeitenlayoutAktionen, SeitenlayoutZustaende, SeitenlayoutKlappen, SeitenlayoutWerte):
    pass
