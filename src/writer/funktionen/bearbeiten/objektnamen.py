"""Die Objekte eines Dokuments mit durchgezählten Namen, in Dokumentreihenfolge. Die Namen der Arten kommen als Werte herein."""
from __future__ import annotations

from collections.abc import Mapping

from .abfragen import objektliste, tabellenstellen


def benannte_objekte(kennung, arten: Mapping[str, str], sonst: str, tabelle: str) -> list[tuple]:
    """[(Beschriftung, Ziel)]; Ziel ``("text", von, bis)``, ``("frei", Id)`` oder ``("tabelle", von, bis)``."""
    zaehler: dict[str, int] = {}

    def benennen(name: str) -> str:
        """Name mit laufender Nummer je Name."""
        zaehler[name] = zaehler.get(name, 0) + 1
        return f"{name} {zaehler[name]}"
    gefunden = [(p, ("text", p, p + 1) if wo == "text" else ("frei", oid), art) for p, wo, oid, art in objektliste(kennung)]
    out = [(benennen(arten.get(art, sonst)), ziel, p) for p, ziel, art in sorted(gefunden, key=lambda x: x[0])]
    out += [(benennen(tabelle), ("tabelle", p, p), p) for p in tabellenstellen(kennung)]
    return [(n, z) for n, z, _p in sorted(out, key=lambda x: x[2])]
