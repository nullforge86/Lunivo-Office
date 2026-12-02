"""Deckblätter: die Namen der Gestaltungen in der Reihenfolge der Galerie. Die Fachdaten liegen im Kern; die Oberfläche erhält unveränderliche Werte."""
from __future__ import annotations

from collections.abc import Mapping

from core.dokument.abschnitte import deckblatt as modell
from framework.anbindung import Daten, fest
from framework.befehle.aenderung import ausfuehren
from framework.schnittstellen.datentypen import DeckblattTextfeld

NAMEN: tuple[str, ...] = tuple(modell.NAMEN)
EIGENES_BILD = "Eigenes Bild"                 # Kennzeichen eines Deckblatts aus einer eigenen Bilddatei


def kennzeichen(name: str = EIGENES_BILD) -> tuple[tuple[str, Mapping[str, Daten], Mapping[str, Daten]], ...]:
    """Der Absatz eines Deckblatts als (Text, Absatzformat, Zeichenformat): ein leerer Absatz, der das Blatt als Deckblatt ``name`` kennzeichnet
    (so lässt es sich ersetzen und herausnehmen) und an dem die Textfelder des Deckblatts verankert sind."""
    return (("", fest({"deckblatt": name}), fest({})),)


def textfelder(name: str, blatt_b: float, blatt_h: float, quer: bool) -> tuple[DeckblattTextfeld, ...]:
    """Die Platzhalter der Gestaltung ``name`` als frei platzierbare Textfelder für ein Blatt ``blatt_b`` × ``blatt_h`` (Bildpunkte)."""
    from core.formatierung.schrift import standard_engine
    return tuple(DeckblattTextfeld(fest(t.daten), t.x, t.y, t.breite, t.hoehe)
                 for t in modell.textfelder(name, blatt_b, blatt_h, quer, standard_engine()))


def entfernen(kennung: int) -> bool:
    """Nimmt das Deckblatt des Dokuments heraus (ein Rückgängig-Schritt). → ``False``, wenn es keines gab oder das Dokument schreibgeschützt ist."""
    return bool(ausfuehren(kennung, modell.entfernen))


def gruppe(name: str) -> str:
    """Die Gruppe der Galerie, zu der die Gestaltung ``name`` gehört."""
    return modell.gestaltung(name).gruppe
