"""Fenster „Beschriftung“ wie die Vorlage. Hier wird nur zusammengesetzt: Daten (``beschriftung.json``), Aktionen, Teile und Raster
(``beschriftung_aufbau``), Ereignisse und Zustand.

    d = BeschriftungDialog(parent, eigene, naechste, objekt=True, label="Tabelle")     # if d.exec(): d.ergebnis(), d.eigene

``naechste(label, zahl, ebene, trenner)`` liefert die Nummer der neuen Beschriftung (``ebene`` 0: ohne Kapitelnummer). ``ergebnis()`` → label, nach, oben,
ohne, dicht, zahl, kapitel (Ebene, Trennzeichen); ``eigene`` ist die (geänderte) Liste eigener Bezeichnungen, die der Aufrufer sich merkt."""
from __future__ import annotations

from PySide6.QtWidgets import QDialog

from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig, spalte
from vcl.oberflaeche.widgets.dialoge.verweise.beschriftung_aktionen import aktionen
from vcl.oberflaeche.widgets.dialoge.verweise.beschriftung_aufbau import formular, teile
from vcl.oberflaeche.widgets.dialoge.verweise.beschriftung_ereignisse import beschriftung_verbinden
from vcl.oberflaeche.widgets.dialoge.verweise.beschriftung_zustaende import ergebnis, fuellen, vorspann


class BeschriftungDialog(PanelFaehig, QDialog):
    """Dialog Beschriftung einfügen."""
    def __init__(self, parent=None, eigene: list[str] | None = None, naechste=None, objekt: bool = False, label: str = "Abbildung"):
        """Baut BeschriftungDialog auf."""
        super().__init__(parent)
        self.daten = lade("beschriftung")["beschriftung"]
        self.setWindowTitle(_t(self.daten["titel"]))
        self.naechste = naechste or (lambda *_wahl: "1")
        self.eigene = list(eigene or [])
        self.zahl = "arabisch"
        self.kapitel: tuple[int, str] = (0, "")                                 # Überschriftsebene (0: ohne Kapitelnummer) und Trennzeichen
        self.vorne = ""
        v = spalte("standard", self)
        self.teile = teile(self.daten, aktionen(self))
        v.addLayout(formular(self.daten["aufbau"], self.teile)); v.addStretch(1)
        fussleiste(self, v, ok_text=_t(self.daten["bestaetigen"]))
        fuellen(self, objekt, label)
        beschriftung_verbinden(self)
        vorspann(self)

    def ergebnis(self) -> dict:
        """Angaben der Beschriftung."""
        return ergebnis(self)
