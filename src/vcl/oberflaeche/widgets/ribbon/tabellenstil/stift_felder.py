"""Die Felder des Rahmenstifts: Linienart, Linienstärke und der Knopf der Linienfarbe."""
from __future__ import annotations

from collections.abc import Callable

from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import QWidget

from writer.funktionen.tabellenstil import OHNE_LINIE, breiten, breitentext
from vcl.oberflaeche.rendering.formen.flaechen import LINIENARTEN, strich_zeichner
from vcl.oberflaeche.widgets.bausteine.abstaende import BREITE_TABELLENSTIL_LINIENART, BREITE_TABELLENSTIL_STAERKE, GROESSE_LINIENART_AUSWAHL_BILD, ICON_NORMAL
from vcl.oberflaeche.widgets.bausteine.interaktion import DropdownKnopf
from vcl.oberflaeche.widgets.bausteine.zustaende import reihe
import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.menues.auswahl import StrichAuswahl
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld, MenueListe
from vcl.oberflaeche.widgets.menues.objektmenues import linien_symbol


def _strich(art: str) -> Callable:
    """Zeichenfunktion einer Linienart."""
    if art != OHNE_LINIE:
        return strich_zeichner(art)

    def zeichnen(p, rechteck, farbe):
        """Text „Kein Rahmen“ zeichnen."""
        p.setPen(farbe)
        p.drawText(rechteck, Qt.AlignVCenter | Qt.AlignLeft, "Kein Rahmen")
    return zeichnen


def linienart_feld(art: str, setzen: Callable[[str], None]) -> QWidget:
    """Auswahlfeld der Linienarten."""
    eintraege = [(OHNE_LINIE, _strich(OHNE_LINIE), "Kein Rahmen")]
    eintraege.extend((schluessel, _strich(schluessel), werte[0]) for schluessel, werte in LINIENARTEN.items())
    feld = StrichAuswahl(eintraege)
    feld.setze(art)
    feld.setFixedWidth(BREITE_TABELLENSTIL_LINIENART)
    feld.setToolTip("Linienart")
    feld.setAccessibleName("Linienart")
    feld.gewaehlt.connect(setzen)
    return feld


class _StaerkeMitFarbe(QWidget):
    """Wirt von Linienstärke und Farbknopf; das Stiftsymbol zeigt die gewählte Linienfarbe."""

    def __init__(self, farbknopf: DropdownKnopf, farbe: Callable[[], str]):
        """Baut _StaerkeMitFarbe auf."""
        super().__init__()
        self._knopf, self._farbe = farbknopf, farbe

    def auffrischen(self) -> None:
        """Stiftsymbol in der Farbe zeigen."""
        farbe = self._farbe()
        self._knopf.setIcon(symbole.symbolbild("pen-line", ICON_NORMAL, farbe) if farbe else symbole.symbolbild("pen-line", ICON_NORMAL))


def staerke_feld(breite_pt: float, setzen: Callable[[float], None], farbmenue: MenueListe, farbwert: Callable[[], str]) -> QWidget:
    """Linienstärke und daneben der Knopf, der die Farbpalette öffnet."""
    farbe = DropdownKnopf()
    host = _StaerkeMitFarbe(farbe, farbwert)
    h = reihe("eng", host)
    feld = Auswahlfeld()
    feld.setIconSize(QSize(*GROESSE_LINIENART_AUSWAHL_BILD))
    for b in breiten():
        feld.addItem(linien_symbol("einfach", breite_pt=b), breitentext(b), b)
    feld.setCurrentIndex(max(0, feld.findData(breite_pt)))
    feld.setFixedWidth(BREITE_TABELLENSTIL_STAERKE)
    feld.setToolTip("Linienstärke")
    feld.setAccessibleName("Linienstärke")
    feld.activated.connect(lambda i: setzen(float(feld.itemData(i))))
    farbe.setAutoRaise(True)
    host.auffrischen()
    farbe.setToolTip("Linienfarbe")
    farbe.setAccessibleName("Linienfarbe")
    farbe.menue_setzen(farbmenue, geteilt=False, besitzen=True)
    h.addWidget(feld)
    h.addWidget(farbe)
    return host
