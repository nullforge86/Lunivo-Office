"""Tür des Pakets ``core.bearbeitung.sitzung``: die Bearbeitungssitzung, die alle Bearbeitungen des Kerns zusammenführt, und der Kontext an der Schreibmarke. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .bearbeitungssitzung import Bearbeitungssitzung, Bearbeitungssitzung as Sitzung
from .kontext import Kontext

__all__ = ["Bearbeitungssitzung", "Kontext", "Sitzung"]
