"""Das Popup „Layoutoptionen“ eines freien Objekts nach der Vorlage: ✕ im Kopf, größere Kacheln, beide Radios leer bei SmartArt.

    p = LayoutOptionenObjekt(parent, art, mit_text)
    p.verschieben_wahl = "mit_text" | "fest" | None            # None: keins gewählt (SmartArt); Werte aus ``vcl/oberflaeche/rendering/formen/bildlayout.verschieben_wahl``

Baut auf ``LayoutOptionen`` (layout_optionen.py, unverändert) auf; Signale und Bedienung sind dieselben.
"""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.interaktion import werkzeugknopf

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import QToolButton

from vcl.oberflaeche.widgets.bausteine.felder import KachelFeld
from vcl.oberflaeche.widgets.menues.objektmenues.layout_optionen import LayoutOptionen
from vcl.oberflaeche.widgets.bausteine.symbole import umbruch_zeichner
from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_OBJEKTLAYOUT_KACHEL, GROESSE_SCHLIESSEN_KNOPF, RAND_KEIN

KACHEL = QSize(*GROESSE_OBJEKTLAYOUT_KACHEL)                                   # wie in der Vorlage (bei 300 px Breite: 3 Kacheln = rund 160 px)
UMBRUCH = (("quadrat", "Quadrat"), ("passend", "Passend"), ("transparent", "Transparent"), ("obenunten", "Oben und Unten"),
           ("hinter", "Hinter den Text"), ("vor", "Vor dem Text"))


class LayoutOptionenObjekt(LayoutOptionen):
    """Layoutoptionen mit Positionswahl für Objekte."""
    def __init__(self, parent=None, art: str = "textfluss", mit_text: bool = False):
        """Baut LayoutOptionenObjekt auf."""
        super().__init__(parent, art, mit_text)
        self._kopf_mit_schliessen()
        self._kacheln_gross()
        self.layout().setAlignment(self.zeile, Qt.AlignLeft)
        self._gruppe = self.r_mit.group()
        for r in (self.r_mit, self.r_fest):
            r.toggled.connect(lambda an, g=self._gruppe: an and g.setExclusive(True))       # nach der ersten Wahl wieder „genau eins“
        self.setze(art)

    # ---- Kopf mit ✕ ----------------------------------------------------------------------------------------------------------
    def _kopf_mit_schliessen(self) -> None:
        """Kopf um Schließknopf ergänzen."""
        v = self.layout()
        kopf = v.itemAt(0).widget()
        v.removeWidget(kopf)
        x = werkzeugknopf("fest", "✕", groesse=GROESSE_SCHLIESSEN_KNOPF, hand=True, tooltip="Schließen", name="Schließen", aktion=self.close)
        reihe = _reihe("standard")
        reihe.addWidget(kopf, 1); reihe.addWidget(x)
        v.insertLayout(0, reihe)

    # ---- größere Kacheln -----------------------------------------------------------------------------------------------------
    def _kacheln_gross(self) -> None:
        """Kacheln vergrößern."""
        v = self.layout()
        alt_zeile, alt_umbruch = self.zeile, self.umbruch
        self.zeile = KachelFeld(spalten=1, groesse=KACHEL, mit_text=False)
        self.zeile.hinzu("textfluss", "Im Textfluss", umbruch_zeichner("textfluss"))
        self.umbruch = KachelFeld(spalten=3, groesse=KACHEL, mit_text=False)
        for schl, text in UMBRUCH:
            self.umbruch.hinzu(schl, text, umbruch_zeichner(schl))
        for alt, neu in ((alt_zeile, self.zeile), (alt_umbruch, self.umbruch)):
            v.replaceWidget(alt, neu); alt.hide(); alt.deleteLater()
            neu.gewaehlt.connect(self._klick)

    # ---- Vorwahl der Radios --------------------------------------------------------------------------------------------------
    @property
    def verschieben_wahl(self) -> str | None:
        """Gewähltes Verschiebeverhalten."""
        return "mit_text" if self.r_mit.isChecked() else "fest" if self.r_fest.isChecked() else None

    @verschieben_wahl.setter
    def verschieben_wahl(self, wahl: str | None) -> None:
        """Verschiebeverhalten anzeigen."""
        for r in (self.r_mit, self.r_fest):
            r.blockSignals(True)
        if wahl is None:
            self._gruppe.setExclusive(False)
            self.r_mit.setChecked(False); self.r_fest.setChecked(False)
        else:
            self._gruppe.setExclusive(True)
            (self.r_mit if wahl == "mit_text" else self.r_fest).setChecked(True)
        for r in (self.r_mit, self.r_fest):
            r.blockSignals(False)
