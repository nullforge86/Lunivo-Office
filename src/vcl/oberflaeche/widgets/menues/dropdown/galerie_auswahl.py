"""Galerie-Popup wie die Stilklappe in WPS: Kacheln mit dem Namen in der jeweiligen Schrift (Formatvorlagen; mit ``probe`` eine Textprobe
und der Name darunter), in Spalten, mit Rollbalken und Aktionen darunter.

Das Popup kennt seinen Aufrufer nicht. Es meldet nur den Schlüssel der gewählten Kachel (``gewaehlt``) und welche gerade unter
der Maus liegt (``ueberfahren`` / ``verlassen``, für die Live-Vorschau).
"""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf_baustein

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from typing import Callable

from PySide6.QtCore import QRectF, QSize, Qt, Signal
from PySide6.QtGui import QColor, QFont, QFontMetrics, QIcon, QPainter, QPalette, QPen, QPixmap
from PySide6.QtWidgets import QApplication, QFrame, QMenu, QPushButton, QScrollArea, QWidget, QWidgetAction
from vcl.oberflaeche.widgets.menues.dropdown.zeile import dropdown_zeile
from vcl.oberflaeche.widgets.bausteine.schrift import text_label, trennlinie
import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.bausteine.zustaende import kachel_gitter
from vcl.oberflaeche.widgets.bausteine.abstaende import STIFT_GALERIE_AKTUELL
from vcl.oberflaeche.widgets.bausteine.abstaende import GALERIE_KACHEL_LUECKE, GALERIE_RAND_BREIT, GALERIE_RAND_UNTEN, RADIUS_ZEICHNUNG_MITTEL, SCHRIFT_GALERIE_ABZUG_PT, SCHRIFT_GALERIE_BESCHRIFTUNG_PT
from vcl.oberflaeche.widgets.bausteine.abstaende import DROPDOWN_INNEN_GALERIE, ABSTAND_ENG, ABSTAND_NORMAL, GROESSE_GALERIE_KACHEL, ICON_GROSS, RAND_KEIN, RAND_PANEL_KLEIN
from vcl.oberflaeche.widgets.menues.dropdown.menue_liste import MenueListe
from vcl.oberflaeche.widgets.menues.dropdown.daten_menue import MenueAnschluss
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t


class _Kachel(QWidget):
    """Kachel einer Galerie."""
    klick = Signal(str)
    darueber = Signal(str)
    weg = Signal()
    kontext = Signal(str, object)

    def __init__(self, schluessel: str, name: str, probe: str, schrift: QFont, farbe: str | None, groesse: QSize, aktuell: bool, tipp: str):
        """Baut _Kachel auf."""
        super().__init__()
        self.schluessel, self.name, self.probe, self.farbe, self.aktuell = schluessel, name, probe, farbe, aktuell
        self.setFixedSize(groesse)
        f = QFont(schrift)                                         # Probe bzw. Name wird so klein, dass sie in die Kachel passt
        while f.pointSizeF() > 8 and QFontMetrics(f).horizontalAdvance(probe or name) > groesse.width() - 14:
            f.setPointSizeF(f.pointSizeF() - SCHRIFT_GALERIE_ABZUG_PT)
        self.schrift = f
        self.setToolTip(tipp or name)
        self.setCursor(Qt.PointingHandCursor)
        self._ueber = False

    def enterEvent(self, e):
        """Reagiert, wenn die Maus das Widget betritt."""
        self._ueber = True; self.update(); self.darueber.emit(self.schluessel)

    def leaveEvent(self, e):
        """Reagiert, wenn die Maus das Widget verlässt."""
        self._ueber = False; self.update(); self.weg.emit()

    def contextMenuEvent(self, e):
        """Öffnet das Kontextmenü."""
        self.kontext.emit(self.schluessel, e.globalPos())

    def mouseReleaseEvent(self, e):
        """Reagiert auf das Loslassen einer Maustaste."""
        if e.button() == Qt.LeftButton and self.rect().contains(e.position().toPoint()):
            self.klick.emit(self.schluessel)

    def paintEvent(self, _e):
        """Zeichnet das Widget."""
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        r = QRectF(self.rect()).adjusted(DROPDOWN_INNEN_GALERIE, DROPDOWN_INNEN_GALERIE, -DROPDOWN_INNEN_GALERIE, -DROPDOWN_INNEN_GALERIE)
        if self._ueber or self.aktuell:
            hell = QColor(self.palette().highlight().color()); hell.setAlpha(55 if self._ueber else 30)
            p.setPen(QPen(self.palette().highlight().color(), STIFT_GALERIE_AKTUELL if self.aktuell else 1)); p.setBrush(hell)
            p.drawRoundedRect(r, RADIUS_ZEICHNUNG_MITTEL, RADIUS_ZEICHNUNG_MITTEL)
        text = QColor(self.farbe) if self.farbe else self.palette().color(self.foregroundRole())
        p.setPen(text); p.setFont(self.schrift)
        if not self.probe:                                         # wie WPS: nur der Name, in der Schrift und Farbe der Vorlage
            p.drawText(r, Qt.AlignCenter | Qt.TextSingleLine, QFontMetrics(self.schrift).elidedText(self.name, Qt.ElideRight, int(r.width())))
            p.end()
            return
        proberect = QRectF(4, 4, self.width() - 8, self.height() - 24)
        p.drawText(proberect, Qt.AlignHCenter | Qt.AlignVCenter | Qt.TextSingleLine, QFontMetrics(self.schrift).elidedText(self.probe, Qt.ElideRight, int(proberect.width())))
        f = QFont(self.font()); f.setPointSizeF(SCHRIFT_GALERIE_BESCHRIFTUNG_PT); p.setFont(f)
        p.setPen(self.palette().color(self.foregroundRole()))
        p.drawText(QRectF(2, self.height() - 20, self.width() - 4, 18), Qt.AlignCenter,
                   QFontMetrics(f).elidedText(self.name, Qt.ElideRight, self.width() - 8))
        p.end()


class GalerieAuswahl(MenueListe):
    """Meldet den Schlüssel der gewählten Kachel."""

    gewaehlt = Signal(str)
    ueberfahren = Signal(str)
    verlassen = Signal()
    kontext = Signal(str, object)            # Rechtsklick auf eine Kachel: Schlüssel, Bildschirmposition

    def __init__(self, parent=None, *, titel: str = "", spalten: int = 4, kachel: QSize = QSize(*GROESSE_GALERIE_KACHEL), zeilen_sichtbar: int = 6):
        """Baut GalerieAuswahl auf."""
        super().__init__(parent)
        self._spalten, self._kachel, self._zeilen = spalten, kachel, zeilen_sichtbar
        self._n = 0
        self.kacheln: dict[str, _Kachel] = {}
        wid = QWidget()
        self._v = _spalte("panel", wid)
        if titel:
            t = text_label(titel, fett=True, umbruch=False)          # Überschrift wie in WPS: fett in Textfarbe
            self._v.addWidget(t)
        halter = QWidget()
        self._gitter = kachel_gitter((), spalten, eltern=halter, abstand=ABSTAND_ENG, oben_links=True)
        self._rolle = QScrollArea(); self._rolle.setWidget(halter); self._rolle.setWidgetResizable(True)
        self._rolle.setFrameShape(QFrame.NoFrame)
        self._rolle.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self._rolle.setFixedWidth(spalten * (kachel.width() + GALERIE_KACHEL_LUECKE) + GALERIE_RAND_BREIT)
        self._rolle.setFixedHeight(zeilen_sichtbar * (kachel.height() + GALERIE_KACHEL_LUECKE))
        self._v.addWidget(self._rolle)
        self._trenner = None
        self.widget(wid)

    def kachel(self, schluessel: str, name: str, schrift: QFont, *, probe: str = "", farbe: str | None = None,
               aktuell: bool = False, tipp: str = "") -> None:
        """Kachel anlegen: ohne ``probe`` steht der Name in ``schrift`` (wie WPS), mit ``probe`` die Probe und der Name darunter."""
        k = _Kachel(schluessel, name, probe, schrift, farbe, self._kachel, aktuell, tipp)
        k.klick.connect(lambda s: (self.gewaehlt.emit(s), self.close()))
        k.darueber.connect(self.ueberfahren.emit); k.weg.connect(self.verlassen.emit); k.kontext.connect(self.kontext.emit)
        self._gitter.addWidget(k, self._n // self._spalten, self._n % self._spalten)
        self._n += 1
        zeilen = min(self._zeilen, -(-self._n // self._spalten))
        self._rolle.setFixedHeight(zeilen * (self._kachel.height() + GALERIE_KACHEL_LUECKE) + GALERIE_RAND_UNTEN)
        self.kacheln[schluessel] = k

    def aktion(self, text: str, fn: Callable, symbol: QIcon | None = None, *, haken: bool | None = None, aktiv: bool = True) -> QPushButton:
        """Zeile unter der Galerie (z. B. „Neue Formatvorlage …“); schließt das Popup und ruft ``fn``.
        ``haken`` (True/False) macht daraus einen Schalter mit Haken vorn; ``fn`` bekommt dann den neuen Zustand."""
        if self._trenner is None:
            self._trenner = trennlinie(tief=True)
            self._v.addWidget(self._trenner)
        b = knopf_baustein("standard", text, ohne_rand=True, aktiv=aktiv)
        dropdown_zeile(b)
        b.setIconSize(QSize(ICON_GROSS, ICON_GROSS))
        if haken is not None:
            b.setCheckable(True); b.setChecked(haken)
            haken_symbol = self._haken_symbol()
            leer = QPixmap(18, 18); leer.fill(Qt.transparent)
            zeige = lambda an: b.setIcon(haken_symbol if an else QIcon(leer))
            zeige(haken); b.toggled.connect(zeige)
            b.clicked.connect(lambda an: (self.verlassen.emit(), self.close(), fn(an)))
        else:
            if symbol is not None:
                b.setIcon(symbol)
            b.clicked.connect(lambda: (self.verlassen.emit(), self.close(), fn()))
        self._v.addWidget(b)
        return b

    def zeilen_aus_daten(self, zeilen: list, anschluss: MenueAnschluss) -> None:
        """Die Zeilen unter der Galerie aus einer Datenbeschreibung: ``text`` (Stichwort aus ``texte.json``), ``symbol``, ``aktion``;
        ``haken`` bzw. ``aktiv`` nennen einen Zustand des Anschlusses (Schalter mit Haken bzw. wählbar)."""
        for z in zeilen:
            self.aktion(_t(z["text"]), anschluss.aktionen[z["aktion"]], symbole.symbolbild(z["symbol"], ICON_GROSS) if z.get("symbol") else None,
                        haken=bool(anschluss.zustaende[z["haken"]]()) if "haken" in z else None,
                        aktiv=bool(anschluss.zustaende[z["aktiv"]]()) if "aktiv" in z else True)

    @staticmethod
    def _haken_symbol() -> QIcon:
        """Häkchensymbol."""
        return symbole.symbolbild("check", ICON_GROSS)
