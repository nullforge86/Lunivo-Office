"""Der Anschluss des Andockens an das Programm: Daten und die gemerkte Wahl „angeheftet“."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.skalierung import lade


def daten() -> dict:
    return lade("seitenleiste")


def gemerkt_angeheftet(fenster) -> bool:
    return fenster.settings.get_bool(daten()["einstellung_angeheftet"], True)


def angeheftet_merken(fenster, an: bool) -> None:
    fenster.settings.set(daten()["einstellung_angeheftet"], an)
