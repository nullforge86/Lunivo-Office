"""Text aus einer Datei einfügen: ordnet die Bedienung den Framework-Befehlen zu."""
from __future__ import annotations

from framework.befehle import bearbeiten as _befehle
from framework.schnittstellen.datentypen import Dateifehler as _Dateifehler
from writer.werte import Dateifehler


def fremdtext_laden(pfad: str) -> tuple[int, tuple[str, ...]]:
    """Eine Datei zum Einfügen laden; → (Nummer, Hinweise über Nicht-Übernommenes). Meldet ``Dateifehler``, wenn sie sich nicht lesen lässt."""
    try:
        return _befehle.fremddatei_laden(pfad)
    except _Dateifehler as e:
        raise Dateifehler(str(e)) from e


def fremdtext_verwerfen(nummer: int) -> None:
    """Geladene fremde Datei freigeben."""
    _befehle.fremddatei_verwerfen(nummer)


def fremdtext_einfuegen(kennung: int, nummer: int) -> bool:
    """Den Haupttext der geladenen Datei an der Schreibmarke einfügen; ``False``, wenn der Kern ablehnt."""
    return _befehle.fremddatei_einfuegen(kennung, nummer)
