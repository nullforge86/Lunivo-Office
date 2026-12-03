"""Baustein „Kopf- und Fußzeile“ für ``Befehle`` (siehe ``vcl/qt/widgets/menues/befehle/befehlsliste.py``): setzt die feinen Teile zusammen.

Anschluss ans Framework, Ereignisse, Aktionen, Zustände, Klappen und Felder stehen je in einer eigenen Datei dieses Ordners."""
from __future__ import annotations

from vcl.qt.widgets.ribbon.kopffuss.aktionen import KopfFussAktionen
from writer.werkzeugleisten.kopffuss.band import KopfFussAnschluss
from writer.werkzeugleisten.kopffuss.aktionen import KopfFussEreignisse
from vcl.qt.widgets.ribbon.kopffuss.felder import KopfFussFelder
from vcl.qt.widgets.ribbon.kopffuss.aktionen import KopfFussKlappen
from writer.werkzeugleisten.kopffuss.aktionen import KopfFussZustaende


class KopfFussBandBefehle(KopfFussAktionen, KopfFussZustaende, KopfFussKlappen, KopfFussFelder, KopfFussEreignisse, KopfFussAnschluss):
    pass
