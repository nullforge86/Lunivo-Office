"""Baustein „Kopf- und Fußzeile“ für ``Befehle`` (siehe ``vcl/oberflaeche/fenster/fenster/befehlsliste.py``): setzt die feinen Teile zusammen.

Anschluss ans Framework, Ereignisse, Aktionen, Zustände, Klappen und Felder stehen je in einer eigenen Datei dieses Ordners."""
from __future__ import annotations

from vcl.oberflaeche.widgets.ribbon.kopffuss.aktionen import KopfFussAktionen
from writer.werkzeugleisten.kopffuss import KopfFussAnschluss, KopfFussEreignisse, KopfFussZustaende
from vcl.oberflaeche.widgets.ribbon.kopffuss.felder import KopfFussFelder
from vcl.oberflaeche.widgets.ribbon.kopffuss.klappen import KopfFussKlappen


class KopfFussBandBefehle(KopfFussAktionen, KopfFussZustaende, KopfFussKlappen, KopfFussFelder, KopfFussEreignisse, KopfFussAnschluss):
    """Alle Befehle des Reiters „Kopf- und Fußzeile“."""
    pass
