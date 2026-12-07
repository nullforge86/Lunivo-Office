"""Steuerung des Dokumentschutzes: reicht Abfragen und Befehle an das Framework weiter und meldet abgewiesene Änderungen."""
from __future__ import annotations

from collections.abc import Callable

from framework.befehle import ueberpruefen as _fw
from framework.ereignisse import melder
from framework.schnittstellen.datentypen import Art, FreierBereich, Schutzvorlage, Schutzzustand


def zustand(kennung: int) -> Schutzzustand:
    """Schutzzustand des Dokuments."""
    return _fw.schutz_zustand(kennung)


def starten(kennung: int, art: str, kennwort: str, formate: bool, vorlagen: tuple[str, ...]) -> str:
    """Dokumentschutz der Art starten; liefert eine Meldung für den Benutzer."""
    return _fw.schutz_starten(kennung, art, kennwort, formate, vorlagen)


def beenden(kennung: int, kennwort: str = "") -> str:
    """Dokumentschutz mit dem Kennwort beenden."""
    return _fw.schutz_beenden(kennung, kennwort)


def formate_beschraenken(kennung: int, an: bool, vorlagen: tuple[str, ...]) -> str:
    """Formatierung auf die erlaubten Vorlagen beschränken oder freigeben."""
    return _fw.schutz_formate_beschraenken(kennung, an, vorlagen)


def bereich_freigeben(kennung: int, an: bool) -> str:
    """Auswahl als freien Bereich freigeben oder die Freigabe aufheben."""
    return _fw.schutz_bereich_freigeben(kennung, an)


def freigaben_entfernen(kennung: int) -> str:
    """Alle Freigaben entfernen."""
    return _fw.schutz_freigaben_entfernen(kennung)


def freie_bereiche(kennung: int) -> tuple[FreierBereich, ...]:
    """Freie Bereiche des geschützten Dokuments."""
    return _fw.schutz_freie_bereiche(kennung)


def bereich_waehlen(kennung: int, nummer: int) -> bool:
    """Freien Bereich mit der Nummer wählen."""
    return _fw.schutz_bereich_waehlen(kennung, nummer)


def naechster_bereich(kennung: int) -> bool:
    """Zum nächsten freien Bereich springen."""
    return _fw.schutz_naechster_bereich(kennung)


def flaechen(kennung: int) -> tuple[tuple[int, tuple[float, float, float, float]], ...]:
    """Flächen der freien Bereiche je Seite."""
    return _fw.schutz_flaechen(kennung)


def vorlagen(kennung: int) -> tuple[Schutzvorlage, ...]:
    """Vorlagen, die im geschützten Dokument erlaubt sind."""
    return _fw.schutz_vorlagen(kennung)


def bei_ablehnung(empfaenger: Callable[[str, int, int], None]) -> Callable[[], None]:
    """``empfaenger(meldung, dauer_ms, kennung)``, sobald der Dokumentschutz eine Änderung abweist. → Funktion, die das wieder abmeldet."""
    nummer = melder.abonnieren(Art.MELDUNG, lambda e: empfaenger(e.text, int(e.daten.get("dauer_ms", 5000)), int(e.daten["kennung"]))
                               if "kennung" in e.daten else None)
    return lambda: melder.abmelden(nummer)
