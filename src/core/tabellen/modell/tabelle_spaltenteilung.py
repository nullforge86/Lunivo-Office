"""Tabelle nach Spalten teilen: die Spalten ab einer Grenze bilden eine neue Tabelle darunter."""
from __future__ import annotations

import copy

from core.bearbeitung.protokoll import BearbeitungsFehler
from core.dokument import Absatz, Tabelle


def spaltengrenze_frei(tabelle, ab_spalte: int) -> bool:
    """Ob links von ``ab_spalte`` geteilt werden kann: keine verbundene Zelle reicht über die Grenze."""
    if not 0 < ab_spalte < tabelle.spalten:
        return False
    for zeile in tabelle.zellen:
        for s, zelle in enumerate(zeile):
            if zelle.verdeckt_von is None and s < ab_spalte < s + zelle.spaltenspanne:
                return False
    return True


def tabelle_spalten_teilen(sitzung, tabellen_id: int, ab_spalte: int) -> None:
    """Die Spalten ab ``ab_spalte`` wandern in eine neue Tabelle darunter (ein Schritt)."""
    with sitzung.gruppe("Tabelle nach Spalten teilen"):
        tab = sitzung._tabelle(tabellen_id)
        if not spaltengrenze_frei(tab, ab_spalte):
            raise BearbeitungsFehler("An dieser Stelle lässt sich die Tabelle nicht nach Spalten teilen")
        _bes, bloecke, i, _t = sitzung.dokument.finde(tab.id)
        rechts = copy.deepcopy([zeile[ab_spalte:] for zeile in tab.zellen])
        for zeile in rechts:                                    # verdeckte Zellen verweisen auf Spalten relativ zur neuen Tabelle
            for zelle in zeile:
                if zelle.verdeckt_von is not None:
                    zelle.verdeckt_von = (zelle.verdeckt_von[0], zelle.verdeckt_von[1] - ab_spalte)
        format = {k: v for k, v in tab.format.items() if k not in ("breite", "breite_art", "frei_x", "frei_y")}
        neu = Tabelle(sitzung._id(), rechts, list(tab.spaltenbreiten[ab_spalte:]), list(tab.zeilenhoehen), format)
        sitzung._neue_ids([neu])
        for s in range(tab.spalten - 1, ab_spalte - 1, -1):
            sitzung.spalten_loeschen(tab.id, s)
        sitzung._liste(bloecke, i + 1, 0, [Absatz(sitzung._id()), neu])
        sitzung._beruehrt(neu.id)
