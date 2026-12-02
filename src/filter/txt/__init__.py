"""Tür des Pakets ``filter.txt``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .txt_modell import dokument_als_text, dokument_laden

__all__ = ["dokument_als_text", "dokument_laden"]
