"""Tür des Pakets ``writer.anbindung.fund``: öffentliche Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .anbindung import (abstimmen, autokorrigiere, einsetzen, finde_probleme, fund, gelernt, loesen, markieren, thema_aufnehmen, uebernimm_schreibweise,
    verschieben, wort_bekannt, wort_muster)

__all__ = ["abstimmen", "autokorrigiere", "einsetzen", "finde_probleme", "fund", "gelernt", "loesen", "markieren", "thema_aufnehmen", "uebernimm_schreibweise",
           "verschieben", "wort_bekannt", "wort_muster"]
