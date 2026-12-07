"""Die Aktionen des Andockens: lösen, andocken, zuklappen und das schwebende Fenster legen."""
from __future__ import annotations

from PySide6.QtCore import QPoint

from .griff import griff_beschriften
from .schwebefenster import Schwebefenster


def loesen(a, wo: QPoint | None = None) -> None:
    """``wo``: die Stelle auf dem Bildschirm, an der der Griff stehen soll; ohne Angabe ein Stück links von seinem Platz."""
    if a.schwebt:
        return
    if wo is None:
        wo = a.griff.mapToGlobal(a.griff.rect().center()) - QPoint(a.feld.width(), 0)
    a.fenster_schwebend = Schwebefenster(a.fenster, a.daten["fenster"], a.feld, a.rand, lambda: andocken(a))
    a.fenster_schwebend.show()
    versetzen(a, wo)
    griff_beschriften(a.griff, a.daten["griff"], True)


def andocken(a) -> None:
    """Schwebende Leiste wieder andocken."""
    schwebend = a.fenster_schwebend
    if schwebend is None:
        return
    a.fenster_schwebend = None
    schwebend.loslassen()
    sichtbar = not a.feld.isHidden()
    mitte = a.fenster.arbeit.layout()
    mitte.addWidget(a.feld)                  # beide standen als Letzte in der Arbeitszeile
    mitte.addWidget(a.rand)
    a.feld.setVisible(sichtbar)
    a.rand.show()
    schwebend.hide()
    schwebend.deleteLater()
    griff_beschriften(a.griff, a.daten["griff"], False)


def versetzen(a, wo: QPoint) -> None:
    """Das schwebende Fenster so legen, dass der Griff an der Stelle ``wo`` steht."""
    w = a.fenster_schwebend
    w.layout().activate()
    w.move(w.pos() + wo - a.griff.mapToGlobal(a.griff.rect().center()))


def losgelassen(a, wo: QPoint, gezogen: bool) -> None:
    """Ende des Ziehens behandeln."""
    if not a.schwebt:
        loesen(a, wo if gezogen else None)
    elif not gezogen or _am_rechten_rand(a, wo):
        andocken(a)


def zuklappen(a) -> None:
    """Angedockte Leiste zuklappen."""
    if not a.feld.isHidden():
        a.fenster.toggle_sidebar()


def _am_rechten_rand(a, wo: QPoint) -> bool:
    """Wahr, wenn über dem rechten Rand losgelassen."""
    ziel = a.fenster.arbeit
    rechts = ziel.mapToGlobal(ziel.rect().topRight())
    return abs(wo.x() - rechts.x()) <= a.rand.width() and rechts.y() <= wo.y() <= rechts.y() + ziel.height()
