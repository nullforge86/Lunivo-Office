"""Tür des Pakets ``vcl.oberflaeche.widgets.dialoge.seite``: Seite einrichten, Kopf- und Fußzeile, Bild zuschneiden und Zoom. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .dokument_dialoge import BildZuschneidenDialog, HeaderFooterDialog, PageSetupDialog
from .zoom_dialog import ZoomDialog
from .kopffuss_optionen_dialog import optionen_fragen
from .kopffuss_tabstopp_dialog import tabstopp_fragen

__all__ = ["BildZuschneidenDialog", "HeaderFooterDialog", "PageSetupDialog", "ZoomDialog", "optionen_fragen", "tabstopp_fragen"]
