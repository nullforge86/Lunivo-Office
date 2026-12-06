"""Text- und Objektformatierung.

Tür des Pakets ``vcl.oberflaeche.widgets.dialoge.formatierung``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .absatz_dialog import ABSATZ, AbsatzDialog, werte_an_marke, werte_von
from .auto_felder_mixin import AutoFelderMixin
from .effekte_drei_mixin import NurDreiEffekteMixin
from .objekt_format_panel import WEICH_STUFEN, ObjektFormatPanel
from .objektformat_panel_hilfen import TextPanel
from .rahmen_schattierung_dialog import RahmenSchattierungDialog
from .ruby_dialog import RubyDialog
from .schreibweise_dialog import SchreibweiseDialog
from .schriftart_dialog import SchriftartDialog
from .text_format import TEXTFORMAT_ZEICHEN, TextFormatLeiste, aus_zeichen, groesse_feld, schrift_feld, zeichne_absaetze, zu_zeichen
from .text_fuellarten_mixin import TextFuellartenMixin
from .texteffekt_dialog import TexteffektDialog
from .texteffekt_dialog_hilfen import Abschnitt
from .texteffekt_panel import TexteffektPanel
from .textfeld_abschnitt import TextfeldAbschnitt
from .umschlossen_dialog import UmschlosseneZeichenDialog

__all__ = ["ABSATZ", "AbsatzDialog", "Abschnitt", "AutoFelderMixin", "NurDreiEffekteMixin", "ObjektFormatPanel", "RahmenSchattierungDialog",
           "RubyDialog", "SchreibweiseDialog", "SchriftartDialog", "TEXTFORMAT_ZEICHEN", "TextFormatLeiste", "TextFuellartenMixin", "TextPanel",
           "TexteffektDialog", "TexteffektPanel", "TextfeldAbschnitt", "UmschlosseneZeichenDialog", "WEICH_STUFEN", "aus_zeichen", "groesse_feld", "schrift_feld",
           "werte_an_marke", "werte_von", "zeichne_absaetze", "zu_zeichen"]
