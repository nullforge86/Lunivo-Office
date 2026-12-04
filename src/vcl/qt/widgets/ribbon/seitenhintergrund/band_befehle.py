"""Baustein „Seitenhintergrund“ für ``Befehle`` (``vcl/qt/fenster/fenster/befehlsliste.py``): setzt die feinen Teile zusammen.

Aktionen und Klappen stehen in ``vcl/qt/widgets/ribbon/seitenhintergrund/aktionen``, Zustände und die Wasserzeichen-Regel Qt-frei in
``writer/werkzeugleisten/seitenhintergrund``."""
from __future__ import annotations

from vcl.qt.widgets.ribbon.seitenhintergrund.aktionen import SeitenhintergrundAktionen
from vcl.qt.widgets.ribbon.seitenhintergrund.klappen import SeitenhintergrundKlappen
from writer.werkzeugleisten.seitenhintergrund import SeitenhintergrundZustaende


class SeitenhintergrundBandBefehle(SeitenhintergrundAktionen, SeitenhintergrundZustaende, SeitenhintergrundKlappen):
    pass
