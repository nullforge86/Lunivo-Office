"""Baustein Rahmen: ``rahmen(form, …)`` – Form, Inhalt und Verhalten liegen in getrennten Dateien.

Tür des Pakets: Aufrufer außerhalb importieren die hier genannten Namen von hier."""
from __future__ import annotations

from .rahmen import rahmen as rahmen_rahmen

__all__ = ["rahmen_rahmen"]
