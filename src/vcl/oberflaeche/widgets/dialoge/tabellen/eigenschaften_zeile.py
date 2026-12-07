"""Tabelleneigenschaften ▸ Reiter „Zeile“: Höhe je Zeile (Minimum oder genau), wiederholte Kopfzeile, Blättern durch die Zeilen."""
from __future__ import annotations

from PySide6.QtWidgets import QLabel, QWidget

from vcl.oberflaeche.widgets.bausteine.interaktion import haken_haken as haken, knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, UmbruchSchalter, abschnittstitel
from vcl.oberflaeche.widgets.dialoge.tabellen.masse import laengenfeld, lies_px, setze_px
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld


class ZeilenSeite(QWidget):
    """``gemessen``: die Höhen, wie das Layout sie setzt (Vorgabe beim Einschalten von „Höhe definieren“)."""

    def __init__(self, stand, gemessen):
        """Baut ZeilenSeite auf."""
        super().__init__()
        self.hoehen, self.exakt = list(stand.zeilenhoehen), set(stand.zeilen_exakt)
        self.kopfzeilen, self.gemessen, self.zeile = stand.kopfzeilen, list(gemessen), stand.zeile
        g = FormularGitter(self)
        g.breit(abschnittstitel("Größe"))
        self.titel = QLabel(); g.breit(self.titel)
        self.fest = haken("standard", "&Höhe definieren", aktion=lambda _an: self._umgeschaltet())
        g.breit(self.fest)
        self.hoehe = laengenfeld()
        g.zeile("Höhe", self.hoehe)
        self.regel = Auswahlfeld(); self.regel.addItem("Minimum", False); self.regel.addItem("Genau", True)
        g.zeile("Zeilenhöhe", self.regel)
        g.breit(abschnittstitel("Optionen"))
        self.kopf = UmbruchSchalter("&Gleiche Kopfzeile auf jeder Seite wiederholen")
        g.breit(self.kopf)
        self.zurueck = knopf("gross", "V&orherige Zeile", aktion=lambda: self._blaettern(-1))
        self.weiter = knopf("gross", "&Nächste Zeile", aktion=lambda: self._blaettern(1))
        g.nebeneinander(self.zurueck, self.weiter)
        self._zeigen()

    def _umgeschaltet(self) -> None:
        """Höhenfeld freigeben und vorbelegen."""
        an = self.fest.isChecked()
        if an and self.hoehe.value() <= 0:
            setze_px(self.hoehe, self.gemessen[self.zeile])
        self.hoehe.setEnabled(an); self.regel.setEnabled(an)

    def _zeigen(self) -> None:
        """Werte der Zeile anzeigen."""
        z = self.zeile
        self.titel.setText(f"Zeile {z + 1}")
        self.fest.setChecked(self.hoehen[z] > 0)
        setze_px(self.hoehe, self.hoehen[z])
        self.regel.setCurrentIndex(self.regel.findData(z in self.exakt))
        self.hoehe.setEnabled(self.hoehen[z] > 0); self.regel.setEnabled(self.hoehen[z] > 0)
        self.kopf.setChecked(z < self.kopfzeilen); self.kopf.setEnabled(z <= self.kopfzeilen)       # Kopfzeilen sind die ersten Zeilen am Stück
        self.zurueck.setEnabled(z > 0); self.weiter.setEnabled(z + 1 < len(self.hoehen))

    def merken(self) -> None:
        """Eingaben der Zeile merken."""
        z = self.zeile
        self.hoehen[z] = lies_px(self.hoehe, self.hoehen[z]) if self.fest.isChecked() else 0.0
        if self.fest.isChecked() and self.regel.currentData():
            self.exakt.add(z)
        else:
            self.exakt.discard(z)
        if self.kopf.isEnabled() and self.kopf.isChecked() != (z < self.kopfzeilen):
            self.kopfzeilen = z + 1 if self.kopf.isChecked() else z

    def _blaettern(self, schritt: int) -> None:
        """Zur Nachbarzeile wechseln."""
        self.merken()
        self.zeile = max(0, min(len(self.hoehen) - 1, self.zeile + schritt))
        self._zeigen()

    def werte(self) -> dict:
        """Zeilenhöhen und Optionen."""
        self.merken()
        return {"zeilenhoehen": tuple(self.hoehen), "zeilen_exakt": tuple(sorted(self.exakt)), "kopfzeilen": self.kopfzeilen}
