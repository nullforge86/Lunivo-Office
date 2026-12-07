"""Anbindung der Oberfläche an ``framework.befehle.datei.einstellungen``: Funktionen mit derselben Signatur, Werte als unveränderliche Kopie."""
from __future__ import annotations

import framework.befehle.datei as _fw
from framework.schnittstellen.programm import Einstellungen


def letztes_dokument_oeffnen(e: Einstellungen) -> bool:
    """Reicht ``letztes_dokument_oeffnen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.letztes_dokument_oeffnen(e)
