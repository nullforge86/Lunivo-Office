"""Tür des Pakets ``core.suche.gehe_zu``: Sprungziele im Dokument („Gehe zu“). Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .gehe_zu import EINGABE as GEHE_ZU_EINGABE, ELEMENTE as GEHE_ZU_ELEMENTE, gehe_zu_stellen, gehe_zu_tabellen, springen, sprungpositionen, sprungziel

__all__ = ["GEHE_ZU_EINGABE", "GEHE_ZU_ELEMENTE", "gehe_zu_stellen", "gehe_zu_tabellen", "springen", "sprungpositionen", "sprungziel"]
