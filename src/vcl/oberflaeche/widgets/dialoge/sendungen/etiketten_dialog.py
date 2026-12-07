"""Dialog „Etiketten“: Bogen, Aufschrift und ob überall dasselbe steht."""
from __future__ import annotations

from PySide6.QtWidgets import QDialog, QPlainTextEdit

from writer.anbindung import etiketten_boegen
from vcl.oberflaeche.widgets.bausteine.abstaende import HOEHE_TEXT_NORMAL
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig
from vcl.oberflaeche.widgets.dialoge.sendungen.dialog_hilfen import hinweis, ok_zeile


class EtikettenDialog(PanelFaehig, QDialog):
    """Dialog für Etiketten."""
    def __init__(self, parent):
        """Baut EtikettenDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Etiketten")
        f = FormularGitter(self)
        f.breit(hinweis("Ein Bogen wird angelegt. Steht überall dasselbe, kommt der Text in jedes Feld; sonst je Zeile eines."))
        self.bogen = Auswahlfeld(); self.bogen.addItems(list(etiketten_boegen()))
        self.text = QPlainTextEdit("Vorname Nachname\nStraße 1\n12345 Ort"); self.text.setFixedHeight(HOEHE_TEXT_NORMAL)
        self.gleich = Auswahlfeld(); self.gleich.addItems(["ja — derselbe Text", "nein — je Zeile ein Etikett"])
        f.zeile("Bogen", self.bogen); f.zeile("Aufschrift", self.text); f.zeile("Überall dasselbe", self.gleich)
        f.breit(ok_zeile(self, "Anlegen"))
