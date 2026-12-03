"""Anbindung der Oberfläche an ``core.layout.drucklayout.ausgabe.diagramm.diagrammtypen`` über ``framework.anbindung.diagrammtypen``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from functools import cache

from framework.anbindung import (art as _fw_art, hat_linien as _fw_hat_linien, ist_kreis as _fw_ist_kreis, alt as _fw_alt,
    beispiel_kategorien as _fw_beispiel_kategorien, beispiel_reihen as _fw_beispiel_reihen, farben as _fw_farben,
    kombi_typen as _fw_kombi_typen, namen as _fw_namen, typen_aus_diagrammtypen, vorlagen_aus_diagrammtypen, beispiel as _fw_beispiel,
    kombi_vorgabe as _fw_kombi_vorgabe)
from writer.werte import eigene_kopie


@cache
def alt():
    return eigene_kopie(_fw_alt())


@cache
def beispiel_kategorien():
    return eigene_kopie(_fw_beispiel_kategorien())


@cache
def beispiel_reihen():
    return eigene_kopie(_fw_beispiel_reihen())


@cache
def farben():
    return eigene_kopie(_fw_farben())


@cache
def kombi_typen():
    return eigene_kopie(_fw_kombi_typen())


@cache
def namen():
    return eigene_kopie(_fw_namen())


@cache
def typen():
    return eigene_kopie(typen_aus_diagrammtypen())


@cache
def vorlagen():
    return eigene_kopie(vorlagen_aus_diagrammtypen())


def art(daten: dict) -> str:
    """Der Untertyp des Diagramms (feste Vorlagen und alte Namen aufgelöst)."""
    return _fw_art(daten)


def beispiel(untertyp: str) -> tuple[str, list[str], dict[str, list[float]]]:
    """Beispieldaten für die Vorschau nach Art des Untertyps: (Titel, Rubriken, Reihen)."""
    return eigene_kopie(_fw_beispiel(untertyp))


def hat_linien(u: str) -> bool:
    """Arten mit Linienreihen (Pfeile, Linienformat)."""
    return _fw_hat_linien(u)


def ist_kreis(u: str) -> bool:
    """Alle Kreisarten (Kreis, 3D-Kreis, Kreis/Balken von Kreis, Ring)."""
    return _fw_ist_kreis(u)


def kombi_vorgabe(untertyp: str, anzahl: int) -> list[tuple[str, bool]]:
    """Belegung der Kombinationstabelle für eine fertige Kombination (die letzte Reihe ist Linie bzw. Säule)."""
    return eigene_kopie(_fw_kombi_vorgabe(untertyp, anzahl))
