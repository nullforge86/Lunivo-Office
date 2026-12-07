"""Welche Linien die Einträge des Rahmen-Menüs meinen (Namen wie im Befehl ``rahmen``); ohne Seiten: kein Rahmen."""
from __future__ import annotations

_AUSSEN = ("oben", "unten", "links", "rechts")
_INNEN = ("innen_h", "innen_v")

_SEITEN = {"unten": ("unten",), "oben": ("oben",), "links": ("links",), "rechts": ("rechts",), "kein": (), "alle": _AUSSEN + _INNEN,
           "aussen": _AUSSEN, "innen": _INNEN, "innen_h": ("innen_h",), "innen_v": ("innen_v",)}


def seiten(schluessel: str) -> tuple[str, ...]:
    """Rahmenseiten zum Schlüssel."""
    return _SEITEN[schluessel]


def alle_seiten() -> tuple[str, ...]:
    """Alle Rahmenseiten."""
    return _SEITEN["alle"]
