"""Tür des Pakets ``writer.dokumentansicht.navigation``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .gehe_zu import gehe_zu_eingabe_titel, gehe_zu_element, gehe_zu_elemente, gehe_zu_hat_elemente

__all__ = ["gehe_zu_eingabe_titel", "gehe_zu_element", "gehe_zu_elemente", "gehe_zu_hat_elemente"]
