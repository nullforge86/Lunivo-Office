"""Muster der (mehrfachen) Zelldiagonalen: Linien als Anteile des Zellrechtecks.

Die Angabe im Zellformat ``rahmen_diagonal`` lautet „Farbe|Breite pt|Art“ und für Muster „Farbe|Breite pt|Art|Muster“."""
from __future__ import annotations

_OL, _UR = (0.0, 0.0), (1.0, 1.0)
_OM, _LM, _RM, _UM, _LU = (0.5, 0.0), (0.0, 0.5), (1.0, 0.5), (0.5, 1.0), (0.0, 0.75)

KEINE_DIAGONALE = "d0"
EINE_DIAGONALE = "d1"
MUSTER: dict[str, tuple] = {
    KEINE_DIAGONALE: (),
    EINE_DIAGONALE: ((_OL, _UR),),
    "d2": ((_OM, _UR), (_LM, _UR)),
    "d3": ((_OL, _RM), (_OL, _UM)),
    "d4": ((_OL, _UR), (_OL, _UM)),
    "d5": ((_OL, _UR), (_OL, _RM)),
    "d6": ((_OM, _UR), (_LM, _UR), (_LU, _UM)),
    "d7": ((_OM, _UR), (_OM, _RM), (_LM, _UR)),
    "d8": ((_OL, _RM), (_OL, _UR), (_OL, _UM)),
}


def angabe(farbe: str, breite_pt: float, art: str, muster: str) -> str | None:
    """Zellangabe zu einem Muster; ``None`` für „ohne Diagonale“."""
    if not MUSTER.get(muster):
        return None
    basis = f"{farbe}|{breite_pt:g}|{art}"
    return basis if muster == EINE_DIAGONALE else f"{basis}|{muster}"


def strecken(text: str) -> tuple:
    """Die Linien (als Anteile) zu einer Zellangabe; ohne bekanntes Muster die eine Diagonale."""
    teile = text.split("|")
    muster = teile[3] if len(teile) > 3 and teile[3] in MUSTER else EINE_DIAGONALE
    return MUSTER[muster]
