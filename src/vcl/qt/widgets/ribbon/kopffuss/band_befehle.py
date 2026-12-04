"""Baustein „Kopf- und Fußzeile“ für ``Befehle`` (siehe ``vcl/qt/fenster/fenster/befehlsliste.py``): setzt die feinen Teile zusammen.

Anschluss ans Framework, Ereignisse, Aktionen, Zustände, Klappen und Felder stehen je in einer eigenen Datei dieses Ordners."""
from __future__ import annotations

from vcl.qt.widgets.ribbon.kopffuss.aktionen import KopfFussAktionen
from writer.werkzeugleisten.kopffuss import KopfFussAnschluss, KopfFussEreignisse, KopfFussZustaende
from vcl.qt.widgets.ribbon.kopffuss.felder import KopfFussFelder
from vcl.qt.widgets.ribbon.kopffuss.klappen import KopfFussKlappen


class KopfFussBandBefehle(KopfFussAktionen, KopfFussZustaende, KopfFussKlappen, KopfFussFelder, KopfFussEreignisse, KopfFussAnschluss):
    pass
