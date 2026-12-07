"""Stilgalerie im Band: die ersten Stile als Kacheln und daneben der Pfeil zum Popup. Die Kacheln folgen Themenfarbe, Haken und Tabelle."""
from __future__ import annotations

from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import QWidget

from writer.werkzeugleisten.tabellenstil import stilangabe, stile
from vcl.oberflaeche.widgets.bausteine.abstaende import (ABSTAND_ENG, BANDGRUPPE_KNOPF_ZUGABE, GROESSE_TABELLENSTIL_KACHEL, KACHELN_TABELLENSTIL_BAND,
    RAND_BANDGALERIE, RasterZeile)
from vcl.oberflaeche.widgets.bausteine.interaktion import DropdownKnopf, werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.rahmen import rahmen_rahmen as rahmen_baustein
from vcl.oberflaeche.widgets.bausteine.zustaende import reihe
from vcl.oberflaeche.widgets.ribbon.tabellenstil.stil_bild import stil_symbol
from vcl.oberflaeche.widgets.ribbon.tabellenstil.stil_popup import StilPopup


class TabellenStilGalerie(QWidget):
    """Galerie der Tabellenstile im Band."""
    def __init__(self, befehle):
        """Baut TabellenStilGalerie auf."""
        super().__init__()
        self._b = befehle
        self._stand = None
        aussen = reihe("kein", self)
        rahmen = rahmen_baustein("panel")
        h = RasterZeile(rahmen)
        h.setContentsMargins(*RAND_BANDGALERIE)
        h.setSpacing(ABSTAND_ENG)
        w, hoehe = GROESSE_TABELLENSTIL_KACHEL
        self._kacheln = []
        for s in stile()[:KACHELN_TABELLENSTIL_BAND]:
            k = werkzeugknopf("fest", groesse=(w + BANDGRUPPE_KNOPF_ZUGABE, hoehe + BANDGRUPPE_KNOPF_ZUGABE), tooltip=s, name=s, hand=True,
                              umschaltbar=True, aktion=lambda n=s: self._waehlen(n))
            k.setIconSize(QSize(w, hoehe))
            h.addWidget(k)
            self._kacheln.append((s, k))
        mehr = DropdownKnopf()
        mehr.setAutoRaise(True)
        mehr.setArrowType(Qt.DownArrow)
        mehr.setToolTip("Voreingestellter Stil")
        mehr.setAccessibleName("Voreingestellter Stil")
        popup = StilPopup(befehle)
        mehr.menue_setzen(popup, geteilt=False, besitzen=True)
        popup.popup_anker(rahmen)
        mehr.groesse_rolle("mehr", "band")
        mehr.setCursor(Qt.PointingHandCursor)
        h.addWidget(mehr)
        aussen.addWidget(rahmen)
        self.auffrischen()

    def _waehlen(self, schluessel: str) -> None:
        """Stil anwenden."""
        self._b.ts_stil(stilangabe(schluessel, self._b.ts_farbe()))
        self._stand = None
        self.auffrischen()

    def auffrischen(self) -> None:
        """Kachelbilder bei geänderter Farbe oder geänderten Haken neu zeichnen; der Stil der Tabelle ist angekreuzt."""
        farbe, optionen, aktuell = self._b.ts_farbe(), self._b.ts_optionen(), self._b.ts_schluessel()
        if (farbe, optionen, aktuell) == self._stand:
            return
        self._stand = (farbe, optionen, aktuell)
        for schluessel, k in self._kacheln:
            k.setIcon(stil_symbol(stilangabe(schluessel, farbe), optionen, GROESSE_TABELLENSTIL_KACHEL))
            k.setChecked(schluessel == aktuell)
