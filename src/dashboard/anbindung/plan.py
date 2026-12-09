"""Anschluss an Daten und Framework: ``daten/dashboard.json``, Dokumenteinträge, Dokumentangaben."""
from __future__ import annotations

import json
import os

from dashboard.funktionen import art_von
from dashboard.werte import Angaben, Dokumenteintrag, Reiter
from framework.befehle.ansicht import dokumentangaben
from system import pfade


def daten() -> dict:
    """Inhalt von ``daten/dashboard.json``."""
    with open(os.path.join(pfade.RESSOURCEN, "daten", "dashboard.json"), encoding="utf-8") as datei:
        return json.load(datei)


def reiterplan() -> tuple[Reiter, ...]:
    """Die Filter in ihrer Reihenfolge."""
    return tuple(Reiter(r["art"], r["text"], tuple(r["endungen"])) for r in daten()["reiter"])


def eintraege(dateien: tuple[str, ...], favoriten: tuple[str, ...] = ()) -> tuple[Dokumenteintrag, ...]:
    """Zu jedem Pfad Name, Ordnername, Art, Änderungszeit, Größe und Favorit; Favoriten außerhalb von ``dateien`` kommen hinten dazu."""
    reiter = reiterplan()
    ergebnis = []
    for pfad in dict.fromkeys((*dateien, *favoriten)):
        try:
            stand = os.stat(pfad)
            geaendert, anzahl = stand.st_mtime, stand.st_size
        except OSError:
            geaendert, anzahl = None, None
        ergebnis.append(Dokumenteintrag(pfad, os.path.basename(pfad), os.path.basename(os.path.dirname(pfad)), art_von(pfad, reiter),
                                        geaendert, anzahl, pfad in favoriten))
    return tuple(ergebnis)


def angaben(pfad: str, vorschau_breite_px: int) -> Angaben:
    """Seitenzahl, Erstellungsdatum und Bild der ersten Seite."""
    a = dokumentangaben(pfad, vorschau_breite_px)
    bild = a.vorschau
    if bild is None:
        return Angaben(a.seiten, a.erstellt, 0, 0, b"")
    breite, hoehe, roh = bild
    return Angaben(a.seiten, a.erstellt, breite, hoehe, roh)
