"""Die Textsatz-Maschine der Anwendung: eine Stelle, die sagt, welche ``TextLayoutEngine`` Schriftmaße und Umbruch liefert.

Die Engine ist ein Objekt des Kerns. Das Framework holt sie hier, wenn es zeichnet oder misst, und gibt nach außen nur Maße und Zeichenlisten."""
from __future__ import annotations

from core.textsatz import TextLayoutEngine

_engine: TextLayoutEngine | None = None


def standard_engine() -> TextLayoutEngine:
    """Die Qt-freie HarfBuzz/FreeType-Engine für Kernlayout und Modellrendering."""
    global _engine
    if _engine is None:
        from core.formatierung.schrift.engine import HarfBuzzEngine
        _engine = HarfBuzzEngine()
    return _engine
