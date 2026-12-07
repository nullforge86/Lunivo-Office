"""Längenfelder der Tabellenfenster: angezeigt in der Maßeinheit der Oberfläche, gemerkt in Bildpunkten wie im Dokument."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.felder import EinheitFeld
from writer.werte import mm_zu_px, px_zu_mm

_HOECHSTENS_MM = 1000.0
_EINHEITEN = ("mm", "cm", "in", "pt")
_GENAU = 1e-6


def laengenfeld(px: float = 0.0) -> EinheitFeld:
    """Längenfeld aus einem Pixelwert."""
    return EinheitFeld(px_zu_mm(px), 0.0, _HOECHSTENS_MM, _EINHEITEN)


def setze_px(feld: EinheitFeld, px: float) -> None:
    """Pixelwert in das Feld setzen."""
    feld.setValue(px_zu_mm(px))


def lies_px(feld: EinheitFeld, alt: float) -> float:
    """Der Wert des Feldes in Bildpunkten; unverändert bleibt genau der alte Wert (keine Rundungsänderung)."""
    return alt if abs(feld.value() - px_zu_mm(alt)) < _GENAU else mm_zu_px(feld.value())
