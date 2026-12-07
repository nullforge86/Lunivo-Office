"""Baustein „Tabellenstil“ für ``Befehle`` (siehe ``vcl/oberflaeche/fenster/fenster/befehlsliste.py``): setzt die feinen Teile zusammen.

Aktionen, Zustände, Klappen und Felder stehen je in einer eigenen Datei dieses Ordners; nutzt ``_tab`` aus ``TabellenBefehle``."""
from __future__ import annotations

from vcl.oberflaeche.widgets.ribbon.tabellenstil.aktionen import TabellenStilAktionen
from vcl.oberflaeche.widgets.ribbon.tabellenstil.felder import TabellenStilFelder
from vcl.oberflaeche.widgets.ribbon.tabellenstil.klappen import TabellenStilKlappen
from vcl.oberflaeche.widgets.ribbon.tabellenstil.zustaende import TabellenStilZustaende


class TabellenStilBandBefehle(TabellenStilAktionen, TabellenStilZustaende, TabellenStilKlappen, TabellenStilFelder):
    """Alle Befehle des Reiters „Tabellenstil“."""
    pass
