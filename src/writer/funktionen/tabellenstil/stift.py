"""Der Rahmenstift: Linienart, Stärke und Farbe, mit denen Rahmen gesetzt und Linien gezeichnet werden."""
from __future__ import annotations

from dataclasses import dataclass, replace

from framework.befehle.tabellenstil import standardbreite, stiftbreiten

OHNE_LINIE = "keine"


@dataclass(frozen=True)
class Stift:
    breite_pt: float
    art: str = "einfach"
    farbe: str = ""                                     # leer: „Automatisch“

    def linie(self, automatisch: str) -> str:
        """Zellangabe „Farbe|Breite pt|Art“; ``automatisch``: Farbe, solange keine gewählt ist."""
        if self.art == OHNE_LINIE:
            return OHNE_LINIE
        return f"{self.farbe or automatisch}|{self.breite_pt:g}|{self.art}"

    def mit(self, **werte) -> "Stift":
        return replace(self, **werte)


def neuer_stift() -> Stift:
    return Stift(standardbreite())


def breiten() -> tuple[float, ...]:
    return stiftbreiten()


def breitentext(breite_pt: float) -> str:
    return f"{breite_pt:g}".replace(".", ",") + " pt"
