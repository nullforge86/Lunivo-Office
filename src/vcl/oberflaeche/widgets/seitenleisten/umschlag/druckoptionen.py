"""Reiter „Druckoptionen“ der Umschlagoptionen: Drucker, Zufuhrmethode, Druckseite, Einzugsschacht und „Zurücksetzen“."""
from __future__ import annotations

from PySide6.QtCore import QSize
from PySide6.QtWidgets import QButtonGroup, QWidget

from vcl.oberflaeche.drucken import drucker_namen, einzugsschaechte
from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_ZUFUHR_BILD, GROESSE_ZUFUHR_KNOPF
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf, option_option as option, werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_label
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, reihe
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld
from writer.funktionen.umschlag import UmschlagEingaben, umschlagwerte as w

from .bilder import zufuhr_symbol

STANDARD_SCHACHT = "Vorgabe des Druckers"


class DruckoptionenSeite(QWidget):
    """Reiter der Druckoptionen."""
    def __init__(self, eingaben: UmschlagEingaben):
        """Baut DruckoptionenSeite auf."""
        super().__init__()
        self.e = eingaben
        f = FormularGitter(self)
        self.drucker = Auswahlfeld(); self.drucker.addItems(drucker_namen())
        if eingaben.drucker:
            self.drucker.setCurrentText(eingaben.drucker)
        f.reihe(("Drucker:", self.drucker))
        self.zufuhr = QButtonGroup(self)
        zeile = reihe("inhalt")
        for i, (name, anteil) in enumerate(w.ZUFUHR):
            b = werkzeugknopf("fest", symbolbild=zufuhr_symbol(anteil), bildgroesse=QSize(*GROESSE_ZUFUHR_BILD),groesse=GROESSE_ZUFUHR_KNOPF, tooltip=name,
                              name=name, umschaltbar=True, flach=False)
            self.zufuhr.addButton(b, i); zeile.addWidget(b)
        zeile.addStretch(1)
        halter = QWidget(); halter.setLayout(zeile)
        f.reihe(("Zufuhrmethode", halter))
        self.seite = QButtonGroup(self)
        self.oben = option("standard", "Oben bedrucken", gruppe=self.seite, nummer=0)
        self.unten = option("standard", "Unten bedrucken", gruppe=self.seite, nummer=1)
        f.breit(self.oben); f.breit(self.unten)
        self.schacht = Auswahlfeld()
        f.reihe(("Einzugsschacht", self.schacht))
        f.breit(hinweis_label(w.HINWEIS_EINZUG))
        f.breit(knopf("standard", "Zurücksetzen", aktion=self._zuruecksetzen))
        self.drucker.currentTextChanged.connect(lambda *_: self._schaechte_laden())
        self._anzeigen()

    def _schaechte_laden(self) -> None:
        """Papierschächte des Druckers laden."""
        self.schacht.clear()
        self.schacht.addItem(STANDARD_SCHACHT, "")
        for name in einzugsschaechte(self.drucker.currentText()):
            self.schacht.addItem(name, name)
        self.schacht.setCurrentIndex(max(0, self.schacht.findData(self.e.schacht)))

    def _anzeigen(self) -> None:
        """Werte anzeigen."""
        self.zufuhr.button(self.e.zufuhr).setChecked(True)
        (self.oben if self.e.oben_bedrucken else self.unten).setChecked(True)
        self._schaechte_laden()

    def _zuruecksetzen(self) -> None:
        """Einzug auf Standard setzen."""
        self.e.einzug_zuruecksetzen()
        self._anzeigen()

    def uebernehmen(self) -> None:
        """Werte übernehmen."""
        self.e.drucker = self.drucker.currentText()
        self.e.zufuhr = self.zufuhr.checkedId()
        self.e.oben_bedrucken = self.oben.isChecked()
        self.e.schacht = self.schacht.currentData() or ""
