"""Eine Wahl als nebeneinander stehende Kacheln (Symbol über dem Text), wie „Links · Zentriert · Rechts“ in den Tabellenfenstern."""
from __future__ import annotations

from PySide6.QtWidgets import QButtonGroup, QWidget

from vcl.oberflaeche.widgets.bausteine.interaktion import werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.zustaende import kachel_gitter


class AuswahlKacheln(QWidget):
    """``eintraege``: (Wert, Text, Symbolname). ``wert()`` / ``setze()``; ``bei_wahl(wert)`` läuft nach jedem Klick."""

    def __init__(self, eintraege, bei_wahl=None):
        """Baut AuswahlKacheln auf."""
        super().__init__()
        self._werte = [w for w, _t, _s in eintraege]
        self._gruppe = QButtonGroup(self)
        kacheln = []
        for nr, (_wert, text, symbol) in enumerate(eintraege):
            k = werkzeugknopf("band_stil", text, symbol=symbol, name=text.replace("&", ""), umschaltbar=True, an=nr == 0, hand=True, flach=False)
            self._gruppe.addButton(k, nr)
            kacheln.append(k)
        self.setLayout(kachel_gitter(kacheln, len(kacheln), oben_links=True, rest_dehnt=True))
        if bei_wahl is not None:
            self._gruppe.idClicked.connect(lambda _i: bei_wahl(self.wert()))

    def wert(self):
        """Gewählter Wert."""
        return self._werte[max(0, self._gruppe.checkedId())]

    def setze(self, wert) -> None:
        """Wert auswählen."""
        self._gruppe.button(self._werte.index(wert) if wert in self._werte else 0).setChecked(True)
