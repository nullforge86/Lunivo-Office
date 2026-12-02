"""Anbindung der Oberfläche an ``core.diagramme.daten.diagramm_zusatz`` über ``framework.anbindung.diagramm_zusatz``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from collections.abc import Mapping
from functools import cache

import framework.anbindung.diagramm_zusatz as _fw
from writer.werte import eigene_kopie


@cache
def elemente():
    return eigene_kopie(_fw.elemente())


@cache
def element_namen():
    return eigene_kopie(_fw.element_namen())


@cache
def legenden_lagen():
    return eigene_kopie(_fw.legenden_lagen())


@cache
def standard_elemente():
    return eigene_kopie(_fw.standard_elemente())


@cache
def element_menue():
    """Das Menü „Diagrammelement hinzufügen“: je Element (Schlüssel, Name, ((Schlüssel der Wahl, Name), …))."""
    return eigene_kopie(_fw.element_menue())


@cache
def element_schalter():
    """Elemente, deren Untermenü aus einzelnen Schaltern besteht."""
    return eigene_kopie(_fw.element_schalter())


def element_stand(d: Mapping, element: str):
    """Was für ``element`` gilt: bei Schalter-Elementen {Schlüssel: an}, sonst der Schlüssel der geltenden Wahl."""
    return eigene_kopie(_fw.element_stand(d, element))


def element_waehlen(d: Mapping, element: str, wahl: str) -> Mapping:
    """Die Daten des Diagramms, die eine Wahl im Menü ändert."""
    return eigene_kopie(_fw.element_waehlen(d, element, wahl))


def elemente_wirksam(d: Mapping) -> Mapping:
    """Alle neun Elemente mit ihrem Wert: Wahrheitswerte, bei ``legende`` die Lage (``oben`` … ``rechts``) oder ``aus``."""
    return eigene_kopie(_fw.elemente_wirksam(d))
