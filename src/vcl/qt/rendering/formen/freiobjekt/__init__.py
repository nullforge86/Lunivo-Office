"""Tür des Pakets ``vcl.qt.rendering.formen.freiobjekt``: das freie Objekt, das Formen, Bilder, Diagramme, SmartArt und Text in Objekten zusammenführt.
Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .frei_objekt import (ZEICHNER, aendern, aendern_innen, art_gewaehlt, bild_einfuegen, daten_lesen, daten_still, einfuegen, kette_aktualisieren,
    laeufe_zusammen, loesen, text_bereich, text_werte_anwenden, text_werte_lesen, verknuepfen, zeichnen, ziel)

__all__ = ["ZEICHNER", "aendern", "aendern_innen", "art_gewaehlt", "bild_einfuegen", "daten_lesen", "daten_still", "einfuegen", "kette_aktualisieren",
           "laeufe_zusammen", "loesen", "text_bereich", "text_werte_anwenden", "text_werte_lesen", "verknuepfen", "zeichnen", "ziel"]
