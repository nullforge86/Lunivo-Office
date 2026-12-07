"""Der Anschluss des Auswahlbereichs an das Dokument: Objekte abfragen, ein- und ausblenden, markieren, Ebene wechseln."""
from __future__ import annotations

from PySide6.QtCore import Qt

from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t
from writer.funktionen import bearbeiten as _bearbeiten


def daten() -> dict:
    """Beschreibung des Auswahlbereichs."""
    return lade("auswahlbereich")


def objekte(ed, d: dict) -> list[tuple]:
    """[(Beschriftung, Ziel)] aller Objekte in Dokumentreihenfolge."""
    if ed is None:
        return []
    arten = {art: _t(stichwort) for art, stichwort in d["arten"].items()}
    return _bearbeiten.benannte_objekte(ed.kennung, arten, _t(d["art_sonst"]), _t(d["art_tabelle"]))


def versteckte(ed) -> tuple:
    """Ausgeblendete Objekte."""
    return _bearbeiten.versteckte_objekte(ed.kennung) if ed is not None else ()


def sichtbar_setzen(ed, ids: tuple[int, ...], sichtbar: bool) -> None:
    """Objekte ein- oder ausblenden."""
    ansicht = ed.ansicht
    if not sichtbar and ansicht.gewaehltes_objekt in ids:             # ein ausgeblendetes Objekt bleibt nicht markiert
        ansicht.gewaehltes_objekt = None
        ed.freiAuswahlGeaendert.emit()
    ansicht._befehl(lambda: _bearbeiten.aenderung_objekte_sichtbar(ed.kennung, ids, sichtbar))


def markieren(ed, eintrag) -> None:
    """Gewähltes Objekt im Dokument markieren."""
    ziel = eintrag.data(Qt.UserRole)
    if ziel[0] == "frei":
        if eintrag.checkState() != Qt.Checked:               # ausgeblendet: es gibt im Blatt nichts zu markieren
            return
        ed.ansicht.gewaehltes_objekt = ziel[1]
        ed.freiAuswahlGeaendert.emit()
        ed.ansicht.update()
    else:
        ed.bereich_waehlen(ziel[1], ziel[2])
    ed.marke_zeigen()
