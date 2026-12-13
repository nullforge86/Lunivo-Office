"""Fenster „Indexeintrag festlegen“: Haupt- und Untereintrag mit Sortierung, Optionen (Querverweis „Siehe“, aktuelle Seite, Seitenbereich über eine
Textmarke), Seitenzahlenformat fett/kursiv; „Markieren“, „Alles markieren“, „Schließen“. Hier wird nur zusammengesetzt: Daten
(``indexeintrag.json``), Aktionen, Teile und Raster (``beschriftung_aufbau``), Ereignisse und Zustand.

    d = IndexeintragDialog(parent, "Apfel", ["Marke1"], auswahl=True)          # d.markieren(IndexEintrag, alle) bei jedem Klick

Das Fenster ändert das Dokument nicht; der Aufrufer setzt die Meldungen um."""
from __future__ import annotations

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QDialog

from vcl.oberflaeche.widgets.bausteine.rahmen import knopfzeile
from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig, spalte
from vcl.oberflaeche.widgets.dialoge.verweise.beschriftung_aufbau import formular, teile
from vcl.oberflaeche.widgets.dialoge.verweise.indexeintrag_aktionen import aktionen
from vcl.oberflaeche.widgets.dialoge.verweise.indexeintrag_ereignisse import index_verbinden
from vcl.oberflaeche.widgets.dialoge.verweise.indexeintrag_zustaende import auffrischen, eintrag, fuellen


class IndexeintragDialog(PanelFaehig, QDialog):
    """Haupt- und Untereintrag mit Sortierung, Optionen und Seitenzahlenformat; meldet jeden Klick auf „Markieren“ und „Alles markieren“."""

    markieren = Signal(object, bool)

    def __init__(self, parent=None, vorschlag: str = "", marken: list[str] | None = None, auswahl: bool = False):
        """Baut IndexeintragDialog auf."""
        super().__init__(parent)
        self.daten = lade("indexeintrag")["index"]
        self.setWindowTitle(_t(self.daten["titel"]))
        v = spalte("standard", self)
        self.teile = teile(self.daten, aktionen(self))
        v.addLayout(formular(self.daten["aufbau"], self.teile)); v.addStretch(1)
        zeile = knopfzeile(self, schliessen=True)
        v.addWidget(zeile)
        self.teile["markieren"].setDefault(True); zeile.ok.setDefault(False)
        fuellen(self, vorschlag, marken or [], auswahl)
        index_verbinden(self)
        auffrischen(self)

    def eintrag(self):
        """Indexeintrag aus den Feldern."""
        return eintrag(self)
