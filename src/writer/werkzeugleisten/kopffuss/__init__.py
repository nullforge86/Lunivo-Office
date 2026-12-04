"""Bedienelemente der Funktion „Kopf- und Fußzeile“ (Qt-frei): Reiter, Anschluss ans Framework, Ereignisse, Zustände.

Tür des Pakets: Aufrufer außerhalb importieren nur von hier."""
from __future__ import annotations

from .anschluss import KopfFussAnschluss
from .ereignisse import KopfFussEreignisse
from .kontext_reiter import KOPFFUSS
from .zustaende import KopfFussZustaende

__all__ = ["KOPFFUSS", "KopfFussAnschluss", "KopfFussEreignisse", "KopfFussZustaende"]
