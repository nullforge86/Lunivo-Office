"""Die Aktionen des Auswahlbereichs, unter den Namen, die die Knöpfe in den Daten nennen, und die Wirkung der Liste."""
from __future__ import annotations

from collections.abc import Callable
from functools import partial

from PySide6.QtCore import Qt

from .anschluss import markieren, sichtbar_setzen
from .zustaende import freie, fuellen


def aktionen(a) -> dict[str, Callable]:
    """Zuordnung der Knöpfe zu ihren Aktionen."""
    return {"vor": partial(_ebene, a, "vor"), "zurueck": partial(_ebene, a, "zurueck"),
            "alle_ein": partial(_alle, a, True), "alle_aus": partial(_alle, a, False)}


def haken_geaendert(a, eintrag) -> None:
    """Sichtbarkeit eines Objekts übernehmen."""
    ziel = eintrag.data(Qt.UserRole)
    if ziel[0] == "frei":
        sichtbar_setzen(a.ed, (ziel[1],), eintrag.checkState() == Qt.Checked)


def _alle(a, sichtbar: bool) -> None:
    """Alle Objekte zeigen oder ausblenden."""
    sichtbar_setzen(a.ed, freie(a), sichtbar)
    fuellen(a)


def _ebene(a, wohin: str) -> None:
    """Objekt in der Reihenfolge verschieben."""
    eintrag = a.teile["liste"].currentItem()
    if eintrag is not None:
        markieren(a.ed, eintrag)
        a.ed.objekt_ebene(wohin)
