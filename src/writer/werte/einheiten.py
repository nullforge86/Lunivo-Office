"""Maßeinheiten für die Oberfläche: Millimeter und Bildpunkte (96 dpi), über das Framework."""
from __future__ import annotations

from framework.schnittstellen.programm import mm_zu_px as _mm_zu_px, px_je_mm as _px_je_mm, px_zu_mm as _px_zu_mm


def px_je_mm() -> float:
    """Bildpunkte je Millimeter (96 dpi)."""
    return _px_je_mm()


def mm_zu_px(mm: float) -> float:
    """Millimeter in Pixel umrechnen."""
    return _mm_zu_px(mm)


def px_zu_mm(px: float) -> float:
    """Pixel in Millimeter umrechnen."""
    return _px_zu_mm(px)
