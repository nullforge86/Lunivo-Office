"""Wasserzeichen: Auswahllisten und Standardwerte des Einfügen-Fensters. Gezeichnet wird vom Kern; die Oberfläche erhält unveränderliche Werte."""
from __future__ import annotations

from core.dokument.wasserzeichen import (STANDARD_FARBE as modell_STANDARD_FARBE, VORGABEN as modell_VORGABEN, GROESSEN as modell_GROESSEN, ZOOMS as modell_ZOOMS,
    HORIZONTAL as modell_HORIZONTAL, VERTIKAL, FORMATE as modell_FORMATE, da as modell_da)
from framework.schnittstellen.datentypen import Wasserzeichenangabe

VORGABEN: tuple[str, ...] = tuple(modell_VORGABEN)
GROESSEN: tuple[int, ...] = tuple(modell_GROESSEN)
ZOOMS: tuple[int, ...] = tuple(modell_ZOOMS)
HORIZONTAL: tuple[tuple[str, str], ...] = tuple(modell_HORIZONTAL)
WASSERZEICHEN_VERTIKAL: tuple[tuple[str, str], ...] = tuple(VERTIKAL)
FORMATE: tuple[tuple[int, str], ...] = tuple(modell_FORMATE)
STANDARD_FARBE: str = modell_STANDARD_FARBE


def da(w: Wasserzeichenangabe | None) -> bool:
    """Ob das Wasserzeichen etwas zeigt (Text oder Bild)."""
    return modell_da(None if w is None else {**dict(w.weitere), "text": w.text, "bild": w.bild})
