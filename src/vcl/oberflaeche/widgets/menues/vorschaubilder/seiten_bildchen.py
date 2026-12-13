"""Kleine Seitenbilder für Galerien (Einfügen ▸ Seitenzahl, Wasserzeichen, Deckblatt). Jede Funktion gibt einen Zeichner
``f(QPainter, QRectF)`` zurück, wie ihn ``RasterAuswahl.kachel`` annimmt. Alles selbst gezeichnet, keine fremden Grafiken.

    seitenzahl_zeichner("fuss", "right")     # Blatt mit Textzeilen, die „1“ unten rechts
    wasserzeichen_zeichner("ENTWURF", -45)   # Blatt mit schräger grauer Schrift
    deckblatt_zeichner("Mit Linie")          # Blatt mit Titelblock
"""
from __future__ import annotations

import itertools
import unicodedata
from typing import Callable

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QFont, QFontMetricsF, QPainter, QPen

from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.rendering import textfelder as WZ
from writer.werte import mm_zu_px as mm_to_px

Zeichner = Callable[[QPainter, QRectF], None]
import vcl.oberflaeche.widgets.bausteine.farben as _f  # noqa: E402
from vcl.oberflaeche.widgets.bausteine.abstaende import (ANTEIL_SCHRIFT_PLUS_BILDCHEN, ANTEIL_SCHRIFT_SEITENZAHL_BILDCHEN, ANTEIL_SCHRIFT_TEXTRICHTUNG_BILDCHEN,
                                                ANTEIL_SCHRIFT_WASSERZEICHEN_BILDCHEN, ANTEIL_STIFT_PLUS_BILDCHEN, SCHRIFT_PLUS_BILDCHEN_MIN_PX,
                                                SCHRIFT_SEITENZAHL_BILDCHEN_MIN_PX, SCHRIFT_TEXTRICHTUNG_BILDCHEN_MIN_PX, SCHRIFT_WASSERZEICHEN_BILDCHEN_MIN_PX)
from vcl.oberflaeche.widgets.bausteine.abstaende import RADIUS_ZEICHNUNG_KLEIN, RADIUS_ZEICHNUNG_MITTEL, SCHRIFT_WASSERZEICHEN_VORSCHAU_PX, STIFT_BILDCHEN, STIFT_BILDCHEN_LINIE
from vcl.oberflaeche.widgets.bausteine.abstaende import GENKO_VORSCHAU_KAESTCHEN, SEITENVERHAELTNIS_BLATT
from vcl.oberflaeche.widgets.bausteine.abstaende import SCHRIFT_TEXTRICHTUNG_MUSTER_PX, VIERTELDREHUNG
from vcl.oberflaeche.widgets.bausteine.abstaende import ANTEIL_KLAPPE_UMSCHLAGBILDCHEN, LUECKE_SPALTEN_SEITENBILDCHEN, ZEILENTAKT_SEITENBILDCHEN

_LINIE = QColor(_f.BILDCHEN_LINIE)
_RAND = QColor(_f.BILDCHEN_RAND)
_STRICH_HELL, _FLAECHE_HELL = _f.BILDCHEN_STRICH_HELL, _f.BILDCHEN_FLAECHE_HELL   # helle Linie und Fläche der Papier-Sinnbilder: bewusst fest


def _blattflaeche(r: QRectF, verhaeltnis: float = 1.36) -> QRectF:
    """Das Rechteck eines Hochformat-Blatts mittig in ``r``."""
    h = r.height() - 2
    b = min(r.width() - 2, h / verhaeltnis)
    return QRectF(r.center().x() - b / 2, r.top() + 1, b, h)


def _blatt(p: QPainter, r: QRectF, verhaeltnis: float = 1.36) -> QRectF:
    """Ein weißes Hochformat-Blatt mittig in ``r``; gibt das Blattrechteck zurück."""
    blatt = _blattflaeche(r, verhaeltnis)
    p.setPen(QPen(_RAND, STIFT_BILDCHEN)); p.setBrush(QColor(Farbe.WEISS)); p.drawRect(blatt)
    return blatt


def _zeilen(p: QPainter, r: QRectF, n: int) -> None:
    """Angedeutete Textzeilen zeichnen."""
    p.setPen(QPen(_LINIE, STIFT_BILDCHEN_LINIE))
    for i in range(n):
        y = r.top() + (i + 0.5) * r.height() / n
        p.drawLine(QPointF(r.left(), y), QPointF(r.right(), y))


def seitenzahl_zeichner(ort: str, ausrichtung: str) -> Zeichner:
    """``ort``: "kopf" | "fuss"; ``ausrichtung``: "left" | "center" | "right" | "aussen" | "innen" (zwei Seiten nebeneinander)."""
    def f(p: QPainter, r: QRectF) -> None:
        """Seitenzahlposition zeichnen."""
        p.save(); p.setRenderHint(QPainter.Antialiasing)
        doppelt = ausrichtung in ("aussen", "innen")
        blaetter = []
        if doppelt:
            halb = QRectF(r.left(), r.top(), r.width() / 2 - 2, r.height())
            blaetter = [(_blatt(p, halb, 2.4), "right" if ausrichtung == "innen" else "left"),
                        (_blatt(p, halb.translated(r.width() / 2 + 2, 0), 2.4), "left" if ausrichtung == "innen" else "right")]
        else:
            blaetter = [(_blatt(p, r), ausrichtung)]
        for b, wo in blaetter:
            rand = b.width() * 0.14
            zahl_h = b.height() * 0.12
            text = QRectF(b.left() + rand, b.top() + rand + (zahl_h if ort == "kopf" else 0), b.width() - 2 * rand,
                          b.height() - 2 * rand - zahl_h)
            _zeilen(p, text, 9)
            feld = QRectF(b.left() + rand * 0.6, b.top() + 2 if ort == "kopf" else b.bottom() - zahl_h - 2, b.width() - rand * 1.2, zahl_h)
            schrift = p.font(); schrift.setPixelSize(max(SCHRIFT_SEITENZAHL_BILDCHEN_MIN_PX, int(zahl_h * ANTEIL_SCHRIFT_SEITENZAHL_BILDCHEN))); p.setFont(schrift)
            p.setPen(QColor(Farbe.ROT))
            p.drawText(feld, {"left": Qt.AlignLeft, "right": Qt.AlignRight}.get(wo, Qt.AlignHCenter) | Qt.AlignVCenter, "1")
        p.restore()
    return f


def leerseite_zeichner() -> Zeichner:
    """Blatt nur mit blassen Textzeilen (Seitenzahl ▾ ▸ „Keine Seitenzahl“)."""
    def f(p: QPainter, r: QRectF) -> None:
        """Leere Seite zeichnen."""
        p.save(); p.setRenderHint(QPainter.Antialiasing)
        b = _blatt(p, r)
        rand = b.width() * 0.14
        _zeilen(p, b.adjusted(rand, rand * 2, -rand, -rand * 2), 7)
        p.restore()
    return f


def wasserzeichen_vorschau(w: dict) -> Zeichner:
    """Blatt mit einem beliebigen Wasserzeichen (Text oder Bild, Lage, Transparenz) wie in der Ausgabe (``core/layout/drucklayout/ausgabe/seite/wasserzeichen.py``)."""
    def f(p: QPainter, r: QRectF) -> None:
        """Wasserzeichenvorschau zeichnen."""
        p.save(); p.setRenderHint(QPainter.Antialiasing)
        b = _blatt(p, r)
        pw, ph = mm_to_px(210), mm_to_px(297)
        p.translate(b.topLeft()); p.scale(b.width() / pw, b.height() / ph)
        WZ.wasserzeichen_zeichnen(p, w, QRectF(0, 0, pw, ph))
        p.restore()
    return f


def wasserzeichen_zeichner(text: str, winkel: float = -45, farbe: str = _f.WASSERZEICHEN_VORSCHAU) -> Zeichner:
    """Zeichenfunktion eines Wasserzeichens."""
    def f(p: QPainter, r: QRectF) -> None:
        """Wasserzeichen zeichnen."""
        p.save(); p.setRenderHint(QPainter.Antialiasing)
        b = _blatt(p, r)
        schrift = QFont(p.font()); schrift.setPixelSize(SCHRIFT_WASSERZEICHEN_VORSCHAU_PX)
        breite = QFontMetricsF(schrift).horizontalAdvance(text) or 1
        laenge = (b.width() ** 2 + b.height() ** 2) ** 0.5 * 0.78 if winkel else b.width() * 0.86
        schrift.setPixelSize(max(SCHRIFT_WASSERZEICHEN_BILDCHEN_MIN_PX, int(SCHRIFT_WASSERZEICHEN_VORSCHAU_PX * laenge / breite)))
        if len(text) <= 4 and not winkel:
            schrift.setPixelSize(min(schrift.pixelSize(), int(b.height() * ANTEIL_SCHRIFT_WASSERZEICHEN_BILDCHEN)))
        p.setFont(schrift); p.setPen(QColor(farbe))
        p.translate(b.center()); p.rotate(winkel)
        p.drawText(QRectF(-laenge, -b.height() / 2, 2 * laenge, b.height()), Qt.AlignCenter, text)
        p.restore()
    return f


def plus_zeichner(beschriftung: str = "") -> Zeichner:
    """Kachel „Hinzufügen“: großes graues Plus auf hellem Blatt, im selben Format wie die übrigen Blätter."""
    def f(p: QPainter, r: QRectF) -> None:
        """Pluszeichen zeichnen."""
        p.save(); p.setRenderHint(QPainter.Antialiasing)
        q = _blattflaeche(r)
        p.setPen(QPen(QColor(_STRICH_HELL), 1, Qt.DashLine)); p.setBrush(QColor(_FLAECHE_HELL)); p.drawRoundedRect(q, RADIUS_ZEICHNUNG_MITTEL, RADIUS_ZEICHNUNG_MITTEL)
        p.setPen(QPen(QColor(Farbe.GRAU_HELL), q.width() * ANTEIL_STIFT_PLUS_BILDCHEN, Qt.SolidLine, Qt.FlatCap))
        m = q.center(); a = q.width() * 0.3
        p.drawLine(QPointF(m.x() - a, m.y()), QPointF(m.x() + a, m.y())); p.drawLine(QPointF(m.x(), m.y() - a), QPointF(m.x(), m.y() + a))
        if beschriftung:
            schrift = p.font(); schrift.setPixelSize(max(SCHRIFT_PLUS_BILDCHEN_MIN_PX, int(r.height() * ANTEIL_SCHRIFT_PLUS_BILDCHEN))); p.setFont(schrift)
            p.setPen(QColor(Farbe.GRAU)); p.drawText(QRectF(q.left(), m.y() + a, q.width(), q.bottom() - m.y() - a), Qt.AlignCenter, beschriftung)
        p.restore()
    return f


def deckblatt_zeichner(vorlage: str) -> Zeichner:
    """Die Deckblätter aus ``editor.dokument.einfuegen.DECKBLATT_VORLAGEN`` im Kleinen: Titel als dicker Balken, Angaben als dünne Zeilen."""
    def f(p: QPainter, r: QRectF) -> None:
        """Deckblattvorschau zeichnen."""
        p.save(); p.setRenderHint(QPainter.Antialiasing)
        b = _blatt(p, r)
        mitte = vorlage != "Schlicht"
        w = b.width()

        def balken(y: float, breite: float, dicke: float, farbe: str) -> None:
            """Textbalken zeichnen."""
            x = b.center().x() - breite / 2 if mitte else b.left() + w * 0.12
            p.setPen(Qt.NoPen); p.setBrush(QColor(farbe)); p.drawRect(QRectF(x, b.top() + y * b.height(), breite, dicke))
        if vorlage == "Farbband":
            p.setPen(Qt.NoPen); p.setBrush(QColor(Farbe.AKZENT)); p.drawRect(QRectF(b.left(), b.top() + b.height() * 0.28, w, b.height() * 0.16))
            balken(0.33, w * 0.62, b.height() * 0.05, Farbe.WEISS)
        else:
            balken(0.32, w * 0.62, b.height() * 0.05, Farbe.AKZENT if vorlage != "Schlicht" else Farbe.TINTE_DUNKEL)
        balken(0.40, w * 0.44, b.height() * 0.02, Farbe.GRAU)
        if vorlage == "Mit Linie":
            balken(0.45, w * 0.7, 1.2, Farbe.AKZENT)
        for i in range(3):
            balken(0.74 + i * 0.05, w * (0.34 - i * 0.04), b.height() * 0.018, Farbe.GRAU_HELL)
        p.restore()
    return f


def _seitenblatt(p: QPainter, r: QRectF, papier: tuple[float, float], laengste_mm: float = 0) -> tuple[QRectF, float]:
    """Das gemeinsame Blatt der Klappen im Reiter „Seitenlayout“: weiß mit grauem Rand, im Seitenverhältnis von ``papier`` (Breite, Höhe in mm),
    mittig in ``r``. Ohne ``laengste_mm`` füllt es ``r`` so weit wie möglich; mit ``laengste_mm`` steht es in dem Maßstab, in dem eine so lange
    Kante ``r`` füllt (die Formate einer Klappe untereinander maßstäblich). Gibt das Blattrechteck und die Bildpunkte je mm zurück."""
    breite_mm, hoehe_mm = papier
    platz = r.adjusted(1, 1, -1, -1)
    s = min(platz.width(), platz.height()) / laengste_mm if laengste_mm else min(platz.width() / breite_mm, platz.height() / hoehe_mm)
    blatt = QRectF(0, 0, breite_mm * s, hoehe_mm * s); blatt.moveCenter(r.center())
    p.setPen(QPen(_RAND, STIFT_BILDCHEN)); p.setBrush(QColor(Farbe.WEISS)); p.drawRect(blatt)
    return blatt, s


def _satzspiegel(blatt: QRectF, s: float, raender: tuple[float, float, float, float]) -> QRectF:
    """Die Textfläche des Blatts: ``raender`` (oben, unten, links, rechts in mm) im Maßstab ``s`` abgezogen."""
    oben, unten, links, rechts = raender
    return blatt.adjusted(links * s, oben * s, -rechts * s, -unten * s)


def _textzeilen(p: QPainter, flaeche: QRectF, spalten: int = 1) -> None:
    """Fließtext als graue Zeilen im festen Zeilentakt, auf Wunsch in ``spalten`` Spalten mit Lücke."""
    breite = (flaeche.width() - (spalten - 1) * LUECKE_SPALTEN_SEITENBILDCHEN) / spalten
    zeilen = max(1, int(flaeche.height() // ZEILENTAKT_SEITENBILDCHEN))
    for i in range(spalten):
        _zeilen(p, QRectF(flaeche.left() + i * (breite + LUECKE_SPALTEN_SEITENBILDCHEN), flaeche.top(), breite, flaeche.height()), zeilen)


def raender_zeichner(papier: tuple[float, float], raender: tuple[float, float, float, float]) -> Zeichner:
    """Seitenlayout ▸ Ränder: das Blatt mit dem Satzspiegel als dünnem Rahmen, die weiße Fläche darum sind die Ränder."""
    def f(p: QPainter, r: QRectF) -> None:
        """Seitenränder zeichnen."""
        p.save(); p.setRenderHint(QPainter.Antialiasing)
        blatt, s = _seitenblatt(p, r, papier)
        p.setPen(QPen(_LINIE, 1)); p.setBrush(Qt.NoBrush); p.drawRect(_satzspiegel(blatt, s, raender))
        p.restore()
    return f


def ausrichtung_zeichner(papier: tuple[float, float], raender: tuple[float, float, float, float]) -> Zeichner:
    """Seitenlayout ▸ Ausrichtung: das Blatt hoch oder quer (``papier`` schon gedreht), die Textzeilen laufen über die Breite, kurz und zahlreich
    im Hochformat, lang und wenige im Querformat."""
    def f(p: QPainter, r: QRectF) -> None:
        """Ausrichtung zeichnen."""
        p.save(); p.setRenderHint(QPainter.Antialiasing)
        blatt, s = _seitenblatt(p, r, papier)
        _textzeilen(p, _satzspiegel(blatt, s, raender))
        p.restore()
    return f


def papier_zeichner(papier: tuple[float, float], raender: tuple[float, float, float, float], laengste_mm: float, umschlag: bool = False) -> Zeichner:
    """Seitenlayout ▸ Größe: das Format maßstäblich zu den übrigen der Klappe (``laengste_mm``: längste Kante aller Formate), ein Blatt mit
    Textzeilen, ein Umschlag mit seiner Verschlussklappe."""
    def f(p: QPainter, r: QRectF) -> None:
        """Papierformat zeichnen."""
        p.save(); p.setRenderHint(QPainter.Antialiasing)
        blatt, s = _seitenblatt(p, r, papier, laengste_mm)
        if umschlag:
            spitze = QPointF(blatt.center().x(), blatt.top() + blatt.height() * ANTEIL_KLAPPE_UMSCHLAGBILDCHEN)
            p.drawLine(blatt.topLeft(), spitze); p.drawLine(spitze, blatt.topRight())
        else:
            _textzeilen(p, _satzspiegel(blatt, s, raender))
        p.restore()
    return f


def spalten_zeichner(papier: tuple[float, float], raender: tuple[float, float, float, float], spalten: int) -> Zeichner:
    """Seitenlayout ▸ Spalten: das Blatt, dessen Textzeilen in ``spalten`` Spalten nebeneinander stehen."""
    def f(p: QPainter, r: QRectF) -> None:
        """Spalten zeichnen."""
        p.save(); p.setRenderHint(QPainter.Antialiasing)
        blatt, s = _seitenblatt(p, r, papier)
        _textzeilen(p, _satzspiegel(blatt, s, raender), spalten)
        p.restore()
    return f


def textrichtung_blatt_zeichner(art: str, papier: tuple[float, float], raender: tuple[float, float, float, float]) -> Zeichner:
    """Seitenlayout ▸ Textrichtung: das Blatt, dessen Text in der Richtung ``art`` läuft (Schlüssel wie bei ``textrichtung_zeichner``). Die erste
    Zeile ist „ABC“, die folgenden sind graue Zeilen in Laufrichtung. Senkrecht stehen die Buchstaben aufrecht, „asiatisch270“ dreht jeden für
    sich; „dreh90“ und „senkrecht_rl“ beginnen rechts, „dreh270“ und „senkrecht_lr“ links."""
    drehung = {"waagerecht": 0, "asiatisch270": 0, "dreh270": -VIERTELDREHUNG}.get(art, VIERTELDREHUNG)
    aufrecht = -VIERTELDREHUNG if art in ("senkrecht_rl", "senkrecht_lr", "asiatisch270") else 0    # eigene Drehung jedes Buchstabens
    von_hinten = art == "senkrecht_lr"                                  # die Spalten reihen sich vom anderen Ende

    def f(p: QPainter, r: QRectF) -> None:
        """Textrichtung auf dem Blatt zeichnen."""
        p.save(); p.setRenderHint(QPainter.Antialiasing)
        blatt, s = _seitenblatt(p, r, papier)
        satz = _satzspiegel(blatt, s, raender)
        p.translate(satz.center()); p.rotate(drehung)                   # ab hier läuft der Text von links nach rechts, Zeilen von oben nach unten
        breite, hoehe = (satz.height(), satz.width()) if drehung else (satz.width(), satz.height())
        schrift = QFont(p.font()); schrift.setPixelSize(SCHRIFT_TEXTRICHTUNG_BILDCHEN_MIN_PX); p.setFont(schrift)
        fm = QFontMetricsF(schrift)
        kopf = fm.height()
        oben = hoehe / 2 - kopf if von_hinten else -hoehe / 2
        p.setPen(QColor(Farbe.TINTE_DUNKEL))
        x = -breite / 2
        for z in "ABC":
            w = fm.ascent() if aufrecht else fm.horizontalAdvance(z)
            if aufrecht:
                p.save(); p.translate(x + w / 2, oben + kopf / 2); p.rotate(aufrecht)
                p.drawText(QRectF(-kopf / 2, -kopf / 2, kopf, kopf), Qt.AlignCenter, z)
                p.restore()
            else:
                p.drawText(QPointF(x, oben + fm.ascent()), z)
            x += w
        rest = QRectF(-breite / 2, -hoehe / 2 if von_hinten else -hoehe / 2 + kopf, breite, hoehe - kopf)
        _textzeilen(p, rest)
        p.restore()
    return f


def format_zeichner(quer: bool) -> Zeichner:
    """Hoch- oder Querformat: ein Blatt mit gestrichelter Mittellinie."""
    def f(p: QPainter, r: QRectF) -> None:
        """Papierformat zeichnen."""
        p.save(); p.setRenderHint(QPainter.Antialiasing)
        h = r.height() - 2
        b = QRectF(0, 0, h * 1.36, h * 0.82) if quer else QRectF(0, 0, h / 1.36, h)
        b.moveCenter(r.center())
        p.setPen(QPen(_RAND, STIFT_BILDCHEN)); p.setBrush(QColor(Farbe.WEISS)); p.drawRoundedRect(b, RADIUS_ZEICHNUNG_KLEIN, RADIUS_ZEICHNUNG_KLEIN)
        p.setPen(QPen(_LINIE, 1, Qt.DashLine))
        if quer:
            p.drawLine(QPointF(b.left() + 4, b.center().y()), QPointF(b.right() - 4, b.center().y()))
        else:
            p.drawLine(QPointF(b.center().x(), b.top() + 4), QPointF(b.center().x(), b.bottom() - 4))
        p.restore()
    return f


def genko_vorschau(beschriftung: str, quer: bool, art: str, farbe: str) -> Zeichner:
    """Vorschau der Genko-Einstellung wie in der Vorlage: ein Blatt (hoch oder quer) mit schematischem Kästchenraster in der Linienfarbe,
    die Formatvorlage („20 x 20“) in der Mitte. ``art`` wie im Kern (``core/layout/drucklayout/seitenausgabe/genko.py``): raster, unterstreichen,
    rahmen; ``farbe`` leer = automatisch (schwarz)."""
    def f(p: QPainter, r: QRectF) -> None:
        """Genko-Vorschau zeichnen."""
        p.save()
        lang = r.height() - 2
        kurz = lang * SEITENVERHAELTNIS_BLATT[1] / SEITENVERHAELTNIS_BLATT[0]
        b = QRectF(0, 0, lang, kurz) if quer else QRectF(0, 0, kurz, lang)
        b.moveCenter(r.center())
        stift = QPen(QColor(farbe or Farbe.SCHWARZ), 1)
        p.fillRect(b, QColor(Farbe.WEISS))
        p.setPen(stift); p.setBrush(Qt.NoBrush)
        if art != "unterstreichen":                                   # Raster und Rahmen: Außenrahmen der Textfläche
            p.drawRect(b)
        zelle = kurz / GENKO_VORSCHAU_KAESTCHEN
        takt = zelle + zelle / 2
        reihen = int(b.height() // takt)
        y = b.top() + (b.height() - reihen * takt + zelle / 2) / 2
        for _ in range(reihen if art != "rahmen" else 0):
            p.drawLine(QPointF(b.left(), y + zelle), QPointF(b.right(), y + zelle))
            if art == "raster":
                p.drawLine(QPointF(b.left(), y), QPointF(b.right(), y))
                x = b.left() + zelle
                while x < b.right() - zelle / 2:
                    p.drawLine(QPointF(x, y), QPointF(x, y + zelle))
                    x += zelle
            y += takt
        p.setPen(QColor(Farbe.SCHWARZ))
        p.drawText(b, Qt.AlignCenter, beschriftung)
        p.restore()
    return f


def textrichtung_zeichner(art: str) -> Zeichner:
    """Kästchen mit „ABC“ in der jeweiligen Richtung: "waagerecht", "senkrecht_rl", "senkrecht_lr", "dreh90", "dreh270", "asiatisch270"."""
    def f(p: QPainter, r: QRectF) -> None:
        """Textrichtung zeichnen."""
        p.save(); p.setRenderHint(QPainter.Antialiasing)
        k = QRectF(0, 0, r.height() - 2, r.height() - 2); k.moveCenter(r.center())
        p.setPen(QPen(_RAND, STIFT_BILDCHEN)); p.setBrush(QColor(Farbe.WEISS)); p.drawRect(k)
        schrift = p.font(); schrift.setPixelSize(max(SCHRIFT_TEXTRICHTUNG_BILDCHEN_MIN_PX, int(k.height() * ANTEIL_SCHRIFT_TEXTRICHTUNG_BILDCHEN))); p.setFont(schrift)
        p.setPen(QColor(Farbe.TINTE_DUNKEL))
        if art == "waagerecht":
            p.drawText(k, Qt.AlignCenter, "ABC")
        elif art in ("senkrecht_rl", "senkrecht_lr"):
            spalten = ("AB", "CD") if art == "senkrecht_lr" else ("CD", "AB")
            for i, s in enumerate(spalten):
                sp = QRectF(k.left() + k.width() * (0.18 + i * 0.36), k.top() + 2, k.width() * 0.3, k.height() - 4)
                p.drawText(sp, Qt.AlignCenter, "\n".join(s))
        elif art == "asiatisch270":                                     # waagerechte Zeile, jedes Zeichen für sich um 270 Grad gedreht
            schritt = QFontMetricsF(schrift).ascent()
            for i, z in enumerate("ABC"):
                p.save(); p.translate(k.center().x() + (i - 1) * schritt, k.center().y()); p.rotate(-VIERTELDREHUNG)
                p.drawText(QRectF(-k.width() / 2, -k.height() / 2, k.width(), k.height()), Qt.AlignCenter, z)
                p.restore()
        else:
            p.translate(k.center()); p.rotate(90 if art == "dreh90" else -90)
            p.drawText(QRectF(-k.width() / 2, -k.height() / 2, k.width(), k.height()), Qt.AlignCenter, "ABC")
        p.restore()
    return f


_PFEIL = "→"                                                         # Laufrichtung am Ende des Mustertextes


def _breit(z: str) -> bool:
    """Ostasiatisches Vollbreitenzeichen: steht in senkrechter Schrift aufrecht."""
    return unicodedata.east_asian_width(z) in ("W", "F")


def _musterzeilen(muster: str, zeilen: int, lauf: float, weite: Callable[[str], float]) -> list[str]:
    """``zeilen`` Zeilen fortlaufenden Mustertextes, jede höchstens ``lauf`` lang; die letzte endet mit dem Pfeil."""
    reihen, zeile = [], ""
    zeichen = itertools.cycle(muster)
    while len(reihen) < zeilen:
        z = next(zeichen)
        rest = weite(_PFEIL) if len(reihen) == zeilen - 1 else 0
        if zeile and sum(map(weite, zeile + z)) + rest > lauf:
            reihen.append(zeile); zeile = ""
        zeile += z
    reihen[-1] += _PFEIL
    return reihen


def textrichtung_muster(art: str, muster: str, zeilen: int | None = None) -> Zeichner:
    """Der Mustertext ``muster`` in der Richtung ``art`` wie im Fenster „Textrichtung ändern“ der Vorlage, am Ende ein Pfeil in Laufrichtung.
    Ohne ``zeilen`` eine Zeile, senkrecht zwei Spalten (Kachel), sonst so viele Zeilen (senkrecht: Spalten) fortlaufenden Textes (Vorschau). „dreh270“ dreht gegen den
    Uhrzeigersinn, die übrigen nicht waagerechten Richtungen mit ihm; senkrecht stehen ostasiatische Zeichen aufrecht und „senkrecht_lr“ reiht die
    Spalten von links; „asiatisch270“ dreht in der waagerechten Zeile jedes Zeichen für sich."""
    drehung = {"waagerecht": 0, "asiatisch270": 0, "dreh270": -VIERTELDREHUNG}.get(art, VIERTELDREHUNG)
    aufrecht = -VIERTELDREHUNG if art in ("senkrecht_rl", "senkrecht_lr", "asiatisch270") else 0    # eigene Drehung ostasiatischer Zeichen

    def f(p: QPainter, r) -> None:
        """Mustertext zeichnen."""
        r = QRectF(r)
        p.save(); p.setRenderHint(QPainter.Antialiasing)
        schrift = QFont(p.font()); schrift.setPixelSize(SCHRIFT_TEXTRICHTUNG_MUSTER_PX); p.setFont(schrift)
        fm = QFontMetricsF(schrift)
        hoehe = fm.height()

        def einzeln(z: str) -> bool:
            """Wahr, wenn das Zeichen für sich gedreht steht (der Pfeil zeigt immer in Laufrichtung)."""
            return bool(aufrecht) and z != _PFEIL and (art == "asiatisch270" or _breit(z))

        def weite(z: str) -> float:
            """Platz des Zeichens in Laufrichtung."""
            return hoehe if einzeln(z) else fm.horizontalAdvance(z)

        p.translate(r.center()); p.rotate(drehung)
        lauf = r.height() if drehung else r.width()
        if zeilen is None:                                              # Kachel: eine Zeile, senkrecht zwei Spalten (zeigt, wo die zweite steht)
            reihen = ([muster] if aufrecht and drehung else []) + [muster + _PFEIL]
        else:
            reihen = _musterzeilen(muster, zeilen, lauf, weite)
        if art == "senkrecht_lr":                                       # Spalten von links nach rechts
            reihen.reverse()
        breite = max(sum(map(weite, z)) for z in reihen)
        p.setPen(QColor(Farbe.TINTE_DUNKEL))                            # Kachel und Vorschau liegen auf weißem Papier
        for n, zeile in enumerate(reihen):
            x, oben = -breite / 2, (n - len(reihen) / 2) * hoehe
            for z in zeile:
                w = weite(z)
                if einzeln(z):
                    p.save(); p.translate(x + w / 2, oben + hoehe / 2); p.rotate(aufrecht)
                    p.drawText(QRectF(-w / 2, -hoehe / 2, w, hoehe), Qt.AlignCenter, z)
                    p.restore()
                else:
                    p.drawText(QPointF(x, oben + fm.ascent()), z)
                x += w
        p.restore()
    return f
