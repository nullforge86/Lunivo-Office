"""Tür des Pakets ``vcl.oberflaeche.rendering.formen.einfuegen``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .form_einfuegen import TEXTFELD_VERTIKAL, form_bild
from .zeichenbereich import zeichenbereich_einfuegen

__all__ = ["TEXTFELD_VERTIKAL", "form_bild", "zeichenbereich_einfuegen"]
