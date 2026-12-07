"""Auswahllisten der Sendungen für die Oberfläche: Umschlagformate und Etikettenbögen als Namen (die Maße bleiben im Kern)."""
from __future__ import annotations

from core.dokument import serienbrief as kern_serienbrief


def umschlag_formate() -> tuple[str, ...]:
    """Namen der Umschlagformate."""
    return tuple(kern_serienbrief.UMSCHLAEGE)


def etiketten_boegen() -> tuple[str, ...]:
    """Namen der Etikettenbögen."""
    return tuple(kern_serienbrief.ETIKETTEN)
