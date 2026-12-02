"""Tür des Pakets ``writer.vorlagenkatalog``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .katalog import (aendern, als_json, als_json_neu, anlegen, definition, design, designs, effekte, eigene_angaben, eingebaute_namen, farbschemen, ist_eigen,
    laden, laden_neu, loeschen, namen, pruefe_name, schriftpaare, ueberschrift_farbe, vorlage)

__all__ = ["aendern", "als_json", "als_json_neu", "anlegen", "definition", "design", "designs", "effekte", "eigene_angaben", "eingebaute_namen", "farbschemen",
           "ist_eigen", "laden", "laden_neu", "loeschen", "namen", "pruefe_name", "schriftpaare", "ueberschrift_farbe", "vorlage"]
