"""Tabelleneigenschaften ▸ Reiter „Tabelle“: Größe, Ausrichtung, Textumbruch, Rahmen und Optionen."""
from __future__ import annotations

from PySide6.QtWidgets import QDoubleSpinBox, QWidget

from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, abschnittstitel, zeige_unter
from vcl.oberflaeche.widgets.dialoge.tabellen.auswahl_kacheln import AuswahlKacheln
from vcl.oberflaeche.widgets.dialoge.tabellen.masse import laengenfeld, lies_px, setze_px
from vcl.oberflaeche.widgets.dialoge.tabellen.positionierung_dialog import TabellenpositionDialog
from vcl.oberflaeche.widgets.dialoge.tabellen.tabellenoptionen_dialog import TabellenoptionenDialog
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld

_ARTEN = (("auto", "Automatisch"), ("prozent", "Prozent des Textbereichs"), ("fest", "Feste Breite"))
_VOLL = 100.0


class TabellenSeite(QWidget):
    """Reiter Tabelle."""
    def __init__(self, fenster, stand, rahmen=None):
        """Baut TabellenSeite auf."""
        super().__init__()
        self.fenster, self.stand = fenster, stand
        self._polster, self._abstand = stand.zellpolster, stand.zellabstand
        self._x, self._y = stand.frei_x, stand.frei_y
        g = FormularGitter(self)
        g.breit(abschnittstitel("Größe"))
        self.art = Auswahlfeld()
        for wert, name in _ARTEN:
            self.art.addItem(name, wert)
        self.prozent = QDoubleSpinBox(); self.prozent.setRange(1, _VOLL); self.prozent.setSuffix(" %"); self.prozent.setDecimals(1)
        self.fest = laengenfeld(stand.breite if stand.breite_art == "fest" else 0.0)
        self.art.setCurrentIndex(max(0, self.art.findData(stand.breite_art)))
        self.prozent.setValue(stand.breite if stand.breite_art == "prozent" else _VOLL)
        self._prozent_start = self.prozent.value()
        g.zeile("Breite", self.art)
        g.reihe(("Prozent", self.prozent), ("Feste Breite", self.fest))
        g.breit(abschnittstitel("Ausrichtung"))
        self.ausrichtung = AuswahlKacheln((("links", "&Links", "links"), ("mitte", "&Zentriert", "mitte"), ("rechts", "&Rechts", "rechts")))
        self.ausrichtung.setze(stand.ausrichtung)
        g.breit(self.ausrichtung)
        self.einzug = laengenfeld(stand.einzug_links)
        g.zeile("Einzug von links", self.einzug)
        g.breit(abschnittstitel("Textumbruch"))
        self.umbruch = AuswahlKacheln(((False, "O&hne", "tabelle"), (True, "&Umgebend", "textflussumbruch")), bei_wahl=lambda _w: self._aktiv())
        self.umbruch.setze(stand.umgebend)
        g.breit(self.umbruch)
        self.position = knopf("gross", "&Positionierung …", aktion=self._positionierung)
        g.breit(self.position)
        if rahmen is not None:
            g.breit(knopf("gross", "Ra&hmen und Schattierung …", aktion=rahmen))
        g.breit(knopf("gross", "&Optionen …", aktion=self._optionen))
        self.art.currentIndexChanged.connect(lambda _i: self._aktiv())
        self._aktiv()

    def _aktiv(self) -> None:
        """Felder je nach Breitenart freigeben."""
        a = self.art.currentData()
        self.prozent.setEnabled(a == "prozent"); self.fest.setEnabled(a == "fest")
        self.position.setEnabled(bool(self.umbruch.wert()))

    def _positionierung(self) -> None:
        """Positionsdialog öffnen."""
        d = TabellenpositionDialog(self.fenster, self._x, self._y)

        def fertig():
            """Position übernehmen."""
            self._x, self._y = d.werte()
        zeige_unter(self.fenster, d, fertig)

    def _optionen(self) -> None:
        """Optionsdialog öffnen."""
        d = TabellenoptionenDialog(self.fenster, self._polster, self._abstand)

        def fertig():
            """Optionen übernehmen."""
            self._polster, self._abstand = d.werte()
        zeige_unter(self.fenster, d, fertig)

    def polster(self) -> float:
        """Zellpolsterung."""
        return self._polster

    def werte(self) -> dict:
        """Eingaben des Reiters."""
        s, a = self.stand, self.art.currentData()
        if a == "prozent":
            breite = s.breite if s.breite_art == a and self.prozent.value() == self._prozent_start else self.prozent.value()
        elif a == "fest":
            breite = lies_px(self.fest, s.breite if s.breite_art == a else 0.0)
        else:
            breite = s.breite if s.breite_art == a else 0.0
        return {"breite_art": a, "breite": breite, "ausrichtung": self.ausrichtung.wert(), "einzug_links": lies_px(self.einzug, s.einzug_links),
                "umgebend": bool(self.umbruch.wert()), "frei_x": self._x, "frei_y": self._y, "zellpolster": self._polster, "zellabstand": self._abstand}

    def setze_breite(self, px: float) -> None:
        """Feste Breite setzen."""
        setze_px(self.fest, px)
