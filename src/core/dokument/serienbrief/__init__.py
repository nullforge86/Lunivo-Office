"""Sendungen auf dem Dokumentmodell: Umschlag und Etiketten.

Tür des Pakets ``core.dokument.serienbrief``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .etiketten import ETIKETTEN, etiketten_erstellen
from .umschlag import UMSCHLAEGE, umschlag_erstellen
from .umschlag_satz import UMSCHLAG_GROESSEN, UmschlagAngaben, UmschlagLage, umschlag_dokument, umschlag_lage, umschlag_voranstellen

__all__ = ["ETIKETTEN", "UMSCHLAEGE", "etiketten_erstellen", "umschlag_erstellen", "UMSCHLAG_GROESSEN", "UmschlagAngaben", "UmschlagLage",
           "umschlag_dokument", "umschlag_lage", "umschlag_voranstellen"]
