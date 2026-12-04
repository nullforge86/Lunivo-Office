"""Baustein „Tabellenstil“ für ``Befehle`` (siehe ``vcl/qt/fenster/fenster/befehlsliste.py``): setzt die feinen Teile zusammen.

Aktionen, Zustände, Klappen und Felder stehen je in einer eigenen Datei dieses Ordners; nutzt ``_tab`` aus ``TabellenBefehle``."""
from __future__ import annotations

from vcl.qt.widgets.ribbon.tabellenstil.aktionen import TabellenStilAktionen
from vcl.qt.widgets.ribbon.tabellenstil.felder import TabellenStilFelder
from vcl.qt.widgets.ribbon.tabellenstil.klappen import TabellenStilKlappen
from vcl.qt.widgets.ribbon.tabellenstil.zustaende import TabellenStilZustaende


class TabellenStilBandBefehle(TabellenStilAktionen, TabellenStilZustaende, TabellenStilKlappen, TabellenStilFelder):
    pass
