"""Anbindung der Oberfläche an ``core.verzeichnisse.inhaltsverzeichnis.verzeichnis`` über ``framework.anbindung.verzeichnis``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import toc_vorgabe as _fw_toc_vorgabe
from writer.werte import eigene_kopie


@cache
def toc_vorgabe():
    """Liefert toc vorgabe als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_toc_vorgabe())
