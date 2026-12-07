"""Anbindung der Oberfläche an ``framework.befehle.ansicht.einstellungen``: Funktionen mit derselben Signatur, Werte als unveränderliche Kopie."""
from __future__ import annotations

import framework.befehle.ansicht as _fw
from framework.schnittstellen.programm import Einstellungen


def oberflaeche_zuruecksetzen(e: Einstellungen) -> None:
    """Register, Schnellzugriff, ausgetauschte Symbole und Oberflächenart auf die Vorgabe zurücksetzen."""
    return _fw.oberflaeche_zuruecksetzen(e)


def symbolleisten_statt_register(e: Einstellungen) -> bool:
    """Reicht ``symbolleisten_statt_register`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.symbolleisten_statt_register(e)


def thema(e: Einstellungen) -> str:
    """Reicht ``thema`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.thema(e)


def weich(e: Einstellungen) -> bool:
    """Reicht ``weich`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.weich(e)
