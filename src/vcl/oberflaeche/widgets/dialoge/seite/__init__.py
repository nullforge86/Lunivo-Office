"""Tür des Pakets ``vcl.oberflaeche.widgets.dialoge.seite``: Seite einrichten, Genko-Einstellung, Textrichtung, Zeilennummer-Optionen, Kopf- und Fußzeile, Bild zuschneiden und Zoom. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .dokument_dialoge import BildZuschneidenDialog, HeaderFooterDialog
from .seite_einrichten_dialog import SeiteEinrichtenDialog
from .zoom_dialog import ZoomDialog
from .genko_dialog import GenkoDialog
from .textrichtung_dialog import TextrichtungDialog
from .zeilennummern_dialog import ZeilennummernDialog
from .kopffuss_optionen_dialog import optionen_fragen
from .kopffuss_tabstopp_dialog import tabstopp_fragen

__all__ = ["BildZuschneidenDialog", "GenkoDialog", "HeaderFooterDialog", "SeiteEinrichtenDialog", "TextrichtungDialog", "ZeilennummernDialog", "ZoomDialog", "optionen_fragen", "tabstopp_fragen"]
