"""Textstelle und Bereich der Oberfläche: eigene Werte (Absatz-Id und Zeichenstelle), keine Objekte des Kerns."""
from __future__ import annotations

from typing import NamedTuple


class Stelle(NamedTuple):
    """Stelle im Text: Absatz und Versatz."""
    absatz_id: int
    versatz: int = 0


class Bereich(NamedTuple):
    """Textbereich von Anker bis Kopf."""
    anker: Stelle
    kopf: Stelle

    @property
    def leer(self) -> bool:
        """Wahr, wenn Anker und Kopf zusammenfallen."""
        return self.anker == self.kopf
