"""Befehle und Abfragen der Funktion „Umschläge“: Formate, Lage der Anschriften und der Umschlag als erste Seite eines offenen Dokuments.
Die Fachlogik steht im Kern (``core.dokument.serienbrief``)."""
from __future__ import annotations

import dataclasses

from core.dokument import serienbrief as kern_serienbrief
from framework.befehle.ausfuehrung import ausfuehren
from framework.schnittstellen.datentypen import UmschlagAuftrag, UmschlagMasse


def umschlag_groessen() -> tuple[str, ...]:
    """Die Namen aller Umschlagformate."""
    return tuple(kern_serienbrief.UMSCHLAG_GROESSEN)


def umschlag_masse(auftrag: UmschlagAuftrag) -> UmschlagMasse:
    """Maße und Lage der Umschlagelemente berechnen."""
    lage = kern_serienbrief.umschlag_lage(kern_serienbrief.UmschlagAngaben(**dataclasses.asdict(auftrag)))
    return UmschlagMasse(**dataclasses.asdict(lage))


def umschlag_hinzufuegen(kennung: int, auftrag: UmschlagAuftrag) -> bool:
    """Stellt den Umschlag als erste Seite vor das Dokument ``kennung``. → ``False``, wenn es sich nicht ändern lässt."""
    angaben = kern_serienbrief.UmschlagAngaben(**dataclasses.asdict(auftrag))
    return ausfuehren(kennung, lambda s: kern_serienbrief.umschlag_voranstellen(s, angaben)) is not None
