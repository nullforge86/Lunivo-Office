"""Verteiler: ordnet den Namen eines Befehls seiner Ausführung zu. Jede Funktion (``framework/funktionen/<name>/befehle.py``) meldet ihre Befehle an."""
from __future__ import annotations

from collections.abc import Callable

import framework.pruefung as ausgang
from framework.schnittstellen.datentypen import Befehl, Ergebnis

Ausfuehrung = Callable[[Befehl], Ergebnis]


class Verteiler:
    """Verteilt benannte Befehle an ihre Ausführungen."""
    def __init__(self) -> None:
        """Leeren Verteiler anlegen."""
        self._ausfuehrungen: dict[str, Ausfuehrung] = {}

    def anmelden(self, name: str, ausfuehrung: Ausfuehrung) -> None:
        """Ausführung unter dem Namen anmelden; doppelte Namen sind ein Fehler."""
        if name in self._ausfuehrungen:
            raise ValueError(f"Befehl {name!r} ist bereits angemeldet")
        self._ausfuehrungen[name] = ausfuehrung

    def ausfuehren(self, befehl: Befehl) -> Ergebnis:
        """Befehl ausführen; unbekannte Befehle liefern ein fehlgeschlagenes Ergebnis."""
        if befehl.name not in self._ausfuehrungen:
            return Ergebnis(ok=False, text=f"Unbekannter Befehl: {befehl.name}")
        return ausgang.pruefe(self._ausfuehrungen[befehl.name](befehl), f"Ergebnis von {befehl.name}")


verteiler = Verteiler()
