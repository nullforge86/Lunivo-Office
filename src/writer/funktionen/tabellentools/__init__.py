"""Bedienelemente des Reiters „Tabellentools“ (Qt-frei): Anschluss ans Framework und Auswertung der Fensterwerte.

Tür des Pakets: Aufrufer außerhalb importieren nur von hier."""
from __future__ import annotations

from .aenderung import aenderung
from .anschluss import (eigenschaften, eigenschaften_anwenden, formel_einfuegen, formelfunktionen, formelrichtungen, formelvorschlag,
    hat_verbundene_zellen, kopfzeilen, schnell_rechnen, spalten_teilbar, spalten_teilen)

__all__ = ["aenderung", "eigenschaften", "eigenschaften_anwenden", "formel_einfuegen", "formelfunktionen", "formelrichtungen", "formelvorschlag",
           "hat_verbundene_zellen", "kopfzeilen", "schnell_rechnen", "spalten_teilbar", "spalten_teilen"]
