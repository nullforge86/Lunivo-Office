"""Vorlagenordner: der Ordner eigener Vorlagen (aus den Einstellungen oder der Vorgabe), bei Bedarf angelegt."""
from __future__ import annotations

import os

import core.formatvorlagen.seiten as vorlagen
from framework.schnittstellen.programm import Einstellungen


def vorlagen_ordner_pfad(e: Einstellungen) -> str:
    """Der Vorlagenordner laut Einstellungen (ohne ihn anzulegen)."""
    return vorlagen.vorlagenordner(e)


def vorlagen_ordner(e: Einstellungen) -> str:
    """Vorlagenordner; wird bei Bedarf angelegt."""
    ordner = vorlagen.vorlagenordner(e)
    os.makedirs(ordner, exist_ok=True)
    return ordner
