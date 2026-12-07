"""Anbindung an ``core.diagramme.daten.diagramm_zusatz``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie."""
from __future__ import annotations

from collections.abc import Mapping
from functools import cache

import core.diagramme.daten as _k
from framework.schnittstellen.datentypen import fest


@cache
def elemente() -> tuple[str, ...]:
    """Zusatzelemente eines Diagramms."""
    return fest(_k.ELEMENTE)


@cache
def element_namen() -> Mapping[str, str]:
    """Anzeigenamen der Zusatzelemente."""
    return fest(_k.ELEMENT_NAMEN)


@cache
def legenden_lagen() -> tuple[str, str, str, str]:
    """Mögliche Lagen der Legende."""
    return fest(_k.LEGENDEN_LAGEN)


@cache
def standard_elemente() -> Mapping[str, bool]:
    """Standardmäßig eingeschaltete Elemente."""
    return fest(_k.STANDARD_ELEMENTE)


@cache
def element_menue() -> tuple[tuple[str, str, tuple[tuple[str, str], ...]], ...]:
    """Das Menü „Diagrammelement hinzufügen“: je Element (Schlüssel, Name, ((Schlüssel der Wahl, Name), …))."""
    return fest(_k.ELEMENT_MENUE)


@cache
def element_schalter() -> tuple[str, ...]:
    """Elemente, deren Untermenü aus einzelnen Schaltern besteht."""
    return fest(_k.ELEMENT_SCHALTER)


def element_stand(d: Mapping, element: str) -> Mapping[str, bool] | str:
    """Was für ``element`` gilt: bei Schalter-Elementen {Schlüssel: an}, sonst der Schlüssel der geltenden Wahl."""
    return fest(_k.element_stand(dict(d), element))


def element_waehlen(d: Mapping, element: str, wahl: str) -> Mapping:
    """Die Daten des Diagramms, die eine Wahl im Menü ändert."""
    return fest(_k.element_waehlen(dict(d), element, wahl))


def elemente_aufgeloest(el: Mapping, waagrecht: bool) -> Mapping:
    """Die Varianten der Elemente mit ihren Vorgaben: jede Achse, jeder Achsentitel und jedes Gitter einzeln, dazu Arten und Lagen."""
    return fest(_k.elemente_aufgeloest(dict(el), waagrecht))


def elemente_wirksam(d: Mapping) -> Mapping:
    """Alle neun Elemente mit ihrem Wert: Wahrheitswerte, bei ``legende`` die Lage (``oben`` … ``rechts``) oder ``aus``."""
    return fest(_k.elemente_wirksam(d))
