"""Kachel-Auswahl: ein Popup mit Bildchen im Raster und einem „Mehr …“-Fuß (Aufzählung, Vorlagen, Ränder, Deckblätter …)."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf, werkzeugknopf

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from typing import Callable

from PySide6.QtCore import QRectF, QSize, Qt, Signal
from PySide6.QtGui import QIcon, QPainter, QPixmap
from PySide6.QtWidgets import QApplication, QFrame, QLabel, QMenu, QPushButton, QScrollArea, QToolButton, QWidget, QWidgetAction
from vcl.oberflaeche.widgets.menues.dropdown import dropdown_zeile
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_stil, trennlinie
from vcl.oberflaeche.widgets.bausteine.zustaende import kachel_gitter
from vcl.oberflaeche.widgets.bausteine.abstaende import RASTER_BESCHRIFTUNG_ZUGABE, RASTER_KACHEL_ZUGABE, SCHRIFT_RASTER_TEXT_ABZUG_PX, SCHRIFT_RASTER_TEXT_MIN_PX
from vcl.oberflaeche.widgets.bausteine.abstaende import RASTER_ROLLE_ZUGABE, SCHRIFT_RASTER_ZAHL_PX
from vcl.oberflaeche.widgets.bausteine.abstaende import SCHRIFT_GRUPPENTITEL_PX, ABSTAND_ENG, ABSTAND_KLEIN, GROESSE_RASTERKACHEL_RAND, GROESSE_RASTER_STANDARD_KACHEL, RAND_PANEL_KLEIN, RAND_RASTER_FUSS
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from vcl.oberflaeche.widgets.bausteine.symbole import raster_symbol


def textkachel(text: str, pixel: int = 17) -> Callable:
    """Zeichenfunktion für eine Kachel, die nur ein Zeichen oder kurzes Wort zeigt (Symbole, Einheiten)."""
    def f(p: QPainter, r: QRectF) -> None:
        """Textkachel zeichnen."""
        schrift = p.font(); schrift.setPixelSize(pixel if len(text) == 1 else max(SCHRIFT_RASTER_TEXT_MIN_PX, pixel - SCHRIFT_RASTER_TEXT_ABZUG_PX)); p.setFont(schrift)
        p.setPen(QApplication.palette().text().color()); p.drawText(r, Qt.AlignCenter, text)
    return f


def zeilenkachel(bild, titel: str, angaben: list[str] = (), spalten: int = 1, bild_breite: int = 44, titel_fett: bool = True) -> Callable:
    """Zeichenfunktion für eine Listenzeile: links ein Bildchen (Zeichner), daneben der Titel fett und darunter die Angaben,
    auf Wunsch zweispaltig (Ränder: „Oben: 25 mm   Unten: 25 mm“). Für ``RasterAuswahl`` mit ``spalten=1``.
    ``titel_fett=False``: Zeilen ohne Angaben, deren Titel der ganze Text ist (Varianten eines Diagrammelements)."""
    def f(p: QPainter, r: QRectF) -> None:
        """Zeilenkachel mit Bild zeichnen."""
        if bild is not None:
            bild(p, QRectF(r.left() + 2, r.top() + 4, bild_breite, r.height() - 8))
        x = r.left() + bild_breite + 12
        zeilen = 1 + (len(angaben) + spalten - 1) // spalten
        h = r.height() / zeilen if angaben else r.height()
        schrift = p.font(); schrift.setPixelSize(SCHRIFT_RASTER_ZAHL_PX); schrift.setBold(titel_fett); p.setFont(schrift)
        p.setPen(QApplication.palette().text().color())
        p.drawText(QRectF(x, r.top(), r.right() - x, h), Qt.AlignLeft | Qt.AlignVCenter, titel)
        schrift.setBold(False); p.setFont(schrift)
        breite = (r.right() - x) / spalten
        for i, t in enumerate(angaben):
            z, s = divmod(i, spalten)
            p.drawText(QRectF(x + s * breite, r.top() + (z + 1) * h, breite, h), Qt.AlignLeft | Qt.AlignVCenter, t)
    return f


class RasterAuswahl(MenueListe):
    """Meldet den Schlüssel der gewählten Kachel."""

    gewaehlt = Signal(str)

    def __init__(self, parent=None, *, titel: str = "", spalten: int = 4, groesse: QSize = QSize(*GROESSE_RASTER_STANDARD_KACHEL), beschriftet: bool = False,
                 hoehe_max: int = 0):
        """``beschriftet``: der Name steht unter dem Bild (Seitenzahl-, Wasserzeichen-, Gleichungsgalerie), sonst nur im Tipp.
        ``hoehe_max``: lange Galerien (Designs, Schriftarten) rollen ab dieser Höhe; der Fuß bleibt darunter stehen."""
        super().__init__(parent)
        self._spalten, self._groesse, self._beschriftet = spalten, groesse, beschriftet
        self._wid = QWidget()
        self._v = _spalte("panel", self._wid)
        self._fuss_v, self._rollen, self._hoehe_max = self._v, None, hoehe_max
        self._fuss_eingerechnet: list[QPushButton] = []
        self._bilder: dict = {}                       # Schlüssel → (Zeichner, aktiv): im Einheitsmaß werden die Kacheln neu gezeichnet
        self._fuss_anfang: QWidget | None = None      # erste Zeile des Fußes: im Einheitsmaß steht der Fuß unten
        if hoehe_max:
            aussen = QWidget(); self._fuss_v = _spalte("eng", aussen)
            self._rollen = QScrollArea(); self._rollen.setWidgetResizable(True); self._rollen.setFrameShape(QFrame.NoFrame)
            self._rollen.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff); self._rollen.setWidget(self._wid)
            self._fuss_v.addWidget(self._rollen)
            self.aboutToShow.connect(self._rollen_masse)
        if titel:
            t = QLabel(titel); hinweis_stil(t, zusatz="font-size: " f"{SCHRIFT_GRUPPENTITEL_PX}" "px;")
            self._v.addWidget(t)
        self._gitter = kachel_gitter((), self._spalten, abstand=ABSTAND_KLEIN, rest_dehnt=True)          # Kacheln bleiben links beisammen, auch wenn ein anderer Abschnitt breiter ist
        self._v.addLayout(self._gitter)
        self._n = 0
        self.knoepfe: dict[str, QToolButton] = {}
        self._gitter_je: dict = {}          # Schlüssel → Raster seines Abschnitts
        self.widget(self._fuss_v.parentWidget() if self._rollen else self._wid)

    def _rollen_masse(self) -> None:
        """Größe des Rollbereichs bestimmen."""
        inhalt = self._wid.sizeHint()
        fuss = sum(k.sizeHint().height() + self._fuss_v.spacing() for k in self._fuss_eingerechnet)      # eingerechnete Fußzeilen zählen zur Höhe der Galerie
        self._rollen.setFixedSize(inhalt.width() + self._rollen.verticalScrollBar().sizeHint().width() + RASTER_ROLLE_ZUGABE,
                                  min(inhalt.height(), max(0, self._hoehe_max - fuss)))

    def kachel(self, schluessel: str, beschriftung: str = "", bild=None, *, aktuell: bool = False, aktiv: bool = True) -> QToolButton:
        """``aktiv=False``: die Kachel bleibt sichtbar, aber grau (blass gezeichnet) und nicht wählbar."""
        b = werkzeugknopf("standard", flach=False)
        b.setIcon(raster_symbol(bild, self._groesse, blass=not aktiv)); b.setIconSize(self._groesse); b.setEnabled(aktiv)
        b.setToolTip(beschriftung or schluessel); b.setAccessibleName(beschriftung or schluessel); b.setCheckable(True); b.setChecked(aktuell)
        b.setFixedSize(self._groesse + QSize(*GROESSE_RASTERKACHEL_RAND))
        if self._beschriftet:
            b.setToolButtonStyle(Qt.ToolButtonTextUnderIcon)
            b.setText(b.fontMetrics().elidedText(beschriftung or schluessel, Qt.ElideRight, self._groesse.width() + 4))
            b.setFixedSize(self._groesse + QSize(RASTER_KACHEL_ZUGABE[0], RASTER_KACHEL_ZUGABE[1] + b.fontMetrics().height() + RASTER_BESCHRIFTUNG_ZUGABE))
        b.clicked.connect(lambda _c=False, k=schluessel: self._klick(k))
        self._gitter.addWidget(b, self._n // self._spalten, self._n % self._spalten)
        self._n += 1
        self.knoepfe[schluessel] = b
        self._gitter_je[schluessel] = self._gitter
        self._bilder[schluessel] = (bild, aktiv)
        return b

    def einheitsmass(self) -> QSize:
        """Klappe im Dokument mit Einheitsmaß: die Kacheln füllen die Breite (ihr Seitenverhältnis bleibt), die Kacheln stehen oben, der Fuß unten."""
        innen = self.einheit_innen()
        if not self._beschriftet and self._rollen is None and self.knoepfe:
            m = self._v.contentsMargins()
            zugabe, _zugabe_hoch = GROESSE_RASTERKACHEL_RAND
            frei = innen.width() - m.left() - m.right() - (self._spalten - 1) * ABSTAND_KLEIN
            breite = frei // self._spalten - zugabe
            self._groesse = QSize(breite, breite * self._groesse.height() // self._groesse.width())
            for schl, b in self.knoepfe.items():
                bild, aktiv = self._bilder[schl]
                b.setIcon(raster_symbol(bild, self._groesse, blass=not aktiv)); b.setIconSize(self._groesse)
                b.setFixedSize(self._groesse + QSize(*GROESSE_RASTERKACHEL_RAND))
        if self._fuss_anfang is not None and self._fuss_v is self._v:
            self._v.insertStretch(self._v.indexOf(self._fuss_anfang), 1)
        else:
            self._v.addStretch(1)
        return super().einheitsmass()

    def versetzen(self, schluessel: str, platz: int) -> None:
        """Eine Kachel in ihrem Abschnitt auf den Rasterplatz ``platz`` rücken (z. B. „Hinzufügen“ direkt hinter die sichtbaren eigenen)."""
        b, gitter = self.knoepfe[schluessel], self._gitter_je[schluessel]
        gitter.removeWidget(b)
        gitter.addWidget(b, platz // self._spalten, platz % self._spalten)

    def bild_setzen(self, schluessel: str, bild, beschriftung: str = "") -> None:
        """Bild und Tipp einer vorhandenen Kachel wechseln (z. B. „zuletzt verwendet“ vor dem Aufklappen)."""
        b = self.knoepfe[schluessel]
        b.setIcon(raster_symbol(bild, self._groesse)); b.setToolTip(beschriftung or schluessel); b.setAccessibleName(beschriftung or schluessel)
        self._bilder[schluessel] = (bild, True)

    def abschnitt(self, titel: str) -> None:
        """Neuer Abschnitt mit eigener Überschrift und eigenem Raster darunter (z. B. „Benutzerdefinierte Symbole:“)."""
        t = QLabel(titel); hinweis_stil(t, zusatz="font-size: " f"{SCHRIFT_GRUPPENTITEL_PX}" "px;")
        self._v.addWidget(t)
        self._gitter = kachel_gitter((), self._spalten, abstand=ABSTAND_KLEIN, rest_dehnt=True)          # Kacheln bleiben links beisammen, auch wenn ein anderer Abschnitt breiter ist
        self._v.addLayout(self._gitter)
        self._n = 0

    def kacheln(self, eintraege, aktuell: str | None = None) -> None:
        """``eintraege``: Liste aus (schluessel, beschriftung, bild)."""
        for schl, text, bild in eintraege:
            self.kachel(schl, text, bild, aktuell=schl == aktuell)

    def fuss(self, text: str, aktion: Callable, symbol: str | None = None, einrechnen: bool = False, als_knopf: bool = False) -> QPushButton:
        """Zeile unter dem Raster, z. B. „Weitere Aufzählungszeichen …“, auf Wunsch mit Symbol davor. ``einrechnen``: die Zeile zählt zur Höhe
        ``hoehe_max`` der Galerie (das Raster rollt entsprechend früher), damit das Menü mit ihr nicht höher wird. ``als_knopf``: statt der
        flachen Menüzeile der Standardknopf des Baukastens, betont wie „OK“ in den Fenstern."""
        if als_knopf:
            b = knopf("standard", text, symbol=symbol, standard=True)
        else:
            b = knopf("standard", text, symbol=symbol, ohne_rand=True); dropdown_zeile(b)
        b.clicked.connect(lambda: (self.close(), aktion()))
        self._fuss_v.addWidget(b)
        self._fuss_anfang = self._fuss_anfang or b
        if einrechnen:
            self._fuss_eingerechnet.append(b)
        return b

    def trenner(self) -> None:
        """Dünne Linie im Fuß (vor „Benutzerdefinierte Seitenränder …“ u. ä.)."""
        l = trennlinie()
        self._fuss_v.addWidget(l)
        self._fuss_anfang = self._fuss_anfang or l

    def kopf(self, widget: QWidget) -> None:
        """Eine Leiste über den Kacheln (z. B. „Stil | Hochformat | Querformat“ bei den Deckblättern)."""
        self._v.insertWidget(0, widget)

    def zeile(self, widget: QWidget) -> None:
        """Eine Leiste unter den Kacheln und über dem Fuß (z. B. die Farbpunkte „Themenfarbe“ bei den Formstilen)."""
        self._v.addWidget(widget)

    def leeren(self, groesse: QSize | None = None) -> None:
        """Alle Kacheln entfernen (auf Wunsch mit neuer Kachelgröße), um sie neu zu füllen; Kopf und Fuß bleiben."""
        for b in self.knoepfe.values():
            self._gitter.removeWidget(b); b.hide(); b.deleteLater()
        self.knoepfe = {}
        self._bilder = {}
        self._n = 0
        if groesse is not None:
            self._groesse = groesse

    def neu_messen(self) -> None:
        """Nach ``leeren`` und neuem Füllen bei offenem Menü: Größe an die neuen Kacheln anpassen."""
        if self._rollen is not None:
            self._rollen_masse()
        self.adjustSize()

    def _klick(self, schluessel: str) -> None:
        """Wahl melden und schließen."""
        self.gewaehlt.emit(schluessel)
        self.close()
