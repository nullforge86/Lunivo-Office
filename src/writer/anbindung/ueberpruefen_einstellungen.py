"""Anbindung der Oberfläche an ``framework.befehle.ueberpruefen.einstellungen``: Funktionen mit derselben Signatur, Werte als unveränderliche Kopie."""
from __future__ import annotations

import framework.befehle.ueberpruefen as _fw
from framework.schnittstellen.programm import Einstellungen
from writer.werte import unveraenderlich


def ballon_werte():
    """Liefert ballon werte als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(_fw.BALLON_WERTE)


def ballons(e: Einstellungen) -> str:
    """Reicht ``ballons`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.ballons(e)


def ballons_setzen(e: Einstellungen, wert: str) -> None:
    """Reicht ``ballons_setzen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.ballons_setzen(e, wert)
