"""Nachschlagen im Katalog der Bereiche."""
from __future__ import annotations

from .katalog import BEREICHE, Bereich


def bereich(schluessel: str) -> Bereich:
    """Bereich der Randleiste zum Schlüssel."""
    return next(b for b in BEREICHE if b.schluessel == schluessel)


def zu_fenstertitel(titel: str) -> str:
    """→ Schlüssel des Bereichs, dessen Fenster diesen Titel trägt; leer, wenn das Fenster kein Bereich der Seitenleiste ist."""
    return next((b.schluessel for b in BEREICHE if b.fenstertitel and b.fenstertitel == titel), "")
