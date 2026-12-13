"""Fenster des Reiters „Einfügen“. Tür des Pakets: Aufrufer außerhalb des Pakets importieren die hier genannten Namen von hier."""
from __future__ import annotations

from .baustein_dialog import BausteinDialog
from .bildschirmfoto import BereichWahl
from .datum_dialog import DatumKlappe
from .diagramm_daten_dialog import DiagrammDatenDialog
from .diagramm_fenster import DiagrammDialog
from .einfuegen_dialoge import DeckblattDialog, FormelDialog
from .einfuegen_fenster import AutoTextDialog, ZahlDialog
from .felder_dialog import FelderDialog
from .form_dialog import FormDialog
from .formular_dialog import FormFeldDialog
from .hyperlink_dialog import HyperlinkDialog
from .initiale_dialog import InitialeDialog
from .objekt_dialog import ObjektDialog
from .piktogramm_dialog import PiktogrammDialog
from .seitenzahl_dialog import SeitenzahlDialog
from .smart_art_dialog import SmartArtDialog
from .smartart_dialog_foto import SmartArtDialogFoto
from .sonderzeichen_dialog import SonderzeichenDialog
from .sonderzeichen_hilfen import SymbolDaten
from .trenner_dialog import TrennerDialog
from .unterschrift_dialog import UnterschriftDialog
from .unterschriftszeile_dialog import UnterschriftszeileDialog
from .wasserzeichen_fenster import WasserzeichenDialog
from .word_art_dialog import WordArtDialog

__all__ = ["AutoTextDialog", "BausteinDialog", "BereichWahl", "DatumKlappe", "DeckblattDialog", "DiagrammDatenDialog", "DiagrammDialog", "FelderDialog",
           "FormDialog", "FormFeldDialog", "FormelDialog", "HyperlinkDialog", "InitialeDialog", "ObjektDialog", "PiktogrammDialog", "SeitenzahlDialog", "SmartArtDialog",
           "SmartArtDialogFoto", "SonderzeichenDialog", "SymbolDaten", "TrennerDialog", "UnterschriftDialog", "UnterschriftszeileDialog", "WasserzeichenDialog", "WordArtDialog", "ZahlDialog"]
