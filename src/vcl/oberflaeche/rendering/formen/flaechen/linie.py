"""Linienarten und ihr Zeichnen."""
from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass
from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QColor, QPainter, QPen
from PySide6.QtWidgets import QApplication
from writer.anbindung import linie_aus_zeichnen, rahmen
from writer.anbindung import stile_aus_linien as stile
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.widgets.bausteine.abstaende import BILDPUNKTE_JE_PUNKT, STIFT_LINIE_MIN
from writer.anbindung import alle_seiten
from vcl.oberflaeche.rendering.formen.grundlagen import raster_malen


_STRICH = {None: Qt.SolidLine, "dot": Qt.DotLine, "dash": Qt.DashLine, "dashdot": Qt.DashDotLine, "dashdotdot": Qt.DashDotDotLine}


def _bauen() -> dict:
    """Die Linienarten der Auswahl „Formatvorlage“: Schlüssel → (Name, Strichart, DOCX-Wert, Bahnen, wellig). Die Tabelle steht Qt-frei in ``core/layout/drucklayout/ausgabe/objekte/linien.py``;
    hier wird nur die Strichart zu Qt-Werten."""
    return {k: (n, s if isinstance(s, tuple) else _STRICH[s], d, bahnen, wellig) for k, (n, s, d, bahnen, wellig) in stile().items()}


STILE = _bauen()


LINIENARTEN = {k: (v[0], v[1]) for k, v in STILE.items()}                              # Name und Strichart (wie bisher)


_VON_DOCX = {v[2]: k for k, v in STILE.items()}


def docx_wert(art: str) -> str:
    """Wert von ``w:val`` für eine Linienart (unbekannt: einfach)."""
    return STILE.get(art, STILE["einfach"])[2]


def art_aus_docx(wert: str | None) -> str:
    """Linienart zum DOCX-Wert."""
    return _VON_DOCX.get(wert or "", "einfach")


def strich_zeichner(art: str, breite_pt: float = 1.0) -> Callable:
    """Zeichner ``zeichnen(painter, rechteck, farbe=None)`` für das Strichbild einer Linienart in Auswahlen; ohne ``farbe`` die Textfarbe des Themas."""
    def zeichnen(p: QPainter, r: QRectF, farbe: QColor | None = None) -> None:
        """Vorschau der Strichart zeichnen."""
        farbe = farbe or QApplication.palette().text().color()
        mitte = r.center().y()
        Linie(farbe.name(), breite_pt, art).zeichne(p, r.left(), mitte, r.right(), mitte, BILDPUNKTE_JE_PUNKT)
    return zeichnen


@dataclass
class Linie:
    """Linie mit Farbe, Breite, Art und Seiten."""
    farbe: str = Farbe.SCHWARZ
    breite_pt: float = 1.0
    art: str = "einfach"
    seiten: str = alle_seiten()
    abstand: str = ""                    # Abstand zum Text in pt: "oben,unten,links,rechts" (leer = Vorgabe), nur beim Absatzrahmen

    def text(self) -> str:
        """Linie als Text zum Speichern."""
        basis = f"{self.farbe}|{self.breite_pt:g}|{self.art}"
        if self.abstand:
            return f"{basis}|{self.seiten}|{self.abstand}"
        return basis if self.seiten == alle_seiten() else f"{basis}|{self.seiten}"

    def polster(self) -> tuple[float, float, float, float] | None:
        """(oben, unten, links, rechts) in pt, wenn ein eigener Abstand gesetzt ist."""
        try:
            o, u, l, r = (float(x) for x in self.abstand.split(","))
            return o, u, l, r
        except ValueError:
            return None

    @classmethod
    def aus_text(cls, text: str | None) -> "Linie | None":
        """Linie aus gespeichertem Text."""
        if not text:
            return None
        t = text.split("|")
        try:
            return cls(t[0] or Farbe.SCHWARZ, float(t[1]) if len(t) > 1 and t[1] else 1.0, t[2] if len(t) > 2 and t[2] else "einfach",
                       t[3] if len(t) > 3 else alle_seiten(), t[4] if len(t) > 4 else "")
        except ValueError:
            return None

    def mit_seiten(self, seiten: str) -> "Linie":
        """Kopie für bestimmte Seiten."""
        return Linie(self.farbe, self.breite_pt, self.art, "".join(s for s in "tblrh" if s in seiten), self.abstand)

    def stift(self, massstab: float = 1.0) -> QPen:
        """QPen der Linie (bei Mehrfachlinien die Gesamtbreite); ``massstab`` rechnet pt in Bildpunkte um (96/72 am Bildschirm, mal Zoom)."""
        p = QPen(QColor(self.farbe), max(STIFT_LINIE_MIN, self.breite_pt * massstab))
        p.setStyle(LINIENARTEN.get(self.art, LINIENARTEN["einfach"])[1] if not isinstance(STILE.get(self.art, STILE["einfach"])[1], tuple) else Qt.SolidLine)
        return p

    def _bahn_stift(self, w: float, dicke: float, strich) -> QPen:
        """Zeichenstift für eine Linienbahn."""
        p = QPen(QColor(self.farbe), max(STIFT_LINIE_MIN, w * dicke))
        if isinstance(strich, tuple):
            p.setDashPattern(list(strich))
        else:
            p.setStyle(strich)
        p.setCapStyle(Qt.FlatCap)
        return p

    def zeichne(self, p: QPainter, x1: float, y1: float, x2: float, y2: float, massstab: float = 1.0) -> None:
        """Eine einzelne Linie in ihrer Art: einfach, gestrichelt, mehrfach (Bahnen nebeneinander) oder wellig (gezeichnet über ``core/layout/drucklayout/ausgabe/objekte/linien.py``)."""
        rand = max(4.0, self.breite_pt * 4 * max(1.0, massstab))              # Platz für die äußeren Bahnen von Mehrfachlinien
        raster_malen(p, QRectF(min(x1, x2), min(y1, y2), abs(x2 - x1), abs(y2 - y1)), lambda f: linie_aus_zeichnen(f, self.farbe, self.breite_pt, self.art, x1, y1, x2, y2, massstab), rand=rand)

    def rahmen_zeichnen(self, p: QPainter, r: QRectF, massstab: float = 1.0, innen_y=()) -> None:
        """Zeichnet die gemeinten Seiten eines Rechtecks in der Linienart. ``innen_y``: Höhen der Linien zwischen Absätzen (nur wenn ``h`` gesetzt ist)."""
        raster_malen(p, r, lambda f: rahmen(f, self.farbe, self.breite_pt, self.art, self.seiten, (r.x(), r.y(), r.width(), r.height()), massstab, tuple(innen_y)), rand=max(4.0, self.breite_pt * 3))
