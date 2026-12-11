"""Textsatz in freien Objekten: WordArt als Bild (Satz und Zeichnung vom Kern) und wie viel Text in ein verknüpftes Textfeld passt."""
from PySide6.QtGui import QImage
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from writer.anbindung import laeufe_text
from writer.anbindung import wordart_bild, textfeld_passt


# ---- WordArt zeichnen ---------------------------------------------------------------------------------------------------
def wordart_zeichnen(d: dict) -> QImage:
    """Das WordArt-Objekt als Bild: Satz, Zeichnung und Textrichtung kommen fertig vom Kern; Qt hält nur das Bild."""
    breite, hoehe, roh = wordart_bild(d)
    return QImage(roh, breite, hoehe, breite * 4, QImage.Format_RGBA8888).copy()


def text_passt(d: dict, laeufe: list[dict], b: float, h: float) -> int:
    """Wie viele Zeichen der Läufe im Feld ``b`` x ``h`` stehen (Anfang der ersten Zeile, die nicht mehr passt) — für verknüpfte Textfelder."""
    return textfeld_passt(d, laeufe, b, h, Farbe.TEXT_STANDARD)


