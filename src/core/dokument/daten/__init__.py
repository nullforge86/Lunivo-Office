"""Tür des Pakets ``core.dokument.daten``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .pruefung import pruefe_dokument
from .serialisierung import bloecke_aus_daten, bloecke_zu_daten, dokument_aus_daten, dokument_zu_daten

__all__ = ["pruefe_dokument", "bloecke_aus_daten", "bloecke_zu_daten", "dokument_aus_daten", "dokument_zu_daten"]
