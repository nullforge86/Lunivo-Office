"""Baustein „Seitenhintergrund“ für ``Befehle`` (``vcl/oberflaeche/fenster/fenster/befehlsliste.py``): setzt die feinen Teile zusammen.

Aktionen und Klappen stehen in ``vcl/oberflaeche/widgets/ribbon/seitenhintergrund/aktionen``, Zustände und die Wasserzeichen-Regel Qt-frei in
``writer/werkzeugleisten/seitenhintergrund``."""
from __future__ import annotations

from vcl.oberflaeche.widgets.ribbon.seitenhintergrund.aktionen import SeitenhintergrundAktionen
from vcl.oberflaeche.widgets.ribbon.seitenhintergrund.klappen import SeitenhintergrundKlappen
from writer.werkzeugleisten.seitenhintergrund import SeitenhintergrundZustaende


class SeitenhintergrundBandBefehle(SeitenhintergrundAktionen, SeitenhintergrundZustaende, SeitenhintergrundKlappen):
    """Alle Befehle des Reiters „Seitenhintergrund“."""
    pass
