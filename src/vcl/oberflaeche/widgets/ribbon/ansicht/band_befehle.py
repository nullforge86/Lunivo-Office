"""Baustein „Ansicht, Fenster, Zoom“ für ``Befehle`` (siehe ``vcl/oberflaeche/fenster/fenster/befehlsliste.py``): setzt die feinen Teile zusammen.

Anschluss ans Farmwork und die Aktionen (Hilfe, Oberfläche, Schnellzugriff, Fenster, Layout, Zoom, Lesen) stehen je in einer eigenen Datei dieses Ordners."""
from __future__ import annotations

from writer.werkzeugleisten.ansicht import AnsichtAnschluss, AnsichtswahlAktionen, FensterAktionen, LayoutAktionen, LesenAktionen
from vcl.oberflaeche.widgets.ribbon.ansicht.hilfe_aktionen import HilfeAktionen
from vcl.oberflaeche.widgets.ribbon.ansicht.oberflaeche_aktionen import OberflaecheAktionen
from vcl.oberflaeche.widgets.ribbon.ansicht.schnellzugriff_aktionen import SchnellzugriffAktionen
from vcl.oberflaeche.widgets.ribbon.ansicht.schnellzugriff_klappe import SchnellzugriffKlappe
from vcl.oberflaeche.widgets.ribbon.ansicht.schnellzugriff_zustaende import SchnellzugriffZustaende
from vcl.oberflaeche.widgets.ribbon.ansicht.zoom_aktionen import ZoomAktionen


class AnsichtBandBefehle(HilfeAktionen, OberflaecheAktionen, SchnellzugriffKlappe, SchnellzugriffAktionen, SchnellzugriffZustaende, FensterAktionen, LayoutAktionen, AnsichtswahlAktionen, ZoomAktionen, LesenAktionen, AnsichtAnschluss):
    """Alle Befehle des Reiters „Ansicht“."""
    pass
