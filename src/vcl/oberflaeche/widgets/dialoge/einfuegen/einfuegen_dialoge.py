"""Dialoge für Formel und Deckblatt."""
from __future__ import annotations
from vcl.oberflaeche.widgets.bausteine.zustaende import spalte as _spalte
from PySide6.QtGui import QColor, QPainter, QPixmap
from PySide6.QtWidgets import QDialog, QLabel
from vcl.oberflaeche.rendering import textfelder as FE
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.widgets.bausteine.interaktion import zeilenfeld
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig
from vcl.oberflaeche.widgets.dialoge.einfuegen.einfuegen_dialoge_hilfen import _Vorschau, _ok
from vcl.oberflaeche.rendering.formen.bedienung import DECKBLATT_VORLAGEN
from vcl.oberflaeche.rendering.textfelder import datum_text


_BILDCHEN: dict = {}


class FormelDialog(PanelFaehig, QDialog):
    """Dialog zum Einfügen einer Formel."""
    def __init__(self, parent):
        """Baut FormelDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Formel")
        v = _spalte("standard", self)
        hilfe = QLabel("Schreibweise: hoch  a^2 oder a^{n+1}  · tief  x_1  · Wurzel  sqrt(x)  · Bruch  frac(a,b)  · Griechisch  \\alpha \\pi \\Sigma  ·  \\infty \\leq \\geq \\neq \\pm \\times")
        hilfe.setWordWrap(True); v.addWidget(hilfe)
        self.eingabe = zeilenfeld("frei", "E = m c^2"); v.addWidget(self.eingabe)
        self.vorschau = _Vorschau()                                            # verkleinert lange Formeln auf die Breite
        v.addWidget(self.vorschau); v.addWidget(_ok(self))
        self.eingabe.textChanged.connect(self._zeige); self._zeige()

    def _zeige(self, *_):
        """Vorschau der Formel."""
        from PySide6.QtGui import QColor, QPainter, QPixmap
        img = FE.formel_bild(self.eingabe.text())
        pm = QPixmap(img.width() + 16, img.height() + 12); pm.fill(QColor(Farbe.PAPIER))
        p = QPainter(pm); p.drawImage(8, 6, img); p.end()
        self.vorschau.setze(pm.toImage())


class DeckblattDialog(PanelFaehig, QDialog):
    """Dialog zur Wahl eines Deckblatts."""
    def __init__(self, parent, autor: str = ""):
        """Baut DeckblattDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Deckblatt")
        v = _spalte("standard", self); f = FormularGitter(); v.addLayout(f)
        self.vorlage = Auswahlfeld(); self.vorlage.addItems(DECKBLATT_VORLAGEN)
        self.titel = zeilenfeld("frei", "Titel des Dokuments"); self.unter = zeilenfeld("frei"); self.autor = zeilenfeld("frei", autor)
        self.datum = zeilenfeld("frei", datum_text("d. MMMM yyyy"))
        for lab, w in (("Vorlage", self.vorlage), ("Titel", self.titel), ("Untertitel", self.unter), ("Autor", self.autor), ("Datum", self.datum)):
            f.zeile(lab + ":", w)
        v.addWidget(_ok(self))


_BILDCHEN: dict = {}


class FormelDialog(PanelFaehig, QDialog):
    """Dialog zum Einfügen einer Formel."""
    def __init__(self, parent):
        """Baut den Formeldialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Formel")
        v = _spalte("standard", self)
        hilfe = QLabel("Schreibweise: hoch  a^2 oder a^{n+1}  · tief  x_1  · Wurzel  sqrt(x)  · Bruch  frac(a,b)  · Griechisch  \\alpha \\pi \\Sigma  ·  \\infty \\leq \\geq \\neq \\pm \\times")
        hilfe.setWordWrap(True); v.addWidget(hilfe)
        self.eingabe = zeilenfeld("frei", "E = m c^2"); v.addWidget(self.eingabe)
        self.vorschau = _Vorschau()                                            # verkleinert lange Formeln auf die Breite
        v.addWidget(self.vorschau); v.addWidget(_ok(self))
        self.eingabe.textChanged.connect(self._zeige); self._zeige()

    def _zeige(self, *_):
        """Vorschau der Formel."""
        from PySide6.QtGui import QColor, QPainter, QPixmap
        img = FE.formel_bild(self.eingabe.text())
        pm = QPixmap(img.width() + 16, img.height() + 12); pm.fill(QColor(Farbe.PAPIER))
        p = QPainter(pm); p.drawImage(8, 6, img); p.end()
        self.vorschau.setze(pm.toImage())


class DeckblattDialog(PanelFaehig, QDialog):
    """Dialog zur Wahl eines Deckblatts."""
    def __init__(self, parent, autor: str = ""):
        """Baut den Deckblattdialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Deckblatt")
        v = _spalte("standard", self); f = FormularGitter(); v.addLayout(f)
        self.vorlage = Auswahlfeld(); self.vorlage.addItems(DECKBLATT_VORLAGEN)
        self.titel = zeilenfeld("frei", "Titel des Dokuments"); self.unter = zeilenfeld("frei"); self.autor = zeilenfeld("frei", autor)
        self.datum = zeilenfeld("frei", datum_text("d. MMMM yyyy"))
        for lab, w in (("Vorlage", self.vorlage), ("Titel", self.titel), ("Untertitel", self.unter), ("Autor", self.autor), ("Datum", self.datum)):
            f.zeile(lab + ":", w)
        v.addWidget(_ok(self))
