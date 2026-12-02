"""Tür des Pakets ``core.formatvorlagen.katalog``: der Katalog der Formatvorlagen mit ihren wirksamen Formatwerten. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .katalog import katalog_zu_vorlage, vorlage_abgleichen, vorlage_anwenden, vorlage_zu_katalog, werte_aus_auswahl

__all__ = ["katalog_zu_vorlage", "vorlage_abgleichen", "vorlage_anwenden", "vorlage_zu_katalog", "werte_aus_auswahl"]
