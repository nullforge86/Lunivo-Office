"""Formularfelder: die Steuerung der Oberfläche. Reicht Abfragen und Befehle an das Framework weiter; die Oberfläche kennt den Kern nicht."""
from __future__ import annotations

from framework.befehle import felder as befehle
from framework.schnittstellen.datentypen import FeldTreffer, Feldbeschreibung
from writer.werte import unveraenderlich


def formular_aktionen() -> tuple[str, ...]:
    """Liefert formular aktionen als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(befehle.AKTIONEN)


def formular_datumsformat() -> str:
    """Standard-Datumsformat der Formularfelder."""
    return str(befehle.DATUMSFORMAT)


def formular_aktion_zuruecksetzen() -> str:
    """Name der Aktion „Zurücksetzen“."""
    return str(befehle.AKTION_ZURUECKSETZEN)


def formular_aktion_drucken() -> str:
    """Name der Aktion „Drucken“."""
    return str(befehle.AKTION_DRUCKEN)


def formular_aktion_pdf() -> str:
    """Name der Aktion „Als PDF“."""
    return str(befehle.AKTION_PDF)

def meta(art: str, name: str = "", platzhalter: str = "", beschriftung: str = "", optionen: tuple[str, ...] = (), aufschrift: str = "",
         aktion: str = "") -> Feldbeschreibung:
    """Reicht ``meta`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.meta(art, name, platzhalter, beschriftung, optionen, aufschrift, aktion)


def formularfeld_einfuegen(kennung: int, m: Feldbeschreibung, wert: str | None = None) -> bool:
    """Formularfeld einfügen; Wahr bei Erfolg."""
    return befehle.einfuegen(kennung, m, wert)


def feld_an(kennung: int, pos: int) -> FeldTreffer | None:
    """Reicht ``feld_an`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.feld_an(kennung, pos)


def ist_leer(kennung: int, pos: int) -> bool:
    """Reicht ``ist_leer`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.ist_leer(kennung, pos)


def wert_von(kennung: int, v: int, e: int) -> str:
    """Reicht ``wert_von`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.wert_von(kennung, v, e)


def ersetzen(kennung: int, v: int, e: int, m: Feldbeschreibung, text: str, leer: bool = False) -> bool:
    """Reicht ``ersetzen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.ersetzen(kennung, v, e, m, text, leer)


def datum_von(kennung: int, v: int, e: int) -> tuple[int, int, int] | None:
    """Reicht ``datum_von`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.datum_von(kennung, v, e)


def datum_einfuegen(kennung: int, m: Feldbeschreibung, jahr: int, monat: int, tag: int, text: str = "") -> bool:
    """Reicht ``datum_einfuegen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.datum_einfuegen(kennung, m, jahr, monat, tag, text)


def datum_setzen(kennung: int, v: int, e: int, m: Feldbeschreibung, jahr: int, monat: int, tag: int, text: str = "") -> bool:
    """Reicht ``datum_setzen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.datum_setzen(kennung, v, e, m, jahr, monat, tag, text)


def kasten_umschalten(kennung: int, v: int, e: int, m: Feldbeschreibung) -> bool:
    """Reicht ``kasten_umschalten`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.kasten_umschalten(kennung, v, e, m)


def alle_zuruecksetzen(kennung: int) -> int:
    """Reicht ``alle_zuruecksetzen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.alle_zuruecksetzen(kennung)


def schattierung_an(kennung: int) -> bool:
    """Reicht ``schattierung_an`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.schattierung_an(kennung)


def schattierung_setzen(kennung: int, an: bool) -> int:
    """Reicht ``schattierung_setzen`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.schattierung_setzen(kennung, an)


def nur_formulardaten(kennung: int) -> int:
    """Reicht ``nur_formulardaten`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.nur_formulardaten(kennung)
