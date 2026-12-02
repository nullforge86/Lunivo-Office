"""Tür des Pakets ``core.objekte.wordart``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .textfx_daten import BAHNEN, BELEUCHTUNG, MATERIAL, PX, SCHLUESSEL, WARP_FORMEN, als_text, aus_text, hat_effekt, tiefe_faktor
from .textfx_vorgaben_modell import leuchten_vorgaben, reflektion_vorgaben, schatten_vorgaben, wordart_vorgaben

__all__ = ["BAHNEN", "BELEUCHTUNG", "MATERIAL", "PX", "SCHLUESSEL", "WARP_FORMEN", "als_text", "aus_text", "hat_effekt", "leuchten_vorgaben",
           "reflektion_vorgaben", "schatten_vorgaben", "tiefe_faktor", "wordart_vorgaben"]
