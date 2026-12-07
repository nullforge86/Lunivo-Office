"""Sinnbild eines Diagramms aus seinen Angaben: grau gezeichnetes Strichbild wie die Kacheln der Vorlage.

Ein Zeichner für alle Stellen, die ein Diagramm klein zeigen: die Kacheln „Schnelllayout“ und die Bildchen der Varianten im Menü
„Diagrammelement hinzufügen“. ``angaben`` sind die Daten des Diagramms (``titel_an``, ``legende``, ``legende_pos``, ``labels``, ``elemente``);
mit ``varianten`` (einzeln aufgelöste Achsen, Gitter, Lagen und Arten) zeigt das Bild auch diese. Gezeichnet wird immer in der Größe der
Schnelllayout-Kachel; für ein kleineres Bild wird es danach verkleinert, damit die Verhältnisse gleich bleiben."""
from __future__ import annotations

from PySide6.QtCore import QPointF, QRectF, QSize, Qt
from PySide6.QtGui import QColor, QPainter, QPen, QPixmap, QPolygonF

from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_SCHNELLLAYOUT_BILD, STIFT_BILDCHEN
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from writer.anbindung import standard_elemente

SAEULEN = (0.55, 0.85, 0.40, 0.70)                    # Höhen der vier Beispielsäulen als Anteil der Zeichenfläche


def _variante(angaben: dict, name: str, ersatz):
    """Die einzeln aufgelöste Variante ``name``; ohne ``varianten`` gilt ``ersatz`` (der Schalter des ganzen Elements)."""
    return (angaben.get("varianten") or {}).get(name, ersatz)


def _titel_achsentitel(p, fl, angaben, el, w, h, mittel) -> None:
    """Titelbalken und Achsentitel; verkleinern die Zeichenfläche ``fl`` (ein überlagerter Titel nimmt ihr nichts)."""
    p.setPen(Qt.NoPen); p.setBrush(mittel)
    if angaben.get("titel_an"):
        p.drawRect(QRectF(w * 0.34, 8, w * 0.32, 3))
        if _variante(angaben, "titel_lage", "ueber") != "ueberlagert":
            fl.setTop(17)
    if _variante(angaben, "achsentitel_v", el.get("achsentitel")):
        p.drawRect(QRectF(6, h * 0.36, 3, h * 0.26)); fl.setLeft(fl.left() + 6)
    if _variante(angaben, "achsentitel_h", el.get("achsentitel")):
        p.drawRect(QRectF(w * 0.40, h - 9, w * 0.20, 2)); fl.setBottom(fl.bottom() - 6)


def _legende(p, fl, pos, w, h, mittel) -> None:
    """Legende im Sinnbild zeichnen."""
    feld = lambda r: (p.setPen(QPen(mittel, 1)), p.setBrush(Qt.NoBrush), p.drawRect(r), p.setPen(Qt.NoPen), p.setBrush(mittel))
    if pos == "unten":
        p.drawRect(QRectF(w * 0.30, h - 8, w * 0.40, 3)); fl.setBottom(min(fl.bottom(), h - 12))
    elif pos == "oben":
        feld(QRectF(w * 0.28, fl.top() - 1, w * 0.44, 7)); fl.setTop(fl.top() + 9)
    elif pos == "links":
        feld(QRectF(5, h * 0.40, 10, 14)); fl.setLeft(max(fl.left(), 19))
    else:
        feld(QRectF(w - 15, h * 0.40, 10, 14)); fl.setRight(min(fl.right(), w - 19))


def _achsenmarken_gitter(p, fl, angaben, el, hell) -> None:
    """Zahlenmarken der senkrechten Achse und das Gitter: Hauptlinien durchgezogen, Hilfslinien gepunktet dazwischen."""
    if _variante(angaben, "achse_v", el.get("achsen")):
        fl.setLeft(fl.left() + 5)
        for k in range(4):                                               # Zahlenmarken links
            y = fl.top() + 2 + k * (fl.height() - 4) / 3
            p.setPen(Qt.NoPen); p.setBrush(hell); p.drawRect(QRectF(fl.left() - 6, y - 0.5, 4, 1.5))
    waagerecht = [fl.top() + 2 + k * (fl.height() - 4) / 3 for k in range(4)]
    senkrecht = [fl.left() + k * fl.width() / 4 for k in range(5)]
    for an, stellen, punktiert, quer in (
            (_variante(angaben, "gitter_h", el.get("gitter")), waagerecht, False, True),
            (_variante(angaben, "gitter_hilf_h", False), [(a + b) / 2 for a, b in zip(waagerecht, waagerecht[1:])], True, True),
            (_variante(angaben, "gitter_v", False), senkrecht, False, False),
            (_variante(angaben, "gitter_hilf_v", False), [(a + b) / 2 for a, b in zip(senkrecht, senkrecht[1:])], True, False)):
        if not an:
            continue
        p.setPen(QPen(hell, 1, Qt.DotLine if punktiert else Qt.SolidLine))
        for stelle in stellen:
            if quer:
                p.drawLine(QPointF(fl.left(), stelle), QPointF(fl.right(), stelle))
            else:
                p.drawLine(QPointF(stelle, fl.top()), QPointF(stelle, fl.bottom()))


def _saeulen(p, fl, angaben, el, tab, n, farben) -> list[QRectF]:
    """Die Beispielsäulen mit Datenbeschriftung (an der gewählten Lage), Fehlerindikatoren und den Marken der waagerechten Achse. → die Säulen."""
    hell, mittel, dunkel, balken = farben
    breite = (fl.width() - 4) / n
    lage = _variante(angaben, "labels_lage", "ende_aussen")
    saeulen = []
    for i, hh in enumerate(SAEULEN):
        x = fl.left() + 3 + i * breite
        r = QRectF(x, fl.bottom() - (fl.height() - 4) * hh, breite * 0.62, (fl.height() - 4) * hh)
        p.setPen(QPen(mittel, 1)); p.setBrush(balken if i % 2 else QColor(Farbe.WEISS)); p.drawRect(r)
        if angaben.get("labels"):
            y = {"ende_innen": r.top() + 3, "zentriert": r.center().y(), "basis_innen": r.bottom() - 4}.get(lage, r.top() - 4)
            p.setPen(Qt.NoPen); p.setBrush(dunkel); p.drawRect(QRectF(r.center().x() - 3, y, 6, 1.5))
        if el.get("fehlerindikatoren"):
            p.setPen(QPen(dunkel, 1))
            p.drawLine(QPointF(r.center().x(), r.top() - 5), QPointF(r.center().x(), r.top() + 5))
            for y in (r.top() - 5, r.top() + 5):
                p.drawLine(QPointF(r.center().x() - 2, y), QPointF(r.center().x() + 2, y))
        if _variante(angaben, "achse_h", el.get("achsen")) and tab is None:
            p.setPen(Qt.NoPen); p.setBrush(hell); p.drawRect(QRectF(r.center().x() - 3, fl.bottom() + 2, 6, 1.5))
        saeulen.append(r)
    return saeulen


def _tabelle(p, tab, n, mittel) -> None:
    """Datentabelle im Sinnbild zeichnen."""
    p.setPen(QPen(mittel, STIFT_BILDCHEN)); p.setBrush(Qt.NoBrush); p.drawRect(tab)
    p.drawLine(QPointF(tab.left(), tab.center().y()), QPointF(tab.right(), tab.center().y()))
    for k in range(1, n):
        xx = tab.left() + k * tab.width() / n
        p.drawLine(QPointF(xx, tab.top()), QPointF(xx, tab.bottom()))


def _trendlinie(p, fl, art: str, saeulen: list[QRectF], dunkel) -> None:
    """Die Trendlinie in ihrer Art: Gerade, bis zum Rand verlängerte Gerade (Prognose), Kurve (exponentiell), Zug durch die Mittel (gleitend)."""
    p.setPen(QPen(dunkel, STIFT_BILDCHEN, Qt.DashLine)); p.setBrush(Qt.NoBrush)
    links, rechts, unten, hoehe = fl.left() + 3, fl.right() - 3, fl.bottom(), fl.height()
    if art == "gleitend":
        zug = [QPointF((a.center().x() + b.center().x()) / 2, (a.top() + b.top()) / 2) for a, b in zip(saeulen, saeulen[1:])]
    elif art == "exponentiell":
        zug = [QPointF(links + (rechts - links) * t, unten - hoehe * (0.20 + 0.65 * t * t)) for t in (0.0, 0.25, 0.5, 0.75, 1.0)]
    else:
        zug = [QPointF(links, unten - hoehe * 0.30), QPointF(fl.right() + 4 if art == "prognose" else rechts, unten - hoehe * 0.78)]
    p.drawPolyline(QPolygonF(zug))


def diagramm_strichbild(angaben: dict, groesse: QSize = QSize(*GROESSE_SCHNELLLAYOUT_BILD)) -> QPixmap:
    """Strichbild des Diagramms mit den Angaben ``angaben`` in der Größe ``groesse``: Titelbalken, Legende (Lage), Datenbeschriftungen,
    Achsen, Achsentitel, Gitternetz, Datentabelle, Fehlerindikatoren, Trendlinie."""
    voll = QSize(*GROESSE_SCHNELLLAYOUT_BILD)
    el = {**standard_elemente(), **(angaben.get("elemente") or {})}
    pm = QPixmap(voll); pm.fill(QColor(Farbe.WEISS))
    p = QPainter(pm); p.setRenderHint(QPainter.Antialiasing)
    w, h = float(voll.width()), float(voll.height())
    hell, mittel, dunkel = QColor(Farbe.SINNBILD_HELL), QColor(Farbe.SINNBILD_MITTEL), QColor(Farbe.SINNBILD_DUNKEL)
    balken = QColor(Farbe.LEISTE_RAND)
    fl = QRectF(10, 8, w - 20, h - 16)                                   # Zeichenfläche des Diagramms
    _titel_achsentitel(p, fl, angaben, el, w, h, mittel)
    if angaben.get("legende"):
        _legende(p, fl, angaben.get("legende_pos", "unten"), w, h, mittel)
    tab = None
    if el.get("datentabelle"):
        th = 14.0
        tab = QRectF(fl.left(), fl.bottom() - th, fl.width(), th); fl.setBottom(fl.bottom() - th - 1)
    _achsenmarken_gitter(p, fl, angaben, el, hell)
    achse_h, achse_v = _variante(angaben, "achse_h", el.get("achsen")), _variante(angaben, "achse_v", el.get("achsen"))
    p.setPen(QPen(mittel if achse_h else dunkel, STIFT_BILDCHEN)); p.drawLine(fl.bottomLeft(), fl.bottomRight())
    if achse_v:
        p.drawLine(fl.topLeft(), fl.bottomLeft())
    n = len(SAEULEN)
    saeulen = _saeulen(p, fl, angaben, el, tab, n, (hell, mittel, dunkel, balken))
    if el.get("trendlinie"):
        _trendlinie(p, fl, _variante(angaben, "trend_art", "linear"), saeulen, dunkel)
    if tab is not None:
        _tabelle(p, tab, n, mittel)
    p.setPen(QPen(mittel, 1)); p.setBrush(Qt.NoBrush); p.drawRect(QRectF(0.5, 0.5, w - 1, h - 1))
    p.end()
    return pm if groesse == voll else pm.scaled(groesse, Qt.KeepAspectRatio, Qt.SmoothTransformation)
