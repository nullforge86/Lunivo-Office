"""DOCX: Namensräume, Einheiten und die Zuordnung der DrawingML-Geometrien zu den Formen des Programms – gemeinsame Grundlage der Umwandlungen."""
from __future__ import annotations

from filter.docx.docx_erhalt import W_NS


NS = {
    "w": W_NS,
    "wp": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "wps": "http://schemas.microsoft.com/office/word/2010/wordprocessingShape",
    "v": "urn:schemas-microsoft-com:vml",
    "o": "urn:schemas-microsoft-com:office:office",
    "mc": "http://schemas.openxmlformats.org/markup-compatibility/2006",
}


_WP = "{" + NS["wp"] + "}"
_A = "{" + NS["a"] + "}"


_WPS = "{" + NS["wps"] + "}"
EMU_JE_PX = 9525.0


FORM_URI = NS["wps"]


# Voreinstellung der Geometrie in DrawingML (``a:prstGeom``) ↔ Name der Form im Katalog des Programms (kleingeschrieben, wie der Renderer sie liest)
GEOMETRIE = {"rect": "rechteck", "roundRect": "abgerundet", "ellipse": "ellipse", "line": "linie", "straightConnector1": "linie",
              "triangle": "dreieck", "rtTriangle": "rechtwinkliges_dreieck", "diamond": "raute", "heptagon": "siebeneck", "plus": "kreuz", "cross": "kreuz",
              "homePlate": "pfeil_fuenfeck", "chevron": "chevron", "star4": "stern4", "star6": "stern6", "star8": "stern8", "can": "zylinder", "downArrow": "blockpfeil_unten",
              "upArrow": "blockpfeil_oben", "leftArrow": "blockpfeil_links", "rightArrow": "blockpfeil_rechts", "wedgeRectCallout": "rechteck", "hexagon": "sechseck", "pentagon": "fuenfeck", "octagon": "achteck", "star5": "stern", "heart": "herz",
              "parallelogram": "parallelogramm", "trapezoid": "trapez", "cloud": "wolke"}


GEOMETRIE_UMGEKEHRT = {v: k for k, v in GEOMETRIE.items()}


def _x(el, pfad: str):
    """XPath im Word-Namensraum auswerten."""
    return el.xpath(pfad, namespaces=NS)
