"""Dialoge zu Seite, Kopf- und Fußzeile."""
from __future__ import annotations
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.zustaende import spalte as _spalte
from PySide6.QtWidgets import QDialog, QPlainTextEdit, QSpinBox, QWidget
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste, knopfzeile
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld


class HeaderFooterDialog(PanelFaehig, QDialog):
    """Dialog für Kopf- und Fußzeile."""
    def __init__(self, title: str, hf, parent=None):
        """Baut HeaderFooterDialog auf."""
        super().__init__(parent)
        self.setWindowTitle(title)
        self.text = QPlainTextEdit(hf.text)
        self.text.setPlaceholderText("Text eingeben. {PAGE} = Seitenzahl, {PAGES} = Seitenanzahl")
        self.align = Auswahlfeld(); self.align.addItems(["Links", "Zentriert", "Rechts", "Außen", "Innen"])
        self.align.setCurrentIndex({"left": 0, "center": 1, "right": 2, "aussen": 3, "innen": 4}.get(hf.align, 1))
        b = knopf("standard", "Seitenzahl einfügen")
        b.clicked.connect(lambda: self.text.insertPlainText("{PAGE}"))
        lay = _spalte("standard", self)
        lay.addWidget(self.text)
        inhalt = QWidget(); g = FormularGitter(inhalt)
        g.zeile("Ausrichtung", self.align); g.breit(b)
        lay.addWidget(inhalt)
        bb = knopfzeile(self)
        lay.addWidget(bb)

    def value(self) -> tuple[str, str]:
        """(Text, Ausrichtung) der Zeile."""
        return (self.text.toPlainText().strip("\n"),
                ["left", "center", "right", "aussen", "innen"][self.align.currentIndex()])


class BildZuschneidenDialog(PanelFaehig, QDialog):
    """„Bild zuschneiden“: wie viele Bildpunkte links, oben, rechts und unten abgeschnitten werden."""

    def __init__(self, parent):
        """Baut BildZuschneidenDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Bild zuschneiden")
        v = _spalte("standard", self)
        inhalt = QWidget(); g = FormularGitter(inhalt)
        self.felder: dict[str, QSpinBox] = {}
        for name in ("Links", "Oben", "Rechts", "Unten"):
            w = QSpinBox(); w.setRange(0, 5000); w.setSuffix(" px"); self.felder[name] = w
        g.reihe(("Links abschneiden", self.felder["Links"]), ("Oben abschneiden", self.felder["Oben"]),
                ("Rechts abschneiden", self.felder["Rechts"]), ("Unten abschneiden", self.felder["Unten"]))
        v.addWidget(inhalt)
        fussleiste(self, v)

    def werte(self) -> tuple[int, int, int, int]:
        """(links, oben, rechts, unten) in Bildpunkten."""
        f = self.felder
        return f["Links"].value(), f["Oben"].value(), f["Rechts"].value(), f["Unten"].value()
