"""Anbindung der Oberfläche an ``core.listen.aufzaehlungen.listen`` über ``framework.anbindung.listen``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from collections.abc import Mapping
from functools import cache

from framework.anbindung import (nummerierungen as _fw_nummerierungen, stile_aus_listen, liste as _fw_liste, marke as _fw_marke, zeichen_filtern as _fw_zeichen_filtern)
from writer.werte import eigene_kopie


@cache
def nummerierungen():
    """Liefert nummerierungen als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_nummerierungen())


@cache
def stile():
    """Liefert stile als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(stile_aus_listen())


def liste(stil: str, praefix: str = '', suffix: str = '.', start: int = 1, zeichen: Mapping | None = None, pos: Mapping | None = None) -> Mapping:
    """``pos``: eigene Position der Nummer (``ausr``, ``ausr_art``, ``tab``, ``einzug`` in mm) — dann zeichnet Lunivo die Nummer selbst."""
    return eigene_kopie(_fw_liste(stil, praefix, suffix, start, zeichen, pos))


def marke(spec: Mapping) -> str | None:
    """Zeichenfolge für ``liste_zeichner`` (Vorschaubild) dieser Liste."""
    return eigene_kopie(_fw_marke(spec))


def zeichen_filtern(w: Mapping | None) -> Mapping:
    """Aus den Werten eines Schriftart-Fensters nur das, was für Nummern gilt und gesetzt ist."""
    return eigene_kopie(_fw_zeichen_filtern(w))
