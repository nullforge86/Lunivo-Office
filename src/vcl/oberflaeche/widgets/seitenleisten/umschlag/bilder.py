"""Die gezeichneten Bilder der Umschläge: Vorschau des Umschlags und Lage im Papiereinzug."""
from __future__ import annotations

from collections.abc import Callable

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QIcon, QPainter, QPen, QPixmap

from vcl.oberflaeche.widgets.bausteine.abstaende import (GROESSE_ZUFUHR_BILD, STIFT_UMSCHLAG, TEILER_EINZUG_PFEIL_BREITE, TEILER_EINZUG_PFEIL_HOEHE,
    TEILER_UMSCHLAG_MARKE, TEILER_UMSCHLAG_MARKE_OBEN, TEILER_UMSCHLAG_MARKE_RAND)
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.widgets.bausteine.rahmen import VorschauFlaeche
from writer.funktionen.umschlag import UmschlagEingaben, umschlagaktionen, umschlagwerte

ANSCHRIFT_ZEILEN = 3                       # so viele Striche steht eine leere Anschrift in der Vorschau


def _stift() -> QPen:
    """Zeichenstift der Sinnbilder."""
    return QPen(QColor(Farbe.SCHWARZ), STIFT_UMSCHLAG)


def _striche(p: QPainter, x: float, y: float, breite: float, anzahl: int, abstand: float) -> None:
    """Angedeutete Zeilen zeichnen."""
    for i in range(anzahl):
        p.drawLine(QPointF(x, y + i * abstand), QPointF(x + breite, y + i * abstand))


def umschlag_malen(p: QPainter, rect, e: UmschlagEingaben) -> None:
    """Der Umschlag maßstäblich in ``rect``: Absender oben links, Marke oben rechts, Empfänger nach seiner Lage."""
    m = umschlagaktionen.masse(e)
    f = min(rect.width() / m.breite_mm, rect.height() / m.hoehe_mm)
    b, h = m.breite_mm * f, m.hoehe_mm * f
    x0, y0 = rect.x() + (rect.width() - b) / 2, rect.y() + (rect.height() - h) / 2
    p.setPen(_stift())
    p.setBrush(QColor(Farbe.PAPIER))
    p.drawRect(QRectF(x0, y0, b, h))
    marke = h / TEILER_UMSCHLAG_MARKE
    p.fillRect(QRectF(x0 + b - h / TEILER_UMSCHLAG_MARKE_RAND, y0 + h / TEILER_UMSCHLAG_MARKE_OBEN, marke, marke), QColor(Farbe.SCHWARZ))
    abstand = h / 18
    if not e.weglassen:
        _striche(p, x0 + m.absender_links_mm * f, y0 + m.absender_oben_mm * f, b / 8, ANSCHRIFT_ZEILEN, abstand)
    zeilen = len([z for z in e.empfaenger.splitlines() if z.strip()]) or ANSCHRIFT_ZEILEN
    _striche(p, x0 + m.empfaenger_links_mm * f, y0 + m.empfaenger_oben_mm * f, b / 3, zeilen, abstand)


def einzug_malen(p: QPainter, rect, anteil: float, oben: bool) -> None:
    """Der Papiereinzug mit dem Umschlag an seiner Stelle (``anteil``: links 0 … rechts 1) und dem Pfeil der Einzugsrichtung."""
    p.setPen(_stift())
    p.setBrush(QColor(Farbe.PAPIER))
    p.drawRect(QRectF(rect))
    b, h = rect.width() * 2 / 3, rect.height() * 2 / 3
    x0, y0 = rect.x() + (rect.width() - b) * anteil, rect.y()
    p.drawRect(QRectF(x0, y0, b, h))
    if oben:
        _striche(p, x0 + b / 4, y0 + h / 6, b / 2, ANSCHRIFT_ZEILEN, h / 8)
    mitte, spitze = rect.x() + rect.width() / 2, y0 + h + (rect.height() - h) / 5
    for seite in (-1, 1):
        p.drawLine(QPointF(mitte, spitze), QPointF(mitte + seite * rect.width() / TEILER_EINZUG_PFEIL_BREITE, spitze + rect.height() / TEILER_EINZUG_PFEIL_HOEHE))
    _striche(p, mitte - rect.width() / TEILER_EINZUG_PFEIL_BREITE, spitze + rect.height() / 6, rect.width() * 2 / TEILER_EINZUG_PFEIL_BREITE, 1, 0)


def zufuhr_symbol(anteil: float) -> QIcon:
    """Sinnbild der Zufuhrlage."""
    bild = QPixmap(*GROESSE_ZUFUHR_BILD)
    bild.fill(Qt.transparent)
    p = QPainter(bild)
    einzug_malen(p, bild.rect().adjusted(0, 0, -1, -1), anteil, True)
    p.end()
    return QIcon(bild)


def umschlag_vorschau(eingaben: Callable[[], UmschlagEingaben], hoehe: int) -> VorschauFlaeche:
    """Vorschaufläche des Umschlags."""
    return VorschauFlaeche(lambda p, r: umschlag_malen(p, r, eingaben()), hoehe)


def einzug_vorschau(eingaben: Callable[[], UmschlagEingaben], hoehe: int) -> VorschauFlaeche:
    """Vorschaufläche des Einzugs."""
    def male(p: QPainter, r) -> None:
        """Einzug zeichnen."""
        e = eingaben()
        b, h = GROESSE_ZUFUHR_BILD
        f = r.height() / h
        feld = QRectF(r.x() + (r.width() - b * f) / 2, r.y(), b * f, h * f)
        einzug_malen(p, feld.toRect(), umschlagwerte.ZUFUHR[e.zufuhr][1], e.oben_bedrucken)
    return VorschauFlaeche(male, hoehe)
