"""Tabelleneigenschaften ▸ Reiter „Spalte“: bevorzugte Breite je Spalte, Blättern durch die Spalten."""
from __future__ import annotations

from PySide6.QtWidgets import QLabel, QWidget

from vcl.oberflaeche.widgets.bausteine.interaktion import haken_haken as haken, knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, abschnittstitel
from vcl.oberflaeche.widgets.dialoge.tabellen.masse import laengenfeld, lies_px, setze_px


class SpaltenBreite(QWidget):
    """Haken „Bevorzugte Breite“ mit Längenfeld für eine Spalte aus ``breiten`` (gemeinsam für die Reiter „Spalte“ und „Zelle“)."""

    def __init__(self, breiten: list, gemessen):
        """Baut SpaltenBreite auf."""
        super().__init__()
        self.breiten, self.gemessen, self.spalte = breiten, list(gemessen), 0
        g = FormularGitter(self)
        self.fest = haken("standard", "Be&vorzugte Breite", aktion=lambda _an: self._umgeschaltet())
        g.breit(self.fest)
        self.breite = laengenfeld()
        g.zeile("Breite", self.breite)

    def _umgeschaltet(self) -> None:
        """Breitenfeld freigeben und vorbelegen."""
        an = self.fest.isChecked()
        if an and self.breite.value() <= 0:
            setze_px(self.breite, self.gemessen[self.spalte])
        self.breite.setEnabled(an)

    def zeigen(self, spalte: int) -> None:
        """Breite der Spalte anzeigen."""
        self.spalte = spalte
        wert = self.breiten[spalte]
        self.fest.setChecked(wert > 0)
        setze_px(self.breite, wert)
        self.breite.setEnabled(wert > 0)

    def merken(self) -> None:
        """Eingegebene Breite merken."""
        self.breiten[self.spalte] = lies_px(self.breite, self.breiten[self.spalte]) if self.fest.isChecked() else 0.0


class SpaltenSeite(QWidget):
    """Reiter Spalte."""
    def __init__(self, stand, breiten: list, gemessen):
        """Baut SpaltenSeite auf."""
        super().__init__()
        self.anzahl, self.spalte = len(breiten), stand.spalte
        g = FormularGitter(self)
        g.breit(abschnittstitel("Größe"))
        self.titel = QLabel(); g.breit(self.titel)
        self.feld = SpaltenBreite(breiten, gemessen)
        g.breit(self.feld)
        self.zurueck = knopf("gross", "V&orherige Spalte", aktion=lambda: self._blaettern(-1))
        self.weiter = knopf("gross", "&Nächste Spalte", aktion=lambda: self._blaettern(1))
        g.nebeneinander(self.zurueck, self.weiter)
        self.zeigen()

    def zeigen(self) -> None:
        """Aktuelle Spalte anzeigen."""
        self.titel.setText(f"Spalte {self.spalte + 1}")
        self.feld.zeigen(self.spalte)
        self.zurueck.setEnabled(self.spalte > 0); self.weiter.setEnabled(self.spalte + 1 < self.anzahl)

    def _blaettern(self, schritt: int) -> None:
        """Zur Nachbarspalte wechseln."""
        self.feld.merken()
        self.spalte = max(0, min(self.anzahl - 1, self.spalte + schritt))
        self.zeigen()
