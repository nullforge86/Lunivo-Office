"""Tür des Pakets ``vcl.oberflaeche.widgets.dialoge.bild``: Bildgröße, eigene Zeichnung und Symbol tauschen. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .bild_groesse_dialog import BildGroesseDialog
from .eigene_zeichnung_dialog import EigeneZeichnungDialog
from .symbol_tauschen_dialog import SymbolTauschenDialog

__all__ = ["BildGroesseDialog", "EigeneZeichnungDialog", "SymbolTauschenDialog"]
