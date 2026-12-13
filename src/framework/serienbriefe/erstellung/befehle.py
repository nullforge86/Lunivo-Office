"""Befehle der Funktion „Sendungen“, die den Text ändern: Umschlag und Etiketten – für das Dokument mit der Kennung, über den
Änderungsrahmen. Die Fachlogik steht im Kern (``core.dokument.serienbrief``); nach außen gehen nur Grundtypen."""
from __future__ import annotations

from core.dokument import serienbrief as kern_serienbrief
from framework.befehle.ausfuehrung import ausfuehren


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

