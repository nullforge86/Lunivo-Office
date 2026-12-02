"""Tür des Pakets ``framework.dokumentverwaltung.dokumente``: der ``DocumentManager`` – Öffnen, Speichern und Sichern der Dokumente über Sitzung und Datei-Einstellungen. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .dokumentverwaltung import DocumentManager

__all__ = ["DocumentManager"]
