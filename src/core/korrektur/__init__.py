"""Tür des Pakets ``core.korrektur``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .korrektur import ARTEN, FundFehler, ProofingIssue, QUELLEN, Verdraengt, bereinigen, zeige_leer

__all__ = ["ARTEN", "FundFehler", "ProofingIssue", "QUELLEN", "Verdraengt", "bereinigen", "zeige_leer"]
