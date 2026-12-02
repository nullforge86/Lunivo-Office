"""Tür des Pakets ``core.dokument.abschnitte.bearbeitung``: Bearbeitung der Abschnitte über den Verlauf der Bearbeitungssitzung. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .abschnittsbearbeitung import AbschnittTeil, KOPF_FUSS

__all__ = ["AbschnittTeil", "KOPF_FUSS"]
