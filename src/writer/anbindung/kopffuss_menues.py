"""Anbindung der Oberfläche an die Klappen der Kopf- und Fußzeile (``framework.befehle.kopffuss``): Menüdaten und Tabstoppmarken."""
from __future__ import annotations

import framework.befehle.kopffuss as _fw
from framework.befehle.kopffuss import MenueEintrag as MenueEintrag


def bild() -> tuple[MenueEintrag, ...]:
    """Reicht ``bild`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.bild()


def zone(zone_name: str) -> tuple[MenueEintrag, ...]:
    """Reicht ``zone`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.zone(zone_name)


def marken_muster() -> str:
    """Reicht ``marken_muster`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.marken_muster()


def fuellzeichen(fuellung: str) -> str:
    """Reicht ``fuellzeichen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.fuellzeichen(fuellung)
