from __future__ import annotations
import dataclasses
from writer.funktionen import bearbeiten as _bearbeiten
import copy
import os
from PySide6.QtGui import QImage, QImageReader
from writer.werte import Bereich, Stelle
from writer.werte import mm_zu_px as mm_to_px
from writer.funktionen.objekte import deckblatt_entfernen
from writer.funktionen.objekte import deckblatt_kennzeichen
from writer.funktionen.objekte import deckblatt_textfelder


def zeichnen(p, name: str, r, mit_text: bool = True) -> None:
    """Gestaltung ``name`` auf das Blatt ``r`` (QPainter, QRectF): für die Galerie."""
    from vcl.qt.rendering.formen import raster_malen
    from writer.anbindung import zeichnen as ZW
    raster_malen(p, r, lambda f: ZW.deckblatt(f, name, (r.x(), r.y(), r.width(), r.height()), mit_text))                  # der Kern zeichnet, Qt legt nur das fertige Bild auf


def grafik_bild(name: str, breite_px: int, hoehe_px: int) -> QImage:
    from vcl.qt.rendering.formen import raster_bild
    from writer.anbindung import zeichnen as ZW
    return raster_bild(breite_px, hoehe_px, lambda f: ZW.deckblatt_grafik(f, name, (0, 0, breite_px, hoehe_px)), (255, 255, 255, 255))


def einfuegen(ed, name: str, quer: bool = False) -> None:
    """Deckblatt ``name`` als ersten Abschnitt an den Anfang setzen (ersetzt ein vorhandenes). Die Platzhalter stehen als frei platzierbare
    Textfelder auf dem Blatt; Lage, Größe und Schrift je Feld rechnet der Kern."""
    _setzen(ed, quer, f"Deckblatt {name}", lambda bw, bh: grafik_bild(name, round(bw), round(bh)), deckblatt_kennzeichen(name),
            lambda bw, bh: deckblatt_textfelder(name, bw, bh, quer))


def einfuegen_bild(ed, pfad: str, quer: bool = False) -> bool:
    """Die Bilddatei ``pfad`` (z. B. eine heruntergeladene Deckblattvorlage) als Deckblatt an den Anfang setzen (ersetzt ein vorhandenes).
    → ``False``, wenn die Datei kein lesbares Bild ist."""
    leser = QImageReader(pfad)
    leser.setAutoTransform(True)                        # Fotos stehen so, wie die Kamera sie gehalten hat
    img = leser.read()
    if img.isNull():
        return False
    _setzen(ed, quer, f"Deckblatt {os.path.basename(pfad)}", lambda bw, bh: _auf_blatt(img, bw, bh), deckblatt_kennzeichen(), lambda bw, bh: ())
    return True


def _auf_blatt(img: QImage, blatt_b: float, blatt_h: float) -> QImage:
    """Der mittige Ausschnitt von ``img`` im Seitenverhältnis des Blattes: das Bild füllt das Blatt unverzerrt, in seiner eigenen Auflösung."""
    breite = min(img.width(), round(img.height() * blatt_b / blatt_h))
    hoehe = min(img.height(), round(img.width() * blatt_h / blatt_b))
    return img.copy(int((img.width() - breite) / 2), int((img.height() - hoehe) / 2), breite, hoehe)


def _setzen(ed, quer: bool, bild_name: str, bild, kennzeichen, textfelder_fuer) -> None:
    """Ein Deckblatt als ersten Abschnitt an den Anfang setzen: ``bild(breite_px, hoehe_px)`` liefert die Grafik des Blattes, ``kennzeichen``
    den Absatz, der es als Deckblatt ausweist, ``textfelder_fuer(breite_px, hoehe_px)`` seine frei platzierbaren Textfelder."""
    from vcl.qt.rendering.formen import frei_objekt_zeichnen
    deckblatt_entfernen(ed.kennung)            # ein vorhandenes Deckblatt nimmt das Framework heraus
    alt = copy.deepcopy(ed.page)
    rest = copy.deepcopy(alt)                           # das Dokument nach dem Deckblatt: alles wie bisher, Wasserzeichen nur dort
    rest.watermark = {**(alt.watermark or {}), "abschnitt": True} if alt.watermark else {"abschnitt": True, "deckblatt_leer": True}
    deck = copy.deepcopy(alt)
    deck.set_orientation(quer)
    for hf in ("header", "footer", "first_header", "first_footer", "even_header", "even_footer"):
        getattr(deck, hf).text = ""
    deck.diff_first = False
    bw, bh = mm_to_px(deck.width_mm), mm_to_px(deck.height_mm)
    deck.watermark = {"bild": _bild_text(bild(bw, bh)), "bild_name": bild_name, "ganzseitig": True,
                      "auswaschen": False, "transparenz": 0, "winkel": 0, "abschnitt": True}
    textfelder = tuple(textfelder_fuer(bw, bh))
    bilder = [ed._png(frei_objekt_zeichnen("textfeld", dict(t.daten), t.breite, t.hoehe)) for t in textfelder]     # die Darstellung je Textfeld

    ed.ansicht._befehl(lambda: _bearbeiten.aenderung_deckblatt_einfuegen(ed.kennung, kennzeichen, deck.als_felder(), rest.als_felder(), textfelder, bilder))


def _bild_text(img: QImage) -> str:
    from vcl.qt.rendering.textfelder.wasserzeichen import bild_zu_text
    return bild_zu_text(img)
