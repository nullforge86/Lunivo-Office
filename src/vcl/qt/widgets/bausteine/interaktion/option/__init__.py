"""Baustein Optionsfeld: ``option(form, text, …)`` – Form, Inhalt und Verhalten liegen in getrennten Dateien.

Tür des Pakets: Aufrufer außerhalb importieren die hier genannten Namen von hier."""
from __future__ import annotations

from .option import option as option_option

__all__ = ["option_option"]
