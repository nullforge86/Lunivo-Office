"""Der Bereich „Auswahl“ (Start ▸ Auswählen ▸ Auswahlbereich): alle Bilder, Formen, Diagramme und Tabellen des Dokuments in einer Liste;
ein Klick markiert das Objekt im Text. Hier wird nur zusammengesetzt: Daten (``anschluss``), Aktionen, Teile (``aufbau``), Ereignisse, Zustand.

    ausfuehren(AuswahlBereich(parent, editor))       # Zusatzfenster in der Seitenleiste, offen bis „Schließen“
"""
from __future__ import annotations

from PySide6.QtWidgets import QDialog

from vcl.oberflaeche.widgets.bausteine.rahmen import knopfzeile
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig, anordnen, spalte

from .aktionen import aktionen
from .anschluss import daten
from .aufbau import teile
from .ereignisse import verbinden
from .zustaende import fuellen


class AuswahlBereich(PanelFaehig, QDialog):
    """Bereich zum Auswählen und Ausblenden von Objekten."""
    def __init__(self, parent=None, ed=None):
        """Baut AuswahlBereich auf."""
        super().__init__(parent)
        self.ed = ed
        self.daten = daten()
        self.setWindowTitle(_t(self.daten["titel"]))
        v = spalte("panel", self)
        self.teile = teile(self.daten, aktionen(self))
        anordnen(v, self.daten["aufbau"], self.teile)
        v.addWidget(knopfzeile(self, schliessen=True))
        verbinden(self)
        self.fuellen()

    def fuellen(self) -> None:
        """Objektliste füllen."""
        fuellen(self)
