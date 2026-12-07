"""Fenster „Initiale“ (Einfügen ▸ Text ▸ Initial) wie in der Vorlage: drei Kacheln für die Position (Ohne, Im Text, Im Rand) und die Optionen
Schriftart, Initialhöhe und Abstand vom Text."""
from __future__ import annotations

from PySide6.QtGui import QFontDatabase
from PySide6.QtWidgets import QDialog, QLabel

from vcl.oberflaeche.widgets.bausteine.felder import EinheitFeld, spin
from vcl.oberflaeche.widgets.bausteine.interaktion import werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.schrift import text_label
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, PanelFaehig, spalte as _spalte
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld

ARTEN = (("ohne", "&Ohne", "initiale_ohne"), ("text", "Im &Text", "initiale_text"), ("rand", "Im &Rand", "initiale_rand"))


class InitialeDialog(PanelFaehig, QDialog):
    """Dialog für die Initiale."""
    def __init__(self, parent, art: str = "ohne", zeilen: int = 3, schrift: str = "", abstand_mm: float = 0.0, grundschrift: str = ""):
        """Baut InitialeDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Initiale")
        v = _spalte("standard", self)
        v.addWidget(text_label("Position", fett=True))
        self._kacheln = {}
        zeile = FormularGitter()
        for schluessel, text, symbol in ARTEN:
            self._kacheln[schluessel] = werkzeugknopf("band_stil", text, symbol=symbol, symbolgroesse="gross", umschaltbar=True, an=schluessel == (art or "ohne"),
                                                      aktion=lambda s=schluessel: self._waehlen(s), name=text.replace("&", ""))
        zeile.nebeneinander(*self._kacheln.values())
        v.addLayout(zeile)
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

    def _waehlen(self, art: str) -> None:
        """Art wählen."""
        for schluessel, kachel in self._kacheln.items():
            kachel.setChecked(schluessel == art)
        self._freigeben()

    def _art(self) -> str:
        """Gewählte Art."""
        return next((s for s, k in self._kacheln.items() if k.isChecked()), "ohne")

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
