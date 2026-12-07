"""Anbindung der Oberfläche an ``core.korrektur.rechtschreibung.pruefung`` über ``framework.anbindung.pruefung``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import pruefer_namen as _fw_pruefer_namen
from writer.werte import eigene_kopie


@cache
def pruefer_namen():
    """Liefert pruefer namen als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_pruefer_namen())
