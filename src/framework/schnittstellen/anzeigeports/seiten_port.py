"""Anzeige-Port für Befehle, die Seiteneinrichtungen ändern: Was die Qt-Ansicht des Editors dem Framework zur Verfügung stellt.

Die Oberfläche setzt diesen Vertrag um (``KernEditor`` erfüllt ihn strukturell); das Framework kennt nur diese Schnittstelle und nie die Oberfläche.
Die Seiteneinrichtung kommt als Kopie herein, wird nur innerhalb des Frameworks verändert und geht als Ganzes zurück."""
from __future__ import annotations

from typing import Protocol


class SeiteneinrichtungPort(Protocol):
    """Die Kopie der Seiteneinrichtung eines Abschnitts, soweit die Befehle der Kopf- und Fußzeile sie selbst lesen."""
    diff_first: bool                        # erste Seite anders
    diff_even: bool                         # gerade und ungerade Seiten verschieden


class KopfFussBearbeiterPort(Protocol):
    """Der Bearbeiter der Kopf- und Fußzeile direkt auf der Seite."""
    aktiv: bool
    zone: str                               # „kopf“ oder „fuss“
    blatt: int

    def starte(self, zone: str, blatt: int) -> bool: ...

    def beende(self) -> None: ...

    def wechseln(self) -> None: ...

    def speichern(self) -> None: ...

    def _laden(self) -> None: ...

    def ausrichtung_setzen(self, ausrichtung: str) -> None: ...

    def abschnitt_springen(self, richtung: int) -> bool: ...

    def tabstopp_einfuegen(self, marke: str) -> None: ...


class SeitenPort(Protocol):
    kennung: int                            # Kennung des Dokuments für die Befehle des Frameworks

    def abschnitt_nr(self) -> int:
        """Nummer des Abschnitts an der Schreibmarke (ab 0)."""

    def abschnitt_seite(self, nr: int | None = None) -> SeiteneinrichtungPort:
        """Kopie der Seiteneinrichtung des Abschnitts (ohne Angabe: an der Schreibmarke) zum Ändern."""

    def seiteneinrichtung_geaendert(self, seite: SeiteneinrichtungPort) -> None:
        """Übernimmt die geänderte Seiteneinrichtung des Abschnitts an der Schreibmarke."""

    def kopffuss(self) -> KopfFussBearbeiterPort | None:
        """Bearbeiter der Kopf- und Fußzeile (Zustand ``aktiv``, Zone, Navigation); ``None``, wenn es keinen gibt."""
