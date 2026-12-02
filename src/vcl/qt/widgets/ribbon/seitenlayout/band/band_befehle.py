"""Baustein „Seitenlayout“ für ``Befehle`` (``vcl/qt/widgets/menues/befehle/befehlsliste.py``): setzt die feinen Teile zusammen.

Aktionen und Klappen stehen in ``vcl/qt/widgets/ribbon/seitenlayout/aktionen``, feste Werte und Zustände Qt-frei in
``writer/werkzeugleisten/seitenlayout/aktionen``."""
from __future__ import annotations

from vcl.qt.widgets.ribbon.seitenlayout.aktionen import SeitenlayoutAktionen, SeitenlayoutKlappen
from writer.werkzeugleisten.seitenlayout.aktionen import SeitenlayoutWerte, SeitenlayoutZustaende


class SeitenlayoutBandBefehle(SeitenlayoutAktionen, SeitenlayoutZustaende, SeitenlayoutKlappen, SeitenlayoutWerte):
    pass
