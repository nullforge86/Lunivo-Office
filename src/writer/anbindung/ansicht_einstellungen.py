"""Anbindung der Oberfläche an ``framework.befehle.ansicht.einstellungen``: Funktionen mit derselben Signatur, Werte als unveränderliche Kopie."""
from __future__ import annotations

import framework.befehle.ansicht as _fw
from framework.schnittstellen.programm import Einstellungen


def oberflaeche_zuruecksetzen(e: Einstellungen) -> None:
    """Register, Schnellzugriff und ausgetauschte Symbole auf die Vorgabe zurücksetzen."""
    return _fw.oberflaeche_zuruecksetzen(e)


def thema(e: Einstellungen) -> str:
    """Reicht ``thema`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.thema(e)


def weich(e: Einstellungen) -> bool:
    """Reicht ``weich`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.weich(e)
