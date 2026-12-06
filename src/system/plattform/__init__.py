"""Tür des Pakets ``system.plattform``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .fenstertheme import knopf_ebenen, knopf_reihenfolge
from .protokoll import einrichten
from .prozess import beenden, starten
from .sperre import SperreBelegt, sperr_ordner, sperre_freigeben, sperre_oeffnen
from .sprachausgabe import LINUX, abspieler, hinweis_fehlt, programmname, system_da, system_sprechen, system_stimmen, system_stoppen

__all__ = ["LINUX", "SperreBelegt", "abspieler", "beenden", "einrichten", "hinweis_fehlt", "knopf_ebenen", "knopf_reihenfolge", "programmname", "sperr_ordner", "sperre_freigeben",
           "sperre_oeffnen", "starten", "system_da", "system_sprechen", "system_stimmen", "system_stoppen"]
