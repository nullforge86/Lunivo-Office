"""Die Aktionen des Fensters „Unterschrift“, unter den Namen, die die Knöpfe in ``unterschrift.json`` nennen."""
from __future__ import annotations

from collections.abc import Callable
from functools import partial

from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.bausteine.symbole import BILD_FILTER
from vcl.oberflaeche.widgets.dialoge.dokument import datei_waehlen
from vcl.oberflaeche.widgets.dialoge.einfuegen.unterschrift_zustaende import bild_setzen


def aktionen(d) -> dict[str, Callable]:
    """Zuordnung der Knöpfe zu ihren Aktionen."""
    return {"bild_waehlen": partial(_bild_waehlen, d), "leeren": partial(_leeren, d)}


def _bild_waehlen(d) -> None:
    """Bilddatei wählen und als Unterschrift zeigen."""
    gewaehlt = datei_waehlen(d, _t("unterschrift.bild_fenster"), d.ordner, BILD_FILTER)
    if gewaehlt:
        bild_setzen(d, gewaehlt[0])


def _leeren(d) -> None:
    """Die Zeichnung löschen."""
    d.teile["flaeche"].leeren()
