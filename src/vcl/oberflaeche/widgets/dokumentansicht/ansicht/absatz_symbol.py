"""Absatz-Layout-Symbol: ein kleiner Knopf links neben dem Absatz der Schreibmarke (Absatzzeichen mit Pfeil). Sein Menü bietet
„Absatzformat zurücksetzen“ (Befehl ``absatzFormatZuruecksetzen``) und „Symbol vom Absatz-Layout ausblenden“ (Schalter ``ui/absatz_symbol``
in den Optionen ▸ Ansicht, dort auch wieder einzuschalten).

    AbsatzSymbol(editor)       # hängt sich an den Editor (``KernEditor``)

Der Knopf ist ein Kind des Sichtbereichs. In Tabellen bleibt er weg (dort sitzen die Tabellengriffe), ebenso bei Auswahl über mehrere Absätze,
im Nur-Lesen-Modus und bei ausgeschaltetem Schalter.
"""
from __future__ import annotations
from writer.funktionen import bearbeiten as _bearbeiten

from PySide6.QtCore import QObject, QTimer, Qt
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QToolButton

from vcl.oberflaeche.widgets.menues.dropdown import MenueListe

from vcl.oberflaeche.widgets.bausteine.farben import Farbe
import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.bausteine.abstaende import DROPDOWN_GRIFF as GRIFF       # Seitenlänge der Griffe: eine Quelle in mass.py


def dunkel(symbol: str, px: int = 16) -> QIcon:
    """Symbol in dunkler Tinte für die hellen Knöpfe auf dem Papier."""
    return QIcon(symbole.symbol_pixmap(symbol, Farbe.TINTE, max(10, px)))
from vcl.oberflaeche.widgets.bausteine.interaktion import DropdownKnopf

OPTION = "ui/absatz_symbol"


class AbsatzSymbol(QObject):
    """Randsymbol zum aktuellen Absatz."""
    def __init__(self, ed):
        """Baut AbsatzSymbol auf."""
        super().__init__(ed)
        self.ed = ed
        self.pausiert = False                 # während eines Tabellen-Ziehvorgangs ruht die Neuberechnung
        vp = ed.ansicht
        self.knopf = b = DropdownKnopf(vp)
        b.groesse_rolle("griff", "dokument"); b.setFocusPolicy(Qt.NoFocus); b.setAutoRaise(False)
        b.setIcon(dunkel("pilcrow-left", 14)); b.setProperty("papierKnopf", "griff")
        b.setToolTip("Absatz-Layout")
        self.menue = m = MenueListe(b)
        self.a_zuruecksetzen = m.eintrag("Absatzformat zurücksetzen", self._zuruecksetzen)
        self.a_ausblenden = m.eintrag("Symbol vom Absatz-Layout ausblenden", self._ausblenden)
        b.menue_setzen(m, geteilt=False)
        b.hide()
        self._timer = QTimer(self); self._timer.setSingleShot(True); self._timer.setInterval(0); self._timer.timeout.connect(self.aktualisieren)
        for sig in (ed.markeBewegt, ed.auswahlGeaendert, ed.textGeaendert, ed.zoomChanged):
            sig.connect(self._timer.start)

    def sichtbar_soll(self) -> bool:
        """Wahr, wenn das Symbol gezeigt werden soll."""
        ed = self.ed
        a = _bearbeiten.auswahl(ed.kennung)
        if ed.nur_lesen() or not ed.opt(OPTION, True) or ed.tabelle_an_marke() is not None:
            return False
        return a.leer or a.anker.absatz_id == a.kopf.absatz_id

    def aktualisieren(self) -> None:
        """Symbol ein- oder ausblenden und positionieren."""
        if self.pausiert:
            return
        if not self.sichtbar_soll():
            self.knopf.hide(); return
        ansicht = self.ed.ansicht
        stelle = ansicht.ergebnis().cursor(_bearbeiten.auswahl(self.ed.kennung).kopf.absatz_id, 0)
        if stelle is None:
            self.knopf.hide(); return
        blatt = ansicht.blatt(stelle[0])
        x, y = blatt.left() + stelle[1].x * ansicht.zoom, blatt.top() + stelle[1].y * ansicht.zoom
        hoehe = 16 * ansicht.zoom
        self.knopf.move(int(max(1, x - GRIFF - 6)), int(y + max(0, (hoehe - GRIFF) // 2)))
        self.knopf.show(); self.knopf.raise_()

    def _zuruecksetzen(self) -> None:
        """Absatzformat zurücksetzen."""
        self.ed.fenster.befehle.absatzFormatZuruecksetzen()
        self.ed.fokus_setzen()

    def _ausblenden(self) -> None:
        """Symbol dauerhaft ausschalten."""
        self.ed.fenster.settings.set(OPTION, False)
        self.knopf.hide()
        self.ed.fokus_setzen()
