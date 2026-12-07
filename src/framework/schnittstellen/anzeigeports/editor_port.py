"""Anzeige-Port für Befehle, die am Dokument im Editor arbeiten: was die Befehle „Ansicht“ und „Bearbeiten“ vom Editor der Oberfläche brauchen.

Die Oberfläche setzt diesen Vertrag um (``KernEditor`` erfüllt ihn strukturell). Das Framework benutzt nur die hier genannten Mitglieder; die
Oberfläche bekommt nie ein Objekt des Programmkerns zurück."""
from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol


class EingabefeldPort(Protocol):
    """Ein Eingabefeld der Oberfläche mit eigener Zwischenablage (Kopf- und Fußzeile)."""

    def paste(self) -> None:
        """Zwischenablage einfügen."""

    def cut(self) -> None:
        """Auswahl ausschneiden."""

    def copy(self) -> None:
        """Auswahl kopieren."""


class KopfFussFeldPort(Protocol):
    """Die Kopf- oder Fußzeile, während dort bearbeitet wird."""
    feld: EingabefeldPort


class EditorPort(Protocol):
    # Zwischenablage und Auswahl
    """Vertrag, den die Oberfläche für den Textbereich erfüllt: Zwischenablage, Auswahl, Suchtreffer, Zoom und weitere Anzeigezustände."""
    def einsetzen(self) -> None:
        """Zwischenablage einfügen."""

    def ausschneiden(self) -> None:
        """Auswahl ausschneiden."""

    def kopieren(self) -> None:
        """Auswahl kopieren."""

    def alles_waehlen(self) -> None:
        """Gesamten Text wählen."""

    def _kf(self) -> KopfFussFeldPort | None:
        """Das Eingabefeld der Kopf- und Fußzeile, wenn dort gerade bearbeitet wird, sonst ``None``."""

    def tabelle_ohne_rahmen_waehlen(self) -> bool:
        """Tabelle ohne Rahmen wählen; wahr bei Erfolg."""

    def aehnlich_formatiert(self) -> Sequence[tuple[int, int]]:
        """Die Bereiche (von, bis) mit derselben Zeichenformatierung wie an der Schreibmarke."""

    def suchtreffer_setzen(self, treffer: Sequence[tuple[int, int]]) -> None:
        """Suchtreffer (von, bis) hervorheben."""

    def bereich_waehlen(self, von: int, bis: int) -> None:
        """Bereich von ``von`` bis ``bis`` wählen."""

    # Ansicht
    zoom: float
    marken: bool
    gliederung: bool

    def zoom_setzen(self, wert: float) -> None:
        """Zoomfaktor setzen."""

    def gliederung_setzen(self, an: bool) -> None:
        """Gliederungsansicht ein- oder ausschalten."""

    def versteckt_setzen(self, an: bool) -> None:
        """Versteckten Text ein- oder ausblenden."""

    def ist_versteckt(self) -> bool:
        """Wahr, wenn versteckter Text ausgeblendet ist."""
