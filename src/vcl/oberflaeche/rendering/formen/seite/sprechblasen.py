"""Zeichnet Sprechblasen für Kommentare."""
from __future__ import annotations
from PySide6.QtCore import QRectF
from PySide6.QtGui import QColor, QPainter
from writer.kommentarwerkzeuge import Sprechblase, BlasenSchrift, katalog as SBW_katalog, ortszeit
from vcl.oberflaeche.rendering.formen.grundlagen import raster_malen
from writer.anbindung import blase, blasen_verbindung


def menue_rect(r: QRectF) -> QRectF:
    """Die Fläche des Menüzeichens „☰“ oben rechts in der Blase (für den Klick)."""
    return QRectF(r.right() - 28, r.y() + 6, 24, SBW_katalog().kopf_hoehe + 4)


def sprechblase_zeichnen(p: QPainter, bl: Sprechblase, r: QRectF, font: BlasenSchrift, druck: bool = False) -> None:
    """Eine Blase zeichnen wie eine Karte: Kreis mit Initial, Name fett, Datum, Menüzeichen, darunter der Text — Farben des Designs, Kreis in der Farbe des Kommentars. Gezeichnet vom Kern."""
    from PySide6.QtGui import QGuiApplication, QPalette
    pal = QPalette() if druck else QGuiApplication.palette()                # im Druck immer helle Farben, nie die des dunklen Designs
    katalog = SBW_katalog()

    def farbe(c: QColor) -> tuple:
        """Farbe als RGBA-Tupel."""
        return c.red(), c.green(), c.blue(), c.alpha()
    farben = (farbe(pal.color(QPalette.Button)), farbe(pal.color(QPalette.Mid)), farbe(pal.color(QPalette.ButtonText)))
    fb = QColor(bl.farbe)
    raster_malen(p, r, lambda f: blase(f, bl.autor, ortszeit(bl.datum), farbe(fb), bl.text or "", (r.x(), r.y(), r.width(), r.height()), font, farben), rand=katalog.blase_rand, ueber=katalog.blase_ueberabtastung)


def verbindung(p: QPainter, bl: Sprechblase, x_text: float, y_text: float, r: QRectF, rechts: bool) -> None:
    """Linie vom Text zur Blase: waagerecht aus dem Seitenrand, dann zur Mitte der Kopfzeile."""
    katalog = SBW_katalog()
    c = QColor(bl.farbe)
    flaeche = QRectF(min(x_text, r.left()) - 12, min(y_text, r.top()) - 2, abs(r.left() - x_text) + r.width() + 24, abs(y_text - r.top()) + r.height() + 4)
    raster_malen(p, flaeche, lambda f: blasen_verbindung(f, (c.red(), c.green(), c.blue(), c.alpha()), x_text, y_text, (r.x(), r.y(), r.width(), r.height()), rechts), rand=katalog.blase_rand, ueber=katalog.blase_ueberabtastung)
