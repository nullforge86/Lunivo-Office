"""Einstellungen der Funktion „Ansicht“: Schlüssel, Vorgaben, Lesen und Ändern (Lineal, versteckter Text, Thema)."""
from __future__ import annotations

from framework.schnittstellen.programm import Einstellungen

LINEAL = "ansicht/lineal"
LINEAL_HOCH = "ansicht/lineal_hoch"
VERSTECKT_ZEIGEN = "ui/versteckt_zeigen"
THEMA = "theme"
WEICH = "ui/weich"
AUGENSCHUTZ = "ansicht/augenschutz"

VORGABEN = {LINEAL: False, LINEAL_HOCH: False, VERSTECKT_ZEIGEN: False, THEMA: "system", WEICH: False, AUGENSCHUTZ: False}


def augenschutz_an(e: Einstellungen) -> bool:
    """Augenschutzmodus: das Blatt wird in sanftem Grün angezeigt (reine Anzeige, das Dokument bleibt unverändert)."""
    return e.get_bool(AUGENSCHUTZ, VORGABEN[AUGENSCHUTZ])


def augenschutz_umschalten(e: Einstellungen) -> None:
    """Augenschutz ein- oder ausschalten."""
    e.set(AUGENSCHUTZ, not augenschutz_an(e))


def lineal_zeigen(e: Einstellungen) -> bool:
    """Wahr, wenn das Lineal angezeigt wird."""
    return e.get_bool(LINEAL, VORGABEN[LINEAL])


def lineal_umschalten(e: Einstellungen) -> None:
    """Lineal ein- oder ausblenden."""
    e.set(LINEAL, not lineal_zeigen(e))


def lineal_hoch_zeigen(e: Einstellungen) -> bool:
    """Wahr, wenn das senkrechte Lineal angezeigt wird."""
    return e.get_bool(LINEAL_HOCH, VORGABEN[LINEAL_HOCH])


def lineal_hoch_umschalten(e: Einstellungen) -> None:
    """Senkrechtes Lineal ein- oder ausblenden."""
    e.set(LINEAL_HOCH, not lineal_hoch_zeigen(e))


def verstecktes_zeigen(e: Einstellungen) -> bool:
    """Wahr, wenn versteckter Text angezeigt wird."""
    return e.get_bool(VERSTECKT_ZEIGEN, VORGABEN[VERSTECKT_ZEIGEN])


def verstecktes_umschalten(e: Einstellungen) -> None:
    """Versteckten Text ein- oder ausblenden."""
    e.set(VERSTECKT_ZEIGEN, not verstecktes_zeigen(e))


OBERFLAECHE_SCHLUESSEL = ("ui/register_plan", "ui/schnellzugriff", "ui/symbol_tausch")


def oberflaeche_zuruecksetzen(e: Einstellungen) -> None:
    """Register, Schnellzugriff und ausgetauschte Symbole auf die Vorgabe zurücksetzen."""
    for schluessel in OBERFLAECHE_SCHLUESSEL:
        e.remove(schluessel)


def thema(e: Einstellungen) -> str:
    """Name des gewählten Farbthemas."""
    return e.get(THEMA, VORGABEN[THEMA])


def weich(e: Einstellungen) -> bool:
    """Wahr, wenn die weiche Darstellung eingeschaltet ist."""
    return e.get_bool(WEICH, VORGABEN[WEICH])
