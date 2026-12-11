"""Das Popup „Layoutoptionen“ eines freien Objekts nach der Vorlage: größere Kacheln, beide Radios leer bei SmartArt. Ohne ✕: es schließt
wie jede Klappe mit einem Klick daneben.

    p = LayoutOptionenObjekt(parent, art, mit_text)
    p.verschieben_wahl = "mit_text" | "fest" | None            # None: keins gewählt (SmartArt); Werte aus ``vcl/oberflaeche/rendering/formen/bildlayout.verschieben_wahl``

Baut auf ``LayoutOptionen`` (layout_optionen.py, unverändert) auf; Signale und Bedienung sind dieselben.
"""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.zustaende import anwenden, spalte as _spalte

from PySide6.QtCore import QEvent, QSize, Qt
from PySide6.QtWidgets import QToolButton

from vcl.oberflaeche.widgets.bausteine.felder import KachelFeld
from vcl.oberflaeche.widgets.menues.objektmenues.layout_optionen import LayoutOptionen
from vcl.oberflaeche.widgets.bausteine.symbole import umbruch_zeichner
from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_LAYOUTOPTIONEN_KACHEL, GROESSE_OBJEKTLAYOUT_KACHEL, RAND_KEIN

KACHEL = QSize(*GROESSE_OBJEKTLAYOUT_KACHEL)                                   # wie in der Vorlage (bei 300 px Breite: 3 Kacheln = rund 160 px)
UMBRUCH = (("quadrat", "Quadrat"), ("passend", "Passend"), ("transparent", "Transparent"), ("obenunten", "Oben und Unten"),
           ("hinter", "Hinter den Text"), ("vor", "Vor dem Text"))


class LayoutOptionenObjekt(LayoutOptionen):
    """Layoutoptionen mit Positionswahl für Objekte."""
    def __init__(self, parent=None, art: str = "textfluss", mit_text: bool = False):
        """Baut LayoutOptionenObjekt auf."""
        super().__init__(parent, art, mit_text)
        self._kacheln_gross()
        self._gruppe = self.r_mit.group()
        for r in (self.r_mit, self.r_fest):
            r.toggled.connect(lambda an, g=self._gruppe: an and g.setExclusive(True))       # nach der ersten Wahl wieder „genau eins“
        self.setze(art)

    def einheitsmass(self) -> QSize:
        """Klappe im Dokument mit Einheitsmaß: dicht wie ein Dropdown (Rolle „popup“, Kacheln des Grundpopups), damit alles in die Höhe
        passt; die Kacheln verteilen sich über die Breite, der Inhalt steht oben."""
        art = self.zeile.aktuell() or self.umbruch.aktuell()
        self._kacheln_gross(QSize(*GROESSE_LAYOUTOPTIONEN_KACHEL))
        self.setze(art)
        anwenden(self.tafel.layout(), "popup")
        self.tafel.layout().addStretch(1)
        return super().einheitsmass()

    # ---- größere Kacheln -----------------------------------------------------------------------------------------------------
    def _kacheln_gross(self, kachel: QSize = KACHEL) -> None:
        """Kacheln in der Größe ``kachel`` neu anlegen (Vorgabe: größer als im Grundpopup)."""
        v = self.tafel.layout()
        alt_zeile, alt_umbruch = self.zeile, self.umbruch
        self.zeile = KachelFeld(spalten=1, groesse=kachel, mit_text=False)
        self.zeile.hinzu("textfluss", "Im Textfluss", umbruch_zeichner("textfluss"))
        self.umbruch = KachelFeld(spalten=3, groesse=kachel, mit_text=False)
        for schl, text in UMBRUCH:
            self.umbruch.hinzu(schl, text, umbruch_zeichner(schl))
        for alt, neu in ((alt_zeile, self.zeile), (alt_umbruch, self.umbruch)):
            v.replaceWidget(alt, neu); alt.hide(); alt.deleteLater()
            neu.gewaehlt.connect(self._klick)
        v.setAlignment(self.zeile, Qt.AlignLeft)
        next(iter(self.umbruch.knoepfe.values())).installEventFilter(self)

    def eventFilter(self, obj, ev) -> bool:
        """„Mit Text in Zeile“ ist so breit wie die erste Umbruch-Kachel: beide stehen bündig untereinander, auch wenn sich die Umbruch-Kacheln
        über die Breite verteilen."""
        if ev.type() == QEvent.Resize and obj is next(iter(self.umbruch.knoepfe.values()), None):
            self.zeile.setFixedWidth(ev.size().width())
        return super().eventFilter(obj, ev)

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
