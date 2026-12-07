"""Anbindung der Oberfläche an ``core.suche.textsuche.suche`` über ``framework.anbindung.suche``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import spezial as _fw_spezial, spezial_ersetzen as _fw_spezial_ersetzen
from writer.werte import eigene_kopie


@cache
def spezial():
    """Liefert spezial als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_spezial())


@cache
def spezial_ersetzen():
    """Liefert spezial ersetzen als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_spezial_ersetzen())
