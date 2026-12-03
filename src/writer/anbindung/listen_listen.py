"""Anbindung der Oberfläche an ``core.listen.listen`` über ``framework.anbindung.listen_listen``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import platzhalter_aus_listen_listen, zeichen_der_aufzaehlung as _fw_zeichen_der_aufzaehlung
from writer.werte import eigene_kopie


@cache
def platzhalter():
    return eigene_kopie(platzhalter_aus_listen_listen())


@cache
def zeichen_der_aufzaehlung():
    return eigene_kopie(_fw_zeichen_der_aufzaehlung())
