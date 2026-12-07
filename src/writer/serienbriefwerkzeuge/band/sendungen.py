"""Sendungen (Umschlag, Etiketten, Seriendruckfelder, Adressblock, Regel): ordnet die Bedienung den Framework-Befehlen zu. Die Oberfläche gibt
die Kennung des Dokuments, nicht den Editor."""
from __future__ import annotations

from framework.serienbriefe.erstellung import (umschlag_aufbauen as _befehle_umschlag_aufbauen, etiketten_aufbauen as _befehle_etiketten_aufbauen, feld_einfuegen,
    adressblock_einfuegen as _befehle_adressblock_einfuegen, regel_einfuegen, felder_hervorheben, naechster_einfuegen, felder_im_text,
    zuordenbare_felder)


def umschlag_aufbauen(kennung: int, format_name: str, absender: str, empfaenger: str) -> None:
    """Umschlag im Dokument aufbauen."""
    _befehle_umschlag_aufbauen(kennung, format_name, absender, empfaenger)


def etiketten_aufbauen(kennung: int, bogen: str, text: str, gleich: bool) -> None:
    """Etikettenbogen im Dokument aufbauen."""
    _befehle_etiketten_aufbauen(kennung, bogen, text, gleich)


def seriendruckfeld_einfuegen(kennung: int, name: str) -> None:
    """Seriendruckfeld einfügen."""
    feld_einfuegen(kennung, name)


def adressblock_einfuegen(kennung: int, was: str) -> None:
    """Adressblock einfügen."""
    _befehle_adressblock_einfuegen(kennung, was)


def seriendruckregel_einfuegen(kennung: int, feld: str, wert: str, dann: str, sonst: str) -> None:
    """Seriendruckregel (Wenn-Dann-Sonst) einfügen."""
    regel_einfuegen(kennung, feld, wert, dann, sonst)


def seriendruckfelder_hervorheben(kennung: int, an: bool) -> None:
    """Seriendruckfelder hervorheben oder nicht."""
    felder_hervorheben(kennung, an)


def naechster_datensatz_einfuegen(kennung: int) -> None:
    """Marke für den nächsten Datensatz einfügen."""
    naechster_einfuegen(kennung)


def seriendruckfelder_im_text(kennung: int) -> tuple[str, ...]:
    """Seriendruckfelder, die im Text vorkommen."""
    return felder_im_text(kennung)


def zuordenbare_seriendruckfelder(kennung: int) -> tuple[str, ...]:
    """Seriendruckfelder, die der Datenquelle zugeordnet werden können."""
    return zuordenbare_felder(kennung)
