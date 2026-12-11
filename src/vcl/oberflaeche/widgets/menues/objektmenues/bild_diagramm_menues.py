"""Menüs und Galerien der Reiter „Bildtools“ und „Diagrammtools“ (nur Aussehen; jede Wahl ruft einen Befehl des Bandes).

``zuschneiden_menue(b)``  Klappe von „Zuschneiden“: oben die Reiter „Nach Form zuschneiden“ / „Nach Skala zuschneiden“, darunter die Formen nach
                          Gruppen (Rechteck, Standardformen, Blockpfeile …) oder die Seitenverhältnisse, unten „Form und Größe zurücksetzen“.
``diagramm_stile_galerie(b)``  die vier Stilkacheln im Band samt Menü; ``diagramm_stile_menue(b)`` ist dasselbe Menü neben dem markierten Diagramm.
``KLAPPEN`` und ``GALERIEN`` melden diese Bausteine dem Band (``vcl/oberflaeche/widgets/ribbon/band/band_leiste.py``) unter dem Namen aus dem Reiter-Plan.
Die Daten kommen aus ``vcl/oberflaeche/rendering/formen/bildbearbeitung/bildzuschnitt.py`` (Formen, Seitenverhältnisse) und ``vcl/oberflaeche/rendering/diagramme/diagramm.py`` (Stile); gerechnet wird hier nichts.
"""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf, werkzeugknopf

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from PySide6.QtCore import QPointF, QRectF, QSize, Qt
from PySide6.QtGui import QColor, QIcon, QPainter, QPen, QPixmap
from PySide6.QtWidgets import QFrame, QLabel, QMenu, QPushButton, QScrollArea, QStackedWidget, QToolButton, QWidget, QWidgetAction

from vcl.oberflaeche.widgets.menues.dropdown import dropdown_zeile
from vcl.oberflaeche.widgets.bausteine.schrift import trennlinie
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.widgets.bausteine.zustaende import abschnittsband, reiter_knopf_stil
from vcl.oberflaeche.widgets.menues.auswahl import RasterAuswahl
from vcl.oberflaeche.widgets.bausteine.zustaende import kachel_gitter
import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.bausteine.abstaende import DROPDOWN_KACHEL_ABZUG_FLACH, RADIUS_ZEICHNUNG_FEIN, STIFT_BILDCHEN_LINIE
from vcl.oberflaeche.widgets.bausteine.abstaende import (
    DROPDOWN_FORMEN_SPALTEN, DROPDOWN_KACHEL, DROPDOWN_KACHEL_ABSTAND, DROPDOWN_ROLLRAND, HOEHE_FORMENMENUE, ABSTAND_ENG, GROESSE_DIAGRAMMSTIL_KACHEL,
    GROESSE_FORMBILD_KACHEL, ICON_GROSS, ICON_KNOPF_GROSS, RAND_ZUSCHNEIDEN_KACHELN,
)
import vcl.oberflaeche.rendering.formen.katalog as K
import vcl.oberflaeche.rendering.formen.bildbearbeitung as BZ
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from writer.anbindung import stile_aus_diagramm_stile_modell, farben

STIL_KACHEL = QSize(*GROESSE_DIAGRAMMSTIL_KACHEL)       # Vorschau eines Diagrammstils
BAND_STILE = 4                    # so viele Stilkacheln stehen im Band; der Pfeil daneben öffnet alle


# ---- Zuschneiden --------------------------------------------------------------------------------------------------------------
def _form_bild(name: str) -> QIcon:
    """Vorschaubild einer Form."""
    pm = QPixmap(QSize(*GROESSE_FORMBILD_KACHEL)); pm.fill(Qt.transparent)
    p = QPainter(pm); p.setRenderHint(QPainter.Antialiasing)
    p.setPen(QPen(QColor(Farbe.AKZENT), STIFT_BILDCHEN_LINIE)); p.setBrush(Qt.NoBrush)
    p.drawPath(K.form_pfad(name, QRectF(4, 4, 20, 20)))
    p.end()
    return QIcon(pm)


def _abschnittsleiste(text: str) -> QLabel:
    """Abschnittsband im Menü."""
    return abschnittsband(text)


def zuschneiden_menue(b, einheitlich: bool = False) -> QMenu:
    """Die Klappe „Zuschneiden“ nach der Vorlage; ``b`` ist der Befehlsbaustein (``bildZuschneidenForm/Skala/Zuruecksetzen``).
    ``einheitlich``: für die Klappe der Schnellleiste im Dokument (danach ``einheitsmass()``) – so viele Formen je Zeile, wie ins Einheitsmaß
    passen; die Listen füllen die Höhe."""
    m = MenueListe(b.w)
    wid = QWidget()
    v = _spalte("kein", wid)
    m.widget(wid)
    rollen = QScrollArea()
    rollbalken = rollen.verticalScrollBar().sizeHint().width()
    spalten = DROPDOWN_FORMEN_SPALTEN
    if einheitlich:
        spalten = (m.einheit_innen().width() - DROPDOWN_ROLLRAND - rollbalken) // (DROPDOWN_KACHEL + DROPDOWN_KACHEL_ABSTAND)
    kopf = _reihe("popup")
    stapel = QStackedWidget()
    reiter = []
    for i, (text, kurz) in enumerate((("Nach Form zuschneiden", "Nach Form"), ("Nach Skala zuschneiden", "Nach Skala"))):
        t = werkzeugknopf("standard", kurz if einheitlich else text, umschaltbar=True, an=i == 0, flach=False); t.setAutoExclusive(True)
        if einheitlich:                                              # die langen Namen passen nicht nebeneinander ins Einheitsmaß
            t.setToolTip(text)
        t.setMinimumHeight(DROPDOWN_KACHEL - DROPDOWN_KACHEL_ABZUG_FLACH); t.setAutoRaise(True)
        reiter_knopf_stil(t)
        t.clicked.connect(lambda _=False, i=i: stapel.setCurrentIndex(i))
        kopf.addWidget(t); reiter.append(t)
    kopf.addStretch(1)
    v.addLayout(kopf)

    def waehlen(aktion, *args):
        """Menü schließen und Aktion ausführen."""
        m.close()
        aktion(None, *args)

    # Seite 1: Formen nach Gruppen, rollbar
    inhalt = QWidget()
    iv = _spalte("eng", inhalt)
    for kat, namen in BZ.formen_kategorien():
        iv.addWidget(_abschnittsleiste(kat))
        kachelreihe = []
        for n, name in enumerate(namen):
            k = werkzeugknopf("standard"); k.setIcon(_form_bild(name)); k.setIconSize(QSize(ICON_KNOPF_GROSS, ICON_KNOPF_GROSS))
            k.setFixedSize(DROPDOWN_KACHEL, DROPDOWN_KACHEL); k.setToolTip(name); k.setAccessibleName(name)
            k.clicked.connect(lambda _=False, name=name: waehlen(b.bildZuschneidenForm, name))
            kachelreihe.append(k)
        iv.addLayout(kachel_gitter(kachelreihe, spalten, rand=RAND_ZUSCHNEIDEN_KACHELN, abstand=ABSTAND_ENG, rest_dehnt=True))
    iv.addStretch(1)
    rollen.setWidget(inhalt); rollen.setWidgetResizable(True); rollen.setFrameShape(QFrame.NoFrame)
    rollen.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
    breite = spalten * (DROPDOWN_KACHEL + DROPDOWN_KACHEL_ABSTAND) + DROPDOWN_ROLLRAND + rollbalken
    if not einheitlich:
        rollen.setFixedSize(breite, HOEHE_FORMENMENUE)
    stapel.addWidget(rollen)

    # Seite 2: Seitenverhältnisse als Textliste untereinander, rollbar (wie in der Vorlage)
    liste = QWidget()
    lv = _spalte("panel", liste)
    for text, bb, hh in BZ.VERHAELTNISSE:
        k = knopf("standard", text.replace(":", " : "), ohne_rand=True); k.setMinimumHeight(DROPDOWN_KACHEL)
        dropdown_zeile(k)
        k.setToolTip("Seitenverhältnis " + text); k.setAccessibleName("Seitenverhältnis " + text)
        k.clicked.connect(lambda _=False, t=text: waehlen(b.bildZuschneidenSkala, t))
        lv.addWidget(k)
    lv.addStretch(1)
    skala = QScrollArea(); skala.setWidget(liste); skala.setWidgetResizable(True); skala.setFrameShape(QFrame.NoFrame)
    skala.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
    stapel.addWidget(skala)
    if not einheitlich:
        stapel.setFixedSize(breite, HOEHE_FORMENMENUE)
    v.addWidget(stapel, 1)

    linie = trennlinie()
    v.addWidget(linie)
    z = knopf("standard", "  Form und Größe zurücksetzen", ohne_rand=True); z.setIcon(symbole.symbolbild("rotate-ccw", ICON_GROSS)); z.setIconSize(QSize(ICON_GROSS, ICON_GROSS))
    z.setMinimumHeight(DROPDOWN_KACHEL); dropdown_zeile(z)
    z.clicked.connect(lambda: waehlen(b.bildZuschneidenZuruecksetzen))
    v.addWidget(z)
    return m


# ---- Diagrammstile ------------------------------------------------------------------------------------------------------------
_BALKEN = ((0.62, 0.38, 0.28), (0.34, 0.78, 0.30), (0.52, 0.26, 0.46), (0.86, 0.46, 0.92))


def stil_bild(nr: int, groesse: QSize = STIL_KACHEL, reihen: list[str] | None = None) -> QPixmap:
    """Vorschau des Diagrammstils ``nr`` (``diagramm.STILE``): Grund, Raster und Schrift wie im fertigen Diagramm, mit drei Säulenreihen in den
    Farben ``reihen`` (ohne Angabe die Standardfarben)."""
    _n, grund, schrift, raster = stile_aus_diagramm_stile_modell()[nr]
    reihe = list(reihen) if reihen else farben()
    pm = QPixmap(groesse); pm.fill(QColor(grund))
    w, h = groesse.width(), groesse.height()
    p = QPainter(pm); p.setRenderHint(QPainter.Antialiasing)
    s = QColor(schrift)
    leise = QColor(s); leise.setAlpha(70)
    p.setPen(Qt.NoPen); p.setBrush(s)
    p.drawRoundedRect(QRectF(w * 0.30, 5, w * 0.40, 3), RADIUS_ZEICHNUNG_FEIN, RADIUS_ZEICHNUNG_FEIN)                    # Diagrammtitel
    ox, oy, bw, bh = 8.0, 14.0, w - 16.0, h - 14.0 - 14.0
    if raster:
        p.setPen(QPen(leise, 1))
        for i in range(5):
            y = oy + bh * i / 4
            p.drawLine(QPointF(ox, y), QPointF(ox + bw, y))
    p.setPen(QPen(s, 1)); p.drawLine(int(ox), int(oy + bh), int(ox + bw), int(oy + bh))
    p.setPen(Qt.NoPen)
    gruppe = bw / len(_BALKEN)
    for gi, werte in enumerate(_BALKEN):
        for si, wert in enumerate(werte):
            p.setBrush(QColor(reihe[si % len(reihe)]))
            sx = ox + gi * gruppe + gruppe * 0.12 + si * gruppe * 0.25
            p.drawRect(QRectF(sx, oy + bh * (1 - wert), gruppe * 0.22, bh * wert))
    for si in range(3):                                                                  # Legende
        p.setBrush(QColor(reihe[si % len(reihe)]))
        x = w * 0.5 - 24 + si * 18
        p.drawRect(QRectF(x, h - 8, 4, 4)); p.setBrush(leise); p.drawRect(QRectF(x + 6, h - 7.5, 8, 3))
    p.setPen(QPen(QColor(Farbe.GRAU_HELL), 1)); p.setBrush(Qt.NoBrush)
    p.drawRect(QRectF(0.5, 0.5, w - 1, h - 1))
    p.end()
    return pm


def _stilname(nr: int) -> str:
    """Name eines Diagrammstils."""
    return stile_aus_diagramm_stile_modell()[nr][0]


def diagramm_stile_menue(b) -> RasterAuswahl:
    """Alle Diagrammstile als Kacheln (Name im Tipp); die Wahl ist ``diagrammStil``."""
    m = RasterAuswahl(b.w, titel="Diagrammstile", spalten=2, groesse=STIL_KACHEL)
    for i in range(len(stile_aus_diagramm_stile_modell())):
        m.kachel(str(i), _stilname(i), stil_bild(i)).setCheckable(False)
    m.gewaehlt.connect(lambda k: b.diagrammStil(None, int(k)))
    return m
