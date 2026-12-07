"""Anbindung der Oberfläche an ``core.objekte.formen.linie_daten`` über ``framework.anbindung.linie_daten``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import alle_seiten as _fw_alle_seiten, linienbreiten as _fw_linienbreiten, objekt_striche as _fw_objekt_striche
from writer.werte import eigene_kopie


@cache
def alle_seiten():
    """Liefert alle seiten als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_alle_seiten())


@cache
def linienbreiten():
    """Liefert linienbreiten als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_linienbreiten())


@cache
def objekt_striche():
    """Liefert objekt striche als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_objekt_striche())
