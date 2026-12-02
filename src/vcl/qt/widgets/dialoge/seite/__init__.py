"""Tür des Pakets ``vcl.qt.widgets.dialoge.seite``: Seite einrichten, Kopf- und Fußzeile, Bild zuschneiden und Zoom. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .dokument_dialoge import BildZuschneidenDialog, HeaderFooterDialog, PageSetupDialog
from .zoom_dialog import ZoomDialog

__all__ = ["BildZuschneidenDialog", "HeaderFooterDialog", "PageSetupDialog", "ZoomDialog"]
