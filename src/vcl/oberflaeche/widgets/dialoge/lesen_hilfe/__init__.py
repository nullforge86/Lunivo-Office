"""Tür des Pakets ``vcl.oberflaeche.widgets.dialoge.lesen_hilfe``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .hilfe_dialoge import (HilfeFenster, erweiterungen, erweiterungen_inhalt, handbuch, handbuch_ansicht, handbuch_inhalt, tastenkuerzel,
    tastenkuerzel_inhalt, ueber, ueber_inhalt)
from .lesehilfe_dialog import LesehilfeDialog, PAPIERTOENE
from .silben_dialog import SilbenDialog
from .welche_hilfe import HilfeWannDialog

__all__ = ["HilfeFenster", "HilfeWannDialog", "LesehilfeDialog", "PAPIERTOENE", "SilbenDialog", "erweiterungen", "erweiterungen_inhalt", "handbuch",
           "handbuch_ansicht", "handbuch_inhalt", "tastenkuerzel", "tastenkuerzel_inhalt", "ueber", "ueber_inhalt"]
