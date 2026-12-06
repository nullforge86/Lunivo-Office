"""Tür des Pakets ``vcl.oberflaeche.eingabe.pruefung``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .barrierefreiheit import pruefe
from .korrektur_dienst import Schreibassistent

__all__ = ["pruefe", "Schreibassistent"]
