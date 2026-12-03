"""Anbindung der Oberfläche an ``core.dokument.kopf_fusszeilen.seitenzahl`` über ``framework.anbindung.seitenzahl``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import muster_aus_seitenzahl, positionen as _fw_positionen, trenner_aus_seitenzahl, vorgaben as _fw_vorgaben
from writer.werte import eigene_kopie


@cache
def muster():
    return eigene_kopie(muster_aus_seitenzahl())


@cache
def positionen():
    return eigene_kopie(_fw_positionen())


@cache
def trenner():
    return eigene_kopie(trenner_aus_seitenzahl())


@cache
def vorgaben():
    return eigene_kopie(_fw_vorgaben())
