"""Tür des Pakets ``core.objekte.basis``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .objekt_angabe import ANGABE_FELDER, angabe_von, felder_aus_angabe
from .objektbearbeitung import ObjektTeil

__all__ = ["ANGABE_FELDER", "angabe_von", "felder_aus_angabe", "ObjektTeil"]
