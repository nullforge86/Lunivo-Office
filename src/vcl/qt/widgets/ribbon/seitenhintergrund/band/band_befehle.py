"""Baustein „Seitenhintergrund“ für ``Befehle`` (``vcl/qt/widgets/menues/befehle/befehlsliste.py``): setzt die feinen Teile zusammen.

Aktionen und Klappen stehen in ``vcl/qt/widgets/ribbon/seitenhintergrund/aktionen``, Zustände und die Wasserzeichen-Regel Qt-frei in
``writer/werkzeugleisten/seitenhintergrund/aktionen``."""
from __future__ import annotations

from vcl.qt.widgets.ribbon.seitenhintergrund.aktionen import SeitenhintergrundAktionen, SeitenhintergrundKlappen
from writer.werkzeugleisten.seitenhintergrund.aktionen import SeitenhintergrundZustaende


class SeitenhintergrundBandBefehle(SeitenhintergrundAktionen, SeitenhintergrundZustaende, SeitenhintergrundKlappen):
    pass
