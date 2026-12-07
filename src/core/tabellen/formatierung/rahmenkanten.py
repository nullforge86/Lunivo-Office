"""Rahmenlinien eines Zellbereichs setzen: oben, unten, links, rechts, innen waagrecht, innen senkrecht.

Eine Linie zwischen zwei Zellen gehört beiden; deshalb erhält auch die Nachbarzelle die Angabe. Sind alle gemeinten Linien schon so
gesetzt, werden sie entfernt (Umschalten)."""
from __future__ import annotations

from collections.abc import Collection, Sequence

SEITEN = ("oben", "unten", "links", "rechts", "innen_h", "innen_v")
KEINE_LINIE = "keine"
_GEGENUEBER = {"oben": "unten", "unten": "oben", "links": "rechts", "rechts": "links"}


def _ueberlappt(a: int, a_spanne: int, b: int, b_spanne: int) -> bool:
    """Wahr, wenn sich zwei Bereiche (Anfang, Spanne) überlappen."""
    return a < b + b_spanne and b < a + a_spanne


def _nachbarn(zellen: Sequence, zelle: tuple, kante: str) -> list:
    """Nachbarzellen an einer Kante der Zelle."""
    z, s, zs, ss = zelle
    treffer = {"oben": lambda a, b, c, d: a + c == z and _ueberlappt(b, d, s, ss),
               "unten": lambda a, b, c, d: a == z + zs and _ueberlappt(b, d, s, ss),
               "links": lambda a, b, c, d: b + d == s and _ueberlappt(a, c, z, zs),
               "rechts": lambda a, b, c, d: b == s + ss and _ueberlappt(a, c, z, zs)}[kante]
    return [x for x in zellen if treffer(*x)]


def _gemeinte(zellen: Sequence, auswahl: Collection, seiten: Collection) -> list:
    """[(Zelle, Kante)] der Linien der Auswahl, die zu ``seiten`` gehören."""
    gewaehlt = [x for x in zellen if (x[0], x[1]) in auswahl]
    if not gewaehlt:
        return []
    r1, r2 = min(z for z, _s, _a, _b in gewaehlt), max(z + zs for z, _s, zs, _b in gewaehlt)
    c1, c2 = min(s for _z, s, _a, _b in gewaehlt), max(s + ss for _z, s, _a, ss in gewaehlt)
    paare = []
    for z, s, zs, ss in gewaehlt:
        lagen = (("oben", "oben" if z == r1 else "innen_h"), ("unten", "unten" if z + zs == r2 else "innen_h"),
                 ("links", "links" if s == c1 else "innen_v"), ("rechts", "rechts" if s + ss == c2 else "innen_v"))
        paare.extend(((z, s, zs, ss), kante) for kante, seite in lagen if seite in seiten)
    return paare


def setzen(zellen: Sequence, formate: dict, auswahl: Collection, seiten: Collection, linie: str) -> dict:
    """→ {(Zeile, Spalte): {"rahmen_…": Angabe}}. ``zellen``: (Zeile, Spalte, Zeilenspanne, Spaltenspanne); ``formate``: Zellformate je
    Stelle; ohne ``seiten`` verschwinden alle Linien der Auswahl („Kein Rahmen“)."""
    paare = _gemeinte(zellen, auswahl, seiten or SEITEN)
    gesetzt = bool(seiten) and all(formate.get((x[0], x[1]), {}).get(f"rahmen_{kante}") == linie for x, kante in paare)
    wert = KEINE_LINIE if not seiten or gesetzt else linie
    aenderungen: dict = {}
    for x, kante in paare:
        aenderungen.setdefault((x[0], x[1]), {})[f"rahmen_{kante}"] = wert
        for n in _nachbarn(zellen, x, kante):
            aenderungen.setdefault((n[0], n[1]), {})[f"rahmen_{_GEGENUEBER[kante]}"] = wert
    return aenderungen


def uebermalen(zellen: Sequence, stelle: tuple, kante: str, linie: str) -> dict:
    """Eine einzelne Linie (Kante einer Zelle samt Nachbarn) mit ``linie`` bemalen."""
    ziel = next((x for x in zellen if (x[0], x[1]) == stelle), None)
    if ziel is None:
        return {}
    aenderungen = {stelle: {f"rahmen_{kante}": linie}}
    for n in _nachbarn(zellen, ziel, kante):
        aenderungen.setdefault((n[0], n[1]), {})[f"rahmen_{_GEGENUEBER[kante]}"] = linie
    return aenderungen
