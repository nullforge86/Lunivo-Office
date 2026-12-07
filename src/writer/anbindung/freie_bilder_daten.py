"""Anbindung der Oberfläche an ``core.objekte.formen.freie_bilder_daten`` über ``framework.anbindung.freie_bilder_daten``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import text_gerade as _fw_text_gerade, rechteck as _fw_rechteck, max_bildpunkte as _fw_max_bildpunkte, schema as _fw_schema
from writer.werte import eigene_kopie


@cache
def max_bildpunkte():
    """Liefert max bildpunkte als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_max_bildpunkte())


@cache
def schema():
    """Liefert schema als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_schema())


def text_gerade(dreh: float, fx: dict | None) -> bool:
    """„Text nicht drehen“: Form und Füllung gedreht, der Text bleibt aufrecht."""
    return _fw_text_gerade(dreh, fx)


def rechteck(anker: tuple[str, float, str, str, float, str], b: float, h: float, blatt_b: float, blatt_h: float, ml: float, mt: float, inhalt_b: float,
             inhalt_h: float, absatz_y: float = 0.0, spalte_x: float | None = None, seite: int = 1) -> tuple[float, float, float, float]:
    """Das Rechteck eines Objekts auf dem Blatt als ``(x, y, Breite, Höhe)``; ``anker``: (Bezug waagerecht, x, Ausrichtung, Bezug senkrecht, y, Ausrichtung)."""
    return _fw_rechteck(anker, b, h, blatt_b, blatt_h, ml, mt, inhalt_b, inhalt_h, absatz_y, spalte_x, seite)
