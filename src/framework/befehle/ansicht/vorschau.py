"""Vorschau im Dokumentfenster: abgeleitete Fassungen eines Dokuments als Nebendokument. Die Oberfläche bekommt nur die Kennung."""
from __future__ import annotations

import copy

from framework.sitzungen import sitzung as _steuerung


def vorschau_kopie(kennung: int) -> int:
    """Eine unabhängige Kopie des Dokuments als Nebendokument; → dessen Kennung."""
    return _steuerung._neben(copy.deepcopy(_steuerung._sitzungen[kennung].sitzung.dokument))


def vorschau_schliessen(kennung: int) -> None:
    """Das Nebendokument einer Vorschau wieder freigeben."""
    _steuerung.neben_schliessen(kennung)
