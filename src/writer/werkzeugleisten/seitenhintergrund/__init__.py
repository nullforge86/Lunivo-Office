"""Qt-freie Teile des Seitenhintergrunds: Zustände und die Wasserzeichen-Regel je Abschnitt.

Tür des Pakets: Aufrufer außerhalb importieren die hier genannten Namen von hier."""
from __future__ import annotations

from .wasserzeichen import UNVERAENDERT, abschnitt_wasserzeichen
from .zustaende import SeitenhintergrundZustaende

__all__ = ["SeitenhintergrundZustaende", "UNVERAENDERT", "abschnitt_wasserzeichen"]
