"""Baustein „Tabellentools“ für ``Befehle`` (siehe ``vcl/qt/fenster/fenster/befehlsliste.py``): setzt die feinen Teile zusammen.

Aktionen, Zustände und Klappen stehen je in einer eigenen Datei dieses Ordners; nutzt ``_tab`` aus ``TabellenBefehle``."""
from __future__ import annotations

from vcl.qt.widgets.ribbon.tabellentools.aktionen import TabellenToolsAktionen
from vcl.qt.widgets.ribbon.tabellentools.klappen import TabellenToolsKlappen
from vcl.qt.widgets.ribbon.tabellentools.zustaende import TabellenToolsZustaende


class TabellenToolsBandBefehle(TabellenToolsAktionen, TabellenToolsZustaende, TabellenToolsKlappen):
    pass
