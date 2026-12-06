"""Tür des Pakets ``writer.formatierungswerkzeuge.formatvorlagen``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .katalog import (aendern, als_json, als_json_neu, anlegen, definition, design, designs, effekte, eigene_angaben, eingebaute_namen, farbschemen,
    ist_eigen, laden, laden_neu, loeschen, namen, pruefe_name, schriftpaare, ueberschrift_farbe, vorlage)
from .formatvorlagen import (formatvorlage_abgleichen, formatvorlage_anwenden, formatvorlage_aus_auswahl, tabs_als_text, tabs_aus_text,
    vorlage_formate_entfernen, vorlage_stellen)

__all__ = ["aendern", "als_json", "als_json_neu", "anlegen", "definition", "design", "designs", "effekte", "eigene_angaben", "eingebaute_namen",
           "farbschemen", "ist_eigen", "laden", "laden_neu", "loeschen", "namen", "pruefe_name", "schriftpaare", "ueberschrift_farbe", "vorlage",
           "formatvorlage_abgleichen", "formatvorlage_anwenden", "formatvorlage_aus_auswahl", "tabs_als_text", "tabs_aus_text",
           "vorlage_formate_entfernen", "vorlage_stellen"]
