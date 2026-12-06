"""Tür des Pakets ``core.bearbeitung.operationen``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .texteingabe import NICHT_ERSETZEN, alle_absaetze, tippformat_bei
from .formatbearbeitung import FormatTeil
from .abschnittsbearbeitung import AbschnittTeil, KOPF_FUSS
from .texteingabe import TextTeil
from .zusatzbearbeitung import ZusatzTeil
from .zwischenablage import ZwischenablageTeil
from .schutzbearbeitung import SchutzTeil

__all__ = ["NICHT_ERSETZEN", "alle_absaetze", "tippformat_bei", "FormatTeil", "AbschnittTeil", "KOPF_FUSS", "TextTeil", "ZusatzTeil",
           "ZwischenablageTeil", "SchutzTeil"]
