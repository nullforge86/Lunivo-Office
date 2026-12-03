"""Baustein „Ansicht, Fenster, Zoom“ für ``Befehle`` (siehe ``vcl/qt/widgets/menues/befehle/befehlsliste.py``): setzt die feinen Teile zusammen.

Anschluss ans Farmwork und die Aktionen (Hilfe, Oberfläche, Fenster, Layout, Zoom, Lesen) stehen je in einer eigenen Datei dieses Ordners."""
from __future__ import annotations

from writer.werkzeugleisten.ansicht.band import AnsichtAnschluss
from writer.werkzeugleisten.ansicht.aktionen import AnsichtswahlAktionen, FensterAktionen, LayoutAktionen, LesenAktionen
from vcl.qt.widgets.ribbon.ansicht.aktionen import HilfeAktionen
from vcl.qt.widgets.ribbon.ansicht.aktionen import OberflaecheAktionen
from vcl.qt.widgets.ribbon.ansicht.aktionen import ZoomAktionen


class AnsichtBandBefehle(HilfeAktionen, OberflaecheAktionen, FensterAktionen, LayoutAktionen, AnsichtswahlAktionen, ZoomAktionen, LesenAktionen, AnsichtAnschluss):
    pass
