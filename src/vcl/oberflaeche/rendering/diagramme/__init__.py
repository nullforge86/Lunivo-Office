"""Tür des Pakets ``vcl.oberflaeche.rendering.diagramme``: alle öffentlichen Namen des Pakets. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .diagramm import (NAMEN_QUELLEN, beispiel, bild, bild_aus_daten, diagramm_art, hat_linien, kombi_vorgabe, namen_angewendet, stile_liste, teil_geo,
    teil_rechtecke, teile)
from .diagramm_format import (
    box_rect, feld_von, flaeche_bild, flaeche_zeichnen, fuell_dict, fx_normal, linie_keine, pfeil_zeichnen, pinsel, rahmen_zeichnen, stift, teil_zeichnen,
    text_feld, textfarbe,
)
from .diagramm_stile import FARBSCHEMEN, farbschemen_flach, farbschemen_gruppen

__all__ = ["FARBSCHEMEN", "NAMEN_QUELLEN", "beispiel", "bild", "bild_aus_daten", "box_rect", "diagramm_art", "farbschemen_flach",
           "farbschemen_gruppen", "feld_von", "flaeche_bild", "flaeche_zeichnen", "fuell_dict", "fx_normal", "hat_linien", "kombi_vorgabe",
           "linie_keine", "namen_angewendet", "pfeil_zeichnen", "pinsel", "rahmen_zeichnen", "stift", "stile_liste", "teil_geo", "teil_rechtecke",
           "teil_zeichnen", "teile", "text_feld", "textfarbe"]
