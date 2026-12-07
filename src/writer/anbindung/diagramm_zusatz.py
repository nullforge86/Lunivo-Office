"""Anbindung der Oberfläche an ``core.diagramme.daten.diagramm_zusatz`` über ``framework.anbindung.diagramm_zusatz``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from collections.abc import Mapping
from functools import cache

from framework.anbindung import (elemente as _fw_elemente, element_namen as _fw_element_namen, legenden_lagen as _fw_legenden_lagen,
    standard_elemente as _fw_standard_elemente, element_menue as _fw_element_menue, element_schalter as _fw_element_schalter,
    element_stand as _fw_element_stand, element_waehlen as _fw_element_waehlen, elemente_wirksam as _fw_elemente_wirksam)
from writer.werte import eigene_kopie


@cache
def elemente():
    """Liefert elemente als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_elemente())


@cache
def element_namen():
    """Liefert element namen als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_element_namen())


@cache
def legenden_lagen():
    """Liefert legenden lagen als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_legenden_lagen())


@cache
def standard_elemente():
    """Liefert standard elemente als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_standard_elemente())


@cache
def element_menue():
    """Das Menü „Diagrammelement hinzufügen“: je Element (Schlüssel, Name, ((Schlüssel der Wahl, Name), …))."""
    return eigene_kopie(_fw_element_menue())


@cache
def element_schalter():
    """Elemente, deren Untermenü aus einzelnen Schaltern besteht."""
    return eigene_kopie(_fw_element_schalter())


def element_stand(d: Mapping, element: str):
    """Was für ``element`` gilt: bei Schalter-Elementen {Schlüssel: an}, sonst der Schlüssel der geltenden Wahl."""
    return eigene_kopie(_fw_element_stand(d, element))


def element_waehlen(d: Mapping, element: str, wahl: str) -> Mapping:
    """Die Daten des Diagramms, die eine Wahl im Menü ändert."""
    return eigene_kopie(_fw_element_waehlen(d, element, wahl))


def elemente_wirksam(d: Mapping) -> Mapping:
    """Alle neun Elemente mit ihrem Wert: Wahrheitswerte, bei ``legende`` die Lage (``oben`` … ``rechts``) oder ``aus``."""
    return eigene_kopie(_fw_elemente_wirksam(d))
