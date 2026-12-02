"""Anzeige-Port für Befehle, die am Dokument im Editor arbeiten: was die Befehle „Ansicht“ und „Bearbeiten“ vom Editor der Oberfläche brauchen.

Die Oberfläche setzt diesen Vertrag um (``KernEditor`` erfüllt ihn strukturell). Das Framework benutzt nur die hier genannten Mitglieder; die
Oberfläche bekommt nie ein Objekt des Programmkerns zurück."""
from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol


class EingabefeldPort(Protocol):
    """Ein Eingabefeld der Oberfläche mit eigener Zwischenablage (Kopf- und Fußzeile)."""

    def paste(self) -> None: ...

    def cut(self) -> None: ...

    def copy(self) -> None: ...


class KopfFussFeldPort(Protocol):
    """Die Kopf- oder Fußzeile, während dort bearbeitet wird."""
    feld: EingabefeldPort


class EditorPort(Protocol):
    # Zwischenablage und Auswahl
    def einsetzen(self) -> None: ...

    def ausschneiden(self) -> None: ...

    def kopieren(self) -> None: ...

    def alles_waehlen(self) -> None: ...

    def _kf(self) -> KopfFussFeldPort | None:
        """Das Eingabefeld der Kopf- und Fußzeile, wenn dort gerade bearbeitet wird, sonst ``None``."""

    def tabelle_ohne_rahmen_waehlen(self) -> bool: ...

    def aehnlich_formatiert(self) -> Sequence[tuple[int, int]]:
        """Die Bereiche (von, bis) mit derselben Zeichenformatierung wie an der Schreibmarke."""

    def suchtreffer_setzen(self, treffer: Sequence[tuple[int, int]]) -> None: ...

    def bereich_waehlen(self, von: int, bis: int) -> None: ...

    # Ansicht
    zoom: float
    marken: bool
    gliederung: bool

    def zoom_setzen(self, wert: float) -> None: ...

    def gliederung_setzen(self, an: bool) -> None: ...

    def versteckt_setzen(self, an: bool) -> None: ...

    def ist_versteckt(self) -> bool: ...
