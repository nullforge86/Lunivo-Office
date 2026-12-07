"""Tabelleneigenschaften ▸ Reiter „Zelle“: Breite, senkrechte Ausrichtung und Zellenoptionen der Zelle an der Schreibmarke."""
from __future__ import annotations

from PySide6.QtWidgets import QWidget

from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, abschnittstitel, zeige_unter
from vcl.oberflaeche.widgets.dialoge.tabellen.auswahl_kacheln import AuswahlKacheln
from vcl.oberflaeche.widgets.dialoge.tabellen.eigenschaften_spalte import SpaltenBreite
from vcl.oberflaeche.widgets.dialoge.tabellen.zellenoptionen_dialog import ZellenoptionenDialog


class ZellenSeite(QWidget):
    """Reiter Zelle."""
    def __init__(self, fenster, stand, breiten: list, gemessen, polster):
        """``polster()``: die aktuelle Zellenbegrenzung der ganzen Tabelle (Reiter „Tabelle“ ▸ Optionen)."""
        super().__init__()
        self.fenster, self.spalte, self._polster = fenster, stand.spalte, polster
        self._raender = stand.zellraender
        g = FormularGitter(self)
        g.breit(abschnittstitel("Größe"))
        self.feld = SpaltenBreite(breiten, gemessen)
        g.breit(self.feld)
        g.breit(abschnittstitel("Vertikale Ausrichtung"))
        self.vertikal = AuswahlKacheln((("oben", "O&ben", "zelleOben"), ("mitte", "&Zentriert", "zelleMitte"), ("unten", "&Unten", "zelleUnten")))
        self.vertikal.setze(stand.vertikal)
        g.breit(self.vertikal)
        g.breit(knopf("gross", "&Optionen …", aktion=self._optionen))
        self.zeigen()

    def zeigen(self) -> None:
        """Breite der Zelle anzeigen."""
        self.feld.zeigen(self.spalte)

    def _optionen(self) -> None:
        """Zellenoptionen öffnen."""
        d = ZellenoptionenDialog(self.fenster, self._raender, self._polster())

        def fertig():
            """Zellränder übernehmen."""
            self._raender = d.werte()
        zeige_unter(self.fenster, d, fertig)

    def werte(self) -> dict:
        """Ausrichtung und Zellränder."""
        return {"vertikal": self.vertikal.wert(), "zellraender": self._raender}
