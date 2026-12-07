"""Verlauf eines Dokuments für die Oberfläche: mehrere Befehle als ein Schritt, Rückgängig und Wiederholen, Live-Vorschau, Nachverfolgen und der
Zustand „geändert“ – zugeordnet den Framework-Befehlen."""
from __future__ import annotations

from contextlib import contextmanager

from framework.befehle import bearbeiten as _befehle
from framework.ereignisse import melder
from framework.schnittstellen.datentypen import Art


@contextmanager
def schritt(kennung: int, name: str):
    """Alle Befehle im Block zählen als ein Schritt für Rückgängig; scheitert der Block, werden seine Änderungen zurückgenommen."""
    _befehle.schritt_beginnen(kennung, name)
    try:
        yield
    except BaseException:
        _befehle.schritt_abbrechen(kennung)
        raise
    _befehle.schritt_beenden(kennung)


def rueckgaengig(kennung: int) -> bool:
    """Reicht ``rueckgaengig`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _befehle.rueckgaengig(kennung)


def wiederholen(kennung: int) -> bool:
    """Reicht ``wiederholen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _befehle.wiederholen(kennung)


def vorschau_beginnen(kennung: int) -> None:
    """Den Stand vor einer Live-Vorschau merken."""
    _befehle.vorschau_beginnen(kennung)


def vorschau_schritte(kennung: int) -> int:
    """Wie viele Schritte seit ``vorschau_beginnen`` dazugekommen sind."""
    return _befehle.vorschau_schritte(kennung)


def vorschau_beenden(kennung: int, schritte: int) -> None:
    """Die Live-Vorschau zurücknehmen."""
    _befehle.vorschau_beenden(kennung, schritte)


def nachverfolgen(kennung: int) -> bool:
    """Reicht ``nachverfolgen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _befehle.nachverfolgen(kennung)


def nachverfolgen_setzen(kennung: int, an: bool) -> None:
    """Änderungsverfolgung ein- oder ausschalten."""
    _befehle.nachverfolgen_setzen(kennung, an)


def dokument_geaendert(kennung: int) -> bool:
    """Reicht ``dokument_geaendert`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _befehle.dokument_geaendert(kennung)


def als_gespeichert_merken(kennung: int) -> None:
    """Aktuellen Stand als gespeichert merken."""
    _befehle.als_gespeichert_merken(kennung)


def auswahl_text(kennung: int) -> str:
    """Reicht ``auswahl_text`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _befehle.auswahl_text(kennung)


def textmarke_anspringen(kennung: int, name: str) -> bool:
    """Reicht ``textmarke_anspringen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _befehle.textmarke_anspringen(kennung, name)


def bearbeiter_stempeln(kennung: int, autor: str) -> None:
    """Vor einer Änderung: Bearbeiter und Zeit für nachverfolgte Änderungen und Kommentare setzen."""
    _befehle.stempeln(kennung, autor)


def dokument_beobachten(kennung: int, empfaenger):
    """``empfaenger()`` nach jeder Änderung des Dokuments aufrufen; → Funktion zum Abmelden."""
    _befehle.aenderungen_beobachten(kennung)
    nummer = melder.abonnieren(Art.GEAENDERT, lambda ereignis: empfaenger() if ereignis.daten.get("kennung") == kennung else None)
    return lambda: melder.abmelden(nummer)
