"""Schriften und Texte der Oberfläche.

Tür des Pakets: Aufrufer außerhalb importieren die hier genannten Namen von hier."""
from __future__ import annotations

from .beschriftung import md_escape, md_label, text_label
from .schriftarten import GENERISCH_MONOSPACE, SANS, SERIF
from .texte import auffrischen, hinweis_label, hinweis_stil, kleintext_label, marke_faerben, trennlinie

__all__ = ["GENERISCH_MONOSPACE", "SANS", "SERIF", "auffrischen", "hinweis_label", "hinweis_stil", "kleintext_label", "marke_faerben", "md_escape", "md_label",
           "text_label", "trennlinie"]
