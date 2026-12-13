"""Sendungen (Umschlag, Etiketten): ordnet die Bedienung den Framework-Befehlen zu. Die Oberfläche gibt die Kennung des Dokuments, nicht
den Editor."""
from __future__ import annotations

from framework.serienbriefe.erstellung import umschlag_aufbauen as _befehle_umschlag_aufbauen, etiketten_aufbauen as _befehle_etiketten_aufbauen


def umschlag_aufbauen(kennung: int, format_name: str, absender: str, empfaenger: str) -> None:
    """Umschlag im Dokument aufbauen."""
    _befehle_umschlag_aufbauen(kennung, format_name, absender, empfaenger)


def etiketten_aufbauen(kennung: int, bogen: str, text: str, gleich: bool) -> None:
    """Etikettenbogen im Dokument aufbauen."""
    _befehle_etiketten_aufbauen(kennung, bogen, text, gleich)
