"""Baustein „Tabellentools“ für ``Befehle`` (siehe ``vcl/oberflaeche/fenster/fenster/befehlsliste.py``): setzt die feinen Teile zusammen.

Aktionen, Zustände und Klappen stehen je in einer eigenen Datei dieses Ordners; nutzt ``_tab`` aus ``TabellenBefehle``."""
from __future__ import annotations

from vcl.oberflaeche.widgets.ribbon.tabellentools.aktionen import TabellenToolsAktionen
from vcl.oberflaeche.widgets.ribbon.tabellentools.klappen import TabellenToolsKlappen
from vcl.oberflaeche.widgets.ribbon.tabellentools.zustaende import TabellenToolsZustaende


class TabellenToolsBandBefehle(TabellenToolsAktionen, TabellenToolsZustaende, TabellenToolsKlappen):
    """Alle Befehle des Reiters „Tabellenlayout“."""
    pass
