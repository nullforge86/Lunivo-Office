"""Das Fenster „Tastenkombination“ als Baustein: eine Tastenkombination aufnehmen und zuweisen.

    d = TastenDialog(parent, aktuell="Ctrl+Alt+1", belegt=lambda taste: "Name" | None)
    if d.exec(): d.taste()          # "Ctrl+Alt+1" im Portable-Format, "" = Zuordnung entfernt

Das Fenster weist nichts selbst zu; wer es aufruft (Formatvorlage, später Makro oder Textbaustein), speichert die Taste.
``belegt`` meldet, wer die Kombination schon hat; dann lässt sich nicht zuweisen.
"""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.farben import eigenschaft

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from PySide6.QtGui import QKeySequence
from PySide6.QtWidgets import QDialog, QKeySequenceEdit, QLabel, QWidget

from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, abschnittstitel


from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_FENSTER_TASTENKOMBINATION
class TastenDialog(QDialog):
    """Dialog zum Festlegen einer Tastenkombination."""
    def __init__(self, parent=None, aktuell: str = "", *, belegt=None):
        """Baut TastenDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Tastenkombination"); self.resize(*GROESSE_FENSTER_TASTENKOMBINATION)
        self._belegt = belegt
        v = _spalte("standard", self)
        g = QWidget(); gitter = FormularGitter(g)
        gitter.breit(abschnittstitel("Tasten"))
        self.feld = QKeySequenceEdit(QKeySequence(aktuell)); self.feld.setMaximumSequenceLength(1)
        gitter.zeile("Tastenkombination:", self.feld)
        v.addWidget(g)
        self.hinweis = QLabel(); eigenschaft(self.hinweis, rolle="warnung"); self.hinweis.setWordWrap(True)
        v.addWidget(self.hinweis)
        self.zuweisen = fussleiste(self, v, ok_text="Zuweisen", abbrechen_text="Schließen")
        self.feld.keySequenceChanged.connect(self._pruefen)
        self._pruefen()

    def taste(self) -> str:
        """Eingegebene Tastenkombination."""
        return self.feld.keySequence().toString(QKeySequence.PortableText)

    def _pruefen(self, *_) -> None:
        """Auf Doppelbelegung prüfen."""
        t = self.taste()
        wer = self._belegt(t) if (t and self._belegt) else None
        self.hinweis.setText(f"Diese Tastenkombination hat schon: {wer}" if wer else "")
        self.zuweisen.setEnabled(not wer)
