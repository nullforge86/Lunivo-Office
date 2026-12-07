"""Befehle der Funktion „Sendungen“, die den Text ändern: Umschlag, Etiketten, Seriendruckfelder, Adressblock, Regel – für das Dokument mit der
Kennung, über den Änderungsrahmen. Die Fachlogik steht im Kern (``core.dokument.serienbrief``); nach außen gehen nur Grundtypen."""
from __future__ import annotations

from core.dokument import serienbrief as kern_serienbrief
from framework.befehle.ausfuehrung import ausfuehren, lesen


def _blatt_ersetzen(kennung: int, dokument, seite) -> None:
    """Inhalt durch ``dokument`` ersetzen, dann das Blatt des Abschnitts an der Schreibmarke auf ``seite`` stellen (zwei Rückgängig-Schritte, wie bisher)."""
    if ausfuehren(kennung, lambda s: s.dokument_ersetzen(dokument) or 1) is None:
        return
    ausfuehren(kennung, lambda s: s.seite_ersetzen(s.abschnitt_index(s.auswahl.kopf.absatz_id), seite) or 1)


def umschlag_aufbauen(kennung: int, format_name: str, absender: str, empfaenger: str) -> None:
    """Ersetzt den Inhalt des Dokuments durch einen Umschlag und stellt das Blatt auf dessen Format."""
    _blatt_ersetzen(kennung, *kern_serienbrief.umschlag_erstellen(format_name, absender, empfaenger))


def etiketten_aufbauen(kennung: int, bogen: str, text: str, gleich: bool) -> None:
    """Ersetzt den Inhalt des Dokuments durch einen Etikettenbogen und stellt das Blatt darauf ein."""
    _blatt_ersetzen(kennung, *kern_serienbrief.etiketten_erstellen(bogen, text, gleich))


def feld_einfuegen(kennung: int, name: str) -> None:
    """Serienbrieffeld einfügen."""
    ausfuehren(kennung, lambda s: kern_serienbrief.feld_einfuegen(s, name))


def adressblock_einfuegen(kennung: int, was: str) -> None:
    """Adressblock einfügen."""
    ausfuehren(kennung, lambda s: kern_serienbrief.adressblock_einfuegen(s, was))


def regel_einfuegen(kennung: int, feld: str, wert: str, dann: str, sonst: str) -> None:
    """Wenn-Regel einfügen."""
    ausfuehren(kennung, lambda s: kern_serienbrief.regel_einfuegen(s, feld, wert, dann, sonst))


def felder_hervorheben(kennung: int, an: bool) -> None:
    """Serienbrieffelder hervorheben oder nicht."""
    ausfuehren(kennung, lambda s: kern_serienbrief.felder_hervorheben(s, an))


def naechster_einfuegen(kennung: int) -> None:
    """Marke für den nächsten Datensatz einfügen."""
    ausfuehren(kennung, lambda s: kern_serienbrief.naechster_einfuegen(s))


def felder_im_text(kennung: int) -> tuple[str, ...]:
    """Die Namen der Seriendruckfelder im Text des Dokuments."""
    return tuple(lesen(kennung, lambda s: kern_serienbrief.felder_im_text(s.dokument)) or ())


def zuordenbare_felder(kennung: int) -> tuple[str, ...]:
    """Die Seriendruckfelder im Text, die einer Spalte der Empfängerliste zugeordnet werden (ohne „Nächster Datensatz“)."""
    return tuple(f for f in felder_im_text(kennung) if f != kern_serienbrief.NAECHSTER)
