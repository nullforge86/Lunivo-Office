"""Anbindung der Oberfläche an ``core.listen.mehrstufig.mehrstufig`` über ``framework.anbindung.mehrstufig``: Ergebnisse als eigene Kopie der Oberfläche."""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from functools import cache

from framework.anbindung import (zaehlen_aus_mehrstufig, ebenen as _fw_ebenen, glyphen as _fw_glyphen, platzhalter_aus_mehrstufig, vorlagen_aus_mehrstufig,
    aufzaehlung as _fw_aufzaehlung, ebene_aus as _fw_ebene_aus, ist_aufzaehlung as _fw_ist_aufzaehlung,
    liste_als_text as _fw_liste_als_text, liste_aus_text as _fw_liste_aus_text, nummer_der_ebene as _fw_nummer_der_ebene)
from writer.werte import eigene_kopie


@cache
def ebenen():
    """Liefert ebenen als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_ebenen())


@cache
def glyphen():
    """Liefert glyphen als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(_fw_glyphen())


@cache
def platzhalter():
    """Liefert platzhalter als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(platzhalter_aus_mehrstufig())


@cache
def vorlagen():
    """Liefert vorlagen als unveränderlichen Wert der darunterliegenden Schicht."""
    return eigene_kopie(vorlagen_aus_mehrstufig())


def aufzaehlung(zeichen: str) -> Mapping:
    """Aufzählung mit einem Zeichen (◆ ✤ ➤ ✓ ✧ …), das Lunivo selbst zeichnet; Ebenen wie bei einer Gliederung eingerückt."""
    return eigene_kopie(_fw_aufzaehlung(zeichen))


def ebene_aus(x: Mapping) -> Mapping:
    """Eine Ebene aus einem Wörterbuch (JSON, Dialog) mit allen bekannten Feldern neu aufbauen."""
    return eigene_kopie(_fw_ebene_aus(x))


def ist_aufzaehlung(defn: Mapping) -> bool:
    """Gliederung ohne einen einzigen Platzhalter für Nummern: eine Aufzählung mit eigenem Zeichen."""
    return eigene_kopie(_fw_ist_aufzaehlung(defn))


def liste_als_text(spec: Mapping | None) -> str:
    """Eine Liste (einfach oder mehrstufig) als Text für eine Formatvorlage; ein leerer Text heißt: keine Liste."""
    return eigene_kopie(_fw_liste_als_text(spec))


def liste_aus_text(text: str | None) -> Mapping | None:
    """Die Liste (einfach oder mehrstufig) aus dem Text einer Formatvorlage."""
    return eigene_kopie(_fw_liste_aus_text(text))


def nummer_der_ebene(defn: Mapping, zaehler: Sequence[int], ebene_nr: int) -> str:
    """Die Nummer als Text für einen Absatz der Ebene ``ebene_nr`` (1…9) bei diesen Zählerständen."""
    return eigene_kopie(_fw_nummer_der_ebene(defn, zaehler, ebene_nr))


def zaehlen(zaehler: list[int], defn: dict, ebene_nr: int) -> None:
    """Zählerstand nach einem Absatz der Ebene ``ebene_nr``: diese Ebene weiter, tiefere neu (``zaehler`` wird fortgeschrieben)."""
    zaehler[:] = zaehlen_aus_mehrstufig(zaehler, defn, ebene_nr)
