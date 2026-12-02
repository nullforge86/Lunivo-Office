"""Tür des Pakets ``core.korrektur.grammatik``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .satzbau import pruefe_kongruenz, pruefe_satzbau, pruefe_satzende
from .zusammenschreibung import ist_zusammensetzung, pruefe_zusammengeschrieben, trenne_zusammen, verwechslungen

__all__ = ["ist_zusammensetzung", "pruefe_kongruenz", "pruefe_satzbau", "pruefe_satzende", "pruefe_zusammengeschrieben", "trenne_zusammen", "verwechslungen"]
