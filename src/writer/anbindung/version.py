"""Anbindung der Oberfläche an ``framework.schnittstellen.programm.version``: Funktionen mit derselben Signatur, Werte als unveränderliche Kopie."""
from __future__ import annotations

import framework.schnittstellen.programm as _fw


def version():
    return _fw.programmversion()
