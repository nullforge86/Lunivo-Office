"""Tür des Pakets ``core.korrektur.silbentrennung``: öffentliche Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .silben_de import silben
from .trennung import trenner_fuer

__all__ = ["silben", "trenner_fuer"]
