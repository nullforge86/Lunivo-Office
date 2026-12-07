"""Vektorbilder (EMF/WMF): reicht Erkennen, Größe und Rastern an das Framework weiter; die Oberfläche zeigt nur das fertige Bild."""
from __future__ import annotations

from framework.dokumentverwaltung.kerndienste import ist_emf, ist_wmf, masse_px
from framework.dokumentverwaltung.kerndienste import metafile_rgba as _rgba


def ist_metafile_emf(blob: bytes) -> bool:
    """Wahr, wenn die Daten ein EMF sind."""
    return ist_emf(blob)


def ist_metafile_wmf(blob: bytes) -> bool:
    """Wahr, wenn die Daten ein WMF sind."""
    return ist_wmf(blob)


def metafile_masse_px(blob: bytes) -> tuple[float, float] | None:
    """Maße des Metafiles in Pixel."""
    return masse_px(blob)


def metafile_rgba(blob: bytes, breite_px: int = 0, hoehe_px: int = 0) -> tuple[int, int, bytes] | None:
    """Metafile als Rasterbild (RGBA) in der Größe."""
    return _rgba(blob, breite_px, hoehe_px)
