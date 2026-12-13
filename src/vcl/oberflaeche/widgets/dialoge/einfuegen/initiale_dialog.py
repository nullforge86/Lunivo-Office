"""Fenster „Initiale“ (Einfügen ▸ Text ▸ Initial) wie in der Vorlage: drei Kacheln für die Position (Ohne, Im Text, Im Rand) und die Optionen
Schriftart, Initialhöhe und Abstand vom Text."""
from __future__ import annotations

from PySide6.QtCore import QSize
from PySide6.QtGui import QFontDatabase
from PySide6.QtWidgets import QDialog, QLabel

from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_KACHELFELD_STANDARD
from vcl.oberflaeche.widgets.bausteine.felder import EinheitFeld, KachelFeld, spin
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.symbole import initiale_zeichner
from vcl.oberflaeche.widgets.bausteine.schrift import text_label
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, PanelFaehig, spalte as _spalte
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld

ARTEN = (("ohne", "&Ohne"), ("text", "Im &Text"), ("rand", "Im &Rand"))


class InitialeDialog(PanelFaehig, QDialog):
    """Dialog für die Initiale."""
    def __init__(self, parent, art: str = "ohne", zeilen: int = 3, schrift: str = "", abstand_mm: float = 0.0, grundschrift: str = ""):
        """Baut InitialeDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Initiale")
        v = _spalte("standard", self)
        v.addWidget(text_label("Position", fett=True))
        self.kacheln = KachelFeld(spalten=len(ARTEN), groesse=QSize(*GROESSE_KACHELFELD_STANDARD))
        for schluessel, text in ARTEN:
            self.kacheln.hinzu(schluessel, text.replace("&", ""), initiale_zeichner(schluessel)).setText(text)     # Name und Tipp ohne „&“, Beschriftung mit Kürzel
        self.kacheln.setze(art or "ohne")
        self.kacheln.gewaehlt.connect(lambda _k: self._freigeben())
        v.addWidget(self.kacheln)
        v.addWidget(text_label("Optionen", fett=True))
        g = FormularGitter()
        self.schrift = Auswahlfeld()
        self.schrift.setAccessibleName("Schriftart")
        self.schrift.addItems(QFontDatabase.families())
        self.schrift.setCurrentText(schrift or grundschrift)
        self.hoehe = spin(float(zeilen), 2.0, 10.0, suffix=" Zeilen", step=1.0, decimals=0)
        self.hoehe.setAccessibleName("Initialhöhe")
        self.abstand = EinheitFeld(abstand_mm, 0.0, 50.0, einheiten=("cm", "mm", "in"), start="cm")
        self.abstand.setAccessibleName("Abstand vom Text")
        for text, feld in (("&Schriftart:", self.schrift), ("Initial&höhe:", self.hoehe), ("&Abstand vom Text:", self.abstand)):
            t = QLabel(text)
            t.setBuddy(feld)
            g.zeile(t, feld)
        v.addLayout(g)
        fussleiste(self, v, ok_text="Bestätigen")
        self._freigeben()

    def _art(self) -> str:
        """Gewählte Art."""
        return self.kacheln.aktuell() or "ohne"

    def _freigeben(self) -> None:
        """Felder je nach Art freigeben."""
        an = self._art() != "ohne"
        for feld in (self.schrift, self.hoehe, self.abstand):
            feld.setEnabled(an)

    def ergebnis(self) -> dict | None:
        """Das Absatzformat ``initiale``; ``None`` bei „Ohne“ (die Initiale wird entfernt)."""
        art = self._art()
        if art == "ohne":
            return None
        return {"art": art, "zeilen": int(self.hoehe.value()), "schrift": self.schrift.currentText(), "abstand_mm": float(self.abstand.value())}
