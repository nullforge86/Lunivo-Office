"""Stilkacheln im Band „SmartArt-Design“ nach der Vorlage: Organigramm-Motiv (ein Kasten oben, zwei unten, Linien) in den fünf Stilen.

``stil_bild_org(nr, groesse)``  Kachel des Formenstils ``nr`` (``SA.STILE``: Flach, Einfach, Hell, Kräftig, 3D)
``stile_galerie_org(b)``        die fünf Kacheln im Band samt Popup (Aufbau wie ``diagramm_stile_galerie``); ``GALERIEN`` meldet sie als ``smartartStile``
``smartart_stile_klappe(b)``    das Popup, auch neben dem SmartArt im Dokument (dort kompakt, im Band groß): die Stile, darunter die Farbserien als Punkte
Befehl bleibt ``smartartStil`` (``vcl/oberflaeche/fenster/befehle/kontextreiter/smartarttools.py``); gerechnet wird hier nichts.
"""
from __future__ import annotations

from collections.abc import Sequence

from PySide6.QtCore import QRectF, QPointF, QSize, Qt
from PySide6.QtGui import QColor, QLinearGradient, QPainter, QPen, QPixmap

from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.widgets.bausteine.felder import FarbPunkte
from vcl.oberflaeche.widgets.menues.auswahl import RasterAuswahl
from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_SMARTART_STIL_BAND, GROESSE_SMARTART_STIL_POPUP, STIFT_BETONT
from vcl.oberflaeche.widgets.bausteine.abstaende import SPALTEN_SMARTART_FARBPUNKTE, SPALTEN_SMARTART_KLAPPE
from writer.objektwerkzeuge.smartart import katalog
from .smartart_menues import _sa

BAND_KACHEL = QSize(*GROESSE_SMARTART_STIL_BAND)
POPUP_KACHEL = QSize(*GROESSE_SMARTART_STIL_POPUP)


def stil_bild_org(nr: int, groesse: QSize = BAND_KACHEL, toene: Sequence[str] | None = None) -> QPixmap:
    """Stilvorschau eines Organigramms; ``toene``: die Farben des oberen und der beiden unteren Kästen (ohne Angabe alle in der Akzentfarbe)."""
    toene = list(toene) if toene else [Farbe.AKZENT]
    pm = QPixmap(groesse); pm.fill(Qt.transparent)
    p = QPainter(pm); p.setRenderHint(QPainter.Antialiasing)
    w, h = groesse.width(), groesse.height()
    kw, kh = w * 0.34, h * 0.20
    oben = QRectF((w - kw) / 2, h * 0.16, kw, kh)
    unten = [QRectF(w * 0.12, h * 0.64, kw, kh), QRectF(w * 0.54, h * 0.64, kw, kh)]
    p.setPen(QPen(QColor(toene[0]).darker(110), 1))                              # Linien: Stamm, Querstrich, zwei Äste
    mitte, quer = w / 2, h * 0.52
    p.drawLine(QPointF(mitte, oben.bottom()), QPointF(mitte, quer))
    p.drawLine(QPointF(unten[0].center().x(), quer), QPointF(unten[1].center().x(), quer))
    for r in unten:
        p.drawLine(QPointF(r.center().x(), quer), QPointF(r.center().x(), r.top()))
    for i, r in enumerate([oben, *unten]):
        c = QColor(toene[i % len(toene)])
        if nr == 2:                                                               # Hell: blasse Fläche
            p.setBrush(c.lighter(160)); p.setPen(QPen(c.lighter(130), 1))
        elif nr == 3:                                                             # Kräftig: dunkler Rand
            p.setBrush(c); p.setPen(QPen(c.darker(150), STIFT_BETONT))
        elif nr == 4:                                                             # 3D: Verlauf
            g = QLinearGradient(r.topLeft(), r.bottomLeft()); g.setColorAt(0, c.lighter(135)); g.setColorAt(1, c.darker(125))
            p.setBrush(g); p.setPen(QPen(c.darker(150), 1))
        elif nr == 1:                                                             # Einfach: Fläche mit dünnem Rand
            p.setBrush(c); p.setPen(QPen(c.darker(125), 1))
        else:                                                                     # Flach
            p.setBrush(c); p.setPen(Qt.NoPen)
        p.drawRect(r)
    p.end()
    return pm


def _toene(farben: Sequence[str]) -> tuple[str, ...]:
    """Die Farben der drei Kästen einer Kachel wie im fertigen Organigramm, das je Ebene färbt: oben die erste, unten die zweite Farbe der Serie."""
    return farben[0], farben[1], farben[1]


def _zeichner(nr: int, toene: Sequence[str] | None):
    """Zeichner einer Kachel in der Kachelgröße der Klappe."""
    return lambda p, r: p.drawPixmap(r.topLeft(), stil_bild_org(nr, r.size().toSize(), toene))


def smartart_stile_klappe(b, gross: bool = False) -> RasterAuswahl:
    """Die SmartArt-Formenstile als Klappe (Band „SmartArt-Design“ und Schnellleiste am SmartArt) wie in der Vorlage: die fünf Stile als
    Kacheln, darunter die Farbserien als Punkte. Ein Punkt färbt die Kacheln um, ein Klick auf einen Stil setzt den Stil und die gewählte
    Farbserie. Beim Öffnen zeigt die Klappe Stil und Farbserie des markierten SmartArt. Neben dem SmartArt kompakt im Einheitsmaß;
    ``gross``: die Klappe des Bandes mit großen Kacheln (``GROESSE_SMARTART_STIL_POPUP``)."""
    kat = katalog()
    serien = list(kat.farben.items())
    zustand: dict = {"stil": 1, "serie": None}                                   # erst ein Klick auf einen Punkt ändert die Farbserie
    m = RasterAuswahl(b.w, titel="Formenstile", spalten=SPALTEN_SMARTART_KLAPPE, groesse=POPUP_KACHEL)

    def faerben(n: int | None) -> None:
        """Die Kacheln in der Farbserie Nummer ``n`` zeigen (``None``: in der Akzentfarbe)."""
        toene = None if n is None else _toene(serien[n][1])
        m.leeren()
        for i, name in enumerate(kat.stile):
            m.kachel(str(i), name, _zeichner(i, toene), aktuell=i == zustand["stil"])

    def punkt(n: int) -> None:
        """Farbpunkt gewählt."""
        zustand["serie"] = serien[n][0]
        faerben(n)

    def auffrischen() -> None:
        """Stand des markierten SmartArt lesen."""
        d = _sa(b)
        zustand.update(stil=d.get("stil", 1), serie=None)
        an = next((n for n, (name, _f) in enumerate(serien) if name == d.get("farben", "Blau")), None)
        punkte.setze(an)
        faerben(an)
    punkte = FarbPunkte([(name, list(f)) for name, f in serien], spalten=SPALTEN_SMARTART_FARBPUNKTE, titel="Farbserie")
    punkte.gewaehlt.connect(punkt)
    m.zeile(punkte)
    auffrischen()
    m.aboutToShow.connect(auffrischen)
    m.gewaehlt.connect(lambda k: b.smartartStil(None, int(k), zustand["serie"]))
    if not gross:
        m.einheitsmass()
    return m


def stile_galerie_org(b) -> dict:
    """Kacheln der Organigrammstile; der Pfeil öffnet die Klappe mit den Farbpunkten."""
    return {"kacheln": [(name, stil_bild_org(i), lambda i=i: b.smartartStil(None, i)) for i, name in enumerate(katalog().stile)],
            "menue": smartart_stile_klappe(b, gross=True), "name": "SmartArt-Stile"}
