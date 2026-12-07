"""Anbindung der Oberfläche an ``core.objekte.bilder.modell.bildformat`` über ``framework.anbindung.bildformat``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import (svg_masse as _fw_svg_masse, formate as _fw_formate, max_entpackt_bytes as _fw_max_entpackt_bytes,
    format_erkennen as _fw_format_erkennen, entpacken as _fw_entpacken)
from writer.werte import eigene_kopie, Bildfehler
from framework.schnittstellen.datentypen import Bildfehler as _Bildfehler


@cache
def formate():
    """Liefert formate als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_formate())


@cache
def max_entpackt_bytes():
    """Liefert max entpackt bytes als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_max_entpackt_bytes())


def entpacken(blob: bytes, grenze: int = 52428800) -> bytes:
    """gzip-gepackte Bilddaten (SVGZ, EMZ, WMZ) entpacken, höchstens ``grenze`` Bytes; andere Daten bleiben unverändert."""
    try:
        return eigene_kopie(_fw_entpacken(blob, grenze))
    except _Bildfehler as e:
        raise Bildfehler(str(e)) from None


def format_erkennen(blob: bytes) -> str | None:
    """Das Bildformat am Dateikopf (nicht an der Endung); None, wenn es keines der bekannten ist."""
    return eigene_kopie(_fw_format_erkennen(blob))


def svg_masse(daten: bytes) -> tuple[float, float] | None:
    """Breite und Höhe eines SVG-Bildes."""
    return _fw_svg_masse(daten)
