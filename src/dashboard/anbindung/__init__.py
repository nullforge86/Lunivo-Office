"""Tür des Pakets ``dashboard.anbindung``. Aufrufer außerhalb des Pakets importieren nur von hier.

Anschluss an das Framework: Abfragen und Befehlsaufrufe des Dashboards, als neutrale Werte für die Oberfläche."""
from __future__ import annotations

from .dokumente import alle_dokumente, dokument_vergessen, favorit_setzen
from .plan import angaben, daten, eintraege, reiterplan

__all__ = ["alle_dokumente", "angaben", "daten", "dokument_vergessen", "eintraege", "favorit_setzen", "reiterplan"]
