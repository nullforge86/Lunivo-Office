"""Speichern-Fenster, Ordnerzeile: Auswahlfeld der Orte mit dem aktuellen Ordner, Zurück und Neuer Ordner.

Die schlanke Form der ``Werkzeugzeile`` (ohne Pfadleiste, Vor, Hoch und Ansichtsknöpfe) mit derselben Schnittstelle für ``Ordnernavigation``:
``zeile``, ``pfad_zeigen``, ``zustand``, ``ansicht``."""
from __future__ import annotations

from PySide6.QtCore import QFileInfo

from vcl.oberflaeche.widgets.bausteine.abstaende import HOEHE_KNOPF_GROSS
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import reihe
from vcl.oberflaeche.widgets.dialoge.dokument.speichern_leiste import symbol, werkzeug_knopf
from vcl.oberflaeche.widgets.dialoge.dokument.speichern_orte import orte_liste
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld


class Ordnerzeile:
    """Zeile mit Ordnerwahl und Navigation."""
    def __init__(self, zurueck, neuer_ordner, gehe_zu):
        """Baut Ordnerzeile auf."""
        self.zeile = reihe("eng")
        self.orte = Auswahlfeld()
        self.orte.setMinimumHeight(HOEHE_KNOPF_GROSS)
        for text, pfad, ic in orte_liste():
            self.orte.addItem(ic, text, pfad)
        self._zusatz = -1                                           # Zeile für einen Ordner, der kein Ort der Liste ist
        self.k_zurueck = werkzeug_knopf(symbol("arrow-left"), _t("speichern.zurueck"), zurueck)
        self.k_neu = werkzeug_knopf(symbol("folder-plus"), _t("speichern.neuer_ordner"), neuer_ordner)
        self.zeile.addWidget(self.orte, 1); self.zeile.addWidget(self.k_zurueck); self.zeile.addWidget(self.k_neu)
        self.orte.activated.connect(lambda i: gehe_zu(self.orte.itemData(i)))

    def pfad_zeigen(self, ordner: str, gehe_zu) -> None:
        """Aktuellen Ordner anzeigen."""
        if self._zusatz >= 0:
            self.orte.removeItem(self._zusatz); self._zusatz = -1
        i = self.orte.findData(ordner)
        if i < 0:
            self.orte.addItem(symbol("folder"), QFileInfo(ordner).fileName() or ordner, ordner)
            i = self._zusatz = self.orte.count() - 1
        self.orte.setCurrentIndex(i)

    def zustand(self, zurueck: bool, vor: bool, hoch: bool) -> None:
        """Navigationsknöpfe freigeben."""
        self.k_zurueck.setEnabled(zurueck)

    def ansicht(self, nr: int) -> None:
        """Keine Ansichtsknöpfe in dieser Zeile."""
