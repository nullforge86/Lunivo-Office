"""Anbindung der Oberfläche an ``core.dokument.dokument`` über ``framework.anbindung.dokument``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import aufzaehlungen as _fw_aufzaehlungen, listen_ebenen as _fw_listen_ebenen
from writer.werte import eigene_kopie


@cache
def aufzaehlungen():
    """Liefert aufzaehlungen als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_aufzaehlungen())


@cache
def listen_ebenen():
    """Liefert listen ebenen als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_listen_ebenen())
