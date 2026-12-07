"""Seitenleiste „Alternativtext“ für ein Bild: Beschreibung und „Als dekorativ markieren“ (der Abschnitt ``AlternativtextAbschnitt``).

``geaendert({"alt": str, "dekor": bool})`` bei jeder Änderung; ``setze(werte)`` mit denselben Schlüsseln füllt das Panel ohne Meldung."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.zustaende import spalte as _spalte

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QWidget

from vcl.oberflaeche.widgets.objektwerkzeuge.bild.alternativtext_abschnitt import AlternativtextAbschnitt


class BildAlternativtextPanel(QWidget):
    """Panel für den Alternativtext eines Bilds."""
    geaendert = Signal(dict)

    def __init__(self, parent=None, werte: dict | None = None):
        """Baut BildAlternativtextPanel auf."""
        super().__init__(parent)
        v = _spalte("abschnitt", self)
        self.abschnitt = AlternativtextAbschnitt(mit_titel=False, mit_dekorativ=True)
        self.abschnitt.geaendert.connect(lambda _t, b: self._melde())
        self.abschnitt.dekorativ_geaendert.connect(lambda _an: self._melde())
        v.addWidget(self.abschnitt); v.addStretch(1)
        self.setze(werte or {})

    def werte(self) -> dict:
        """Alternativtext und Dekormarke."""
        return {"alt": self.abschnitt.text_feld.toPlainText(), "dekor": self.abschnitt.dekorativ.isChecked()}

    def _melde(self) -> None:
        """Änderung melden."""
        self.geaendert.emit(self.werte())

    def setze(self, werte: dict) -> None:
        """Werte in die Felder laden."""
        self.abschnitt.setze_dekorativ(bool(werte.get("dekor")))
        self.abschnitt.setze("", str(werte.get("alt") or ""))
