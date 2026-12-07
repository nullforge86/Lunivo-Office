"""Popup der Stilgalerie: „Voreingestellter Stil“, Themenfarbe und Haken „Schattierungsfüllung“."""
from __future__ import annotations

from PySide6.QtCore import QSize, Qt, QTimer
from PySide6.QtWidgets import QLabel, QWidget

from writer.werkzeugleisten.tabellenstil import stilangabe, stile, stiloptionen, themenfarben
from vcl.oberflaeche.widgets.bausteine.abstaende import (BANDGRUPPE_KNOPF_ZUGABE, GROESSE_TABELLENSTIL_VORSCHAU, GROESSE_THEMENFARBE, SPALTEN_TABELLENSTILE,
    SPALTEN_TABELLENSTIL_HAKEN)
from vcl.oberflaeche.widgets.bausteine.interaktion import haken_haken as haken, werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.schrift import text_label
from vcl.oberflaeche.widgets.bausteine.zustaende import kachel_gitter, reihe, spalte
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from vcl.oberflaeche.widgets.ribbon.tabellenstil.stil_bild import farbkreis, stil_symbol


class StilPopup(MenueListe):
    """Das Menü wird bei jedem Öffnen neu gefüllt; Farbe und Haken wirken sofort und lassen es offen."""

    def __init__(self, befehle, parent=None):
        """Baut StilPopup auf."""
        super().__init__(parent)
        self._b = befehle
        self.aboutToShow.connect(self.fuellen)

    def fuellen(self) -> None:
        """Popup neu aufbauen."""
        self.clear()
        self.widget(self._tafel())

    def _tafel(self) -> QWidget:
        """Inhalt des Popups."""
        tafel = QWidget()
        v = spalte("popup", tafel)
        v.addWidget(text_label("Voreingestellter Stil", fett=True))
        v.addLayout(kachel_gitter(self._stilkacheln(), SPALTEN_TABELLENSTILE, oben_links=True))
        zeile = reihe("eng")
        zeile.addWidget(QLabel("Themenfarbe"))
        zeile.addStretch(1)
        for f in themenfarben():
            zeile.addWidget(self._farbknopf(f))
        v.addLayout(zeile)
        fuellung = reihe("eng")                                   # wie in der Vorlage: Überschrift links neben den Haken
        fuellung.addWidget(QLabel("Schattierungsfüllung"), 0, Qt.AlignTop)
        fuellung.addLayout(kachel_gitter(self._haken(), SPALTEN_TABELLENSTIL_HAKEN, oben_links=True))
        v.addLayout(fuellung)
        return tafel

    def _stilkacheln(self) -> list:
        """Kacheln der Stile."""
        farbe, optionen = self._b.ts_farbe(), self._b.ts_optionen()
        w, h = GROESSE_TABELLENSTIL_VORSCHAU
        return [werkzeugknopf("fest", symbolbild=stil_symbol(stilangabe(s, farbe), optionen, GROESSE_TABELLENSTIL_VORSCHAU), bildgroesse=QSize(w, h),
                              groesse=(w + BANDGRUPPE_KNOPF_ZUGABE, h + BANDGRUPPE_KNOPF_ZUGABE), tooltip=s, hand=True,
                              aktion=lambda n=s: self._stil(n)) for s in stile()]

    def _farbknopf(self, f):
        """Knopf einer Themenfarbe."""
        gewaehlt = f.wert == self._b.ts_farbe()
        return werkzeugknopf("fest", symbolbild=farbkreis(f.wert, gewaehlt, GROESSE_THEMENFARBE), bildgroesse=QSize(*GROESSE_THEMENFARBE),
                             groesse=GROESSE_THEMENFARBE, tooltip=f.name, name=f.name, hand=True, aktion=lambda w=f.wert: self._farbe(w))

    def _haken(self) -> list:
        """Häkchen der Stiloptionen."""
        optionen = self._b.ts_optionen()
        return [haken("standard", o.text, an=bool(optionen & o.bit), aktion=lambda _an, bit=o.bit: self._option(bit)) for o in stiloptionen()]

    def _stil(self, schluessel: str) -> None:
        """Stil anwenden."""
        self.close()
        self._b.ts_stil(stilangabe(schluessel, self._b.ts_farbe()))

    def _farbe(self, farbe: str) -> None:
        """Themenfarbe wählen."""
        self._b.ts_themenfarbe(farbe)
        self._neu()

    def _option(self, bit: int) -> None:
        """Stiloption umschalten."""
        self._b.ts_option(bit)
        self._neu()

    def _neu(self) -> None:
        """Nach dem laufenden Klick neu füllen: Der geklickte Knopf darf nicht während seines Signals verschwinden."""
        QTimer.singleShot(0, self.fuellen)
