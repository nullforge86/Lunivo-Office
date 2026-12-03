"""Paket."""
from __future__ import annotations

from .barrierefreiheit import pruefe
from .ki_dienst import KIDienst
from .korrektur_dienst import Schreibassistent

__all__ = ["KIDienst", "Schreibassistent", "pruefe"]
