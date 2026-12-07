"""Das Fenster „Groß-/Kleinschreibung“ als Baustein: eine der fünf Arten wählen.

    d = SchreibweiseDialog(parent, "satz")
    if d.exec(): d.art()                                       # Schlüssel aus ``editor.text.schreibweise.SCHREIBWEISEN``

Das Fenster ändert keinen Text; der Aufrufer wendet die Art an (``Befehle.schreibweise``).
"""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.interaktion import option_option as option

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from PySide6.QtWidgets import QButtonGroup, QDialog, QRadioButton

from vcl.oberflaeche.schrift import SCHREIBWEISEN
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.zustaende import abschnittstitel
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_KLEIN, RAND_PANEL_KLEIN


class SchreibweiseDialog(PanelFaehig, QDialog):
    """Dialog zur Groß- und Kleinschreibung."""
    def __init__(self, parent=None, art: str = "satz"):
        """Baut SchreibweiseDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Groß-/Kleinschreibung")
        v = _spalte("panel", self)
        v.addWidget(abschnittstitel("Groß-/Kleinschreibung"))
        self._gruppe = QButtonGroup(self)
        for i, (k, text) in enumerate(SCHREIBWEISEN):
            r = option("standard", text, an=k == art, gruppe=self._gruppe, nummer=i); v.addWidget(r)
        v.addStretch(1)
        fussleiste(self, v)

    def art(self) -> str:
        """Gewählte Schreibweise."""
        return SCHREIBWEISEN[max(0, self._gruppe.checkedId())][0]
