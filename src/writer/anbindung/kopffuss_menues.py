"""Anbindung der Oberfläche an die Klappen der Kopf- und Fußzeile (``framework.befehle.kopffuss``): Menüdaten und Tabstoppmarken."""
from __future__ import annotations

import framework.befehle.kopffuss as _fw
from framework.befehle.kopffuss import MenueEintrag as MenueEintrag


def bild() -> tuple[MenueEintrag, ...]:
    return _fw.bild()


def zone(zone_name: str) -> tuple[MenueEintrag, ...]:
    return _fw.zone(zone_name)


def marken_muster() -> str:
    return _fw.marken_muster()


def fuellzeichen(fuellung: str) -> str:
    return _fw.fuellzeichen(fuellung)
