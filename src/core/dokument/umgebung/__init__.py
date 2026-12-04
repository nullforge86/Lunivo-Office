"""Tür des Pakets ``core.dokument.umgebung``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .orte import orte_anmelden, ressourcen, schrift_ordner, vorlagen_dir

__all__ = ["orte_anmelden", "ressourcen", "schrift_ordner", "vorlagen_dir"]
