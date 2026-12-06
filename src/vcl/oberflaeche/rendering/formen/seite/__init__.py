"""Tür des Pakets ``vcl.oberflaeche.rendering.formen.seite``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .seitenrahmen import KUNST, abstaende_pt
from .sprechblasen import menue_rect, sprechblase_zeichnen, verbindung

__all__ = ["KUNST", "abstaende_pt", "menue_rect", "sprechblase_zeichnen", "verbindung"]
