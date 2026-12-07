"""Anbindung der Oberfläche an ``core.dokument.abschnitte.seite`` über ``framework.anbindung.seite``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import (Seitenmasse, standardmasse as _fw_standardmasse, papier_name as _fw_papier_name, inhalt_px as _fw_inhalt_px, paper_mm as _fw_paper_mm)
from writer.werte import eigene_kopie


@cache
def paper_mm():
    """Liefert paper mm als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_paper_mm())


def standardmasse() -> Seitenmasse:
    """Blattgröße und Ränder (mm) der Seiteneinrichtung eines neuen Dokuments."""
    return _fw_standardmasse()


def papier_name(width_mm: float, height_mm: float) -> str:
    """Der Name des Papierformats mit diesen Maßen (hoch oder quer) oder „Benutzerdefiniert“."""
    return _fw_papier_name(width_mm, height_mm)


def inhalt_px(width_mm: float, height_mm: float, margin_top_mm: float, margin_bottom_mm: float, margin_left_mm: float,
              margin_right_mm: float) -> tuple[float, float]:
    """(Breite, Höhe) der Textfläche einer Seite in Bildpunkten."""
    return _fw_inhalt_px(width_mm, height_mm, margin_top_mm, margin_bottom_mm, margin_left_mm, margin_right_mm)
