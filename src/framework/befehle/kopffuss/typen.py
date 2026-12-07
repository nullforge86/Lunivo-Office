"""Eigene, unveränderliche Datentypen der Funktion „Kopf- und Fußzeile“ für die Oberfläche."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class KopfFussOptionen:
    """Optionen für Kopf- und Fußzeilen."""
    erste_seite_anders: bool
    gerade_ungerade: bool
    kopf_abstand_mm: float
    fuss_abstand_mm: float
    kopf_verknuepft: bool = False
    fuss_verknuepft: bool = False
    verknuepfung_moeglich: bool = False
    linie_ungerade: bool = False            # Kopfzeilenlinie auf ungeraden (gewöhnlichen), geraden und der ersten Seite
    linie_gerade: bool = False
    linie_erste: bool = False
    kopf_seitenzahl: str = ""               # Ausrichtung der Seitenzahl in der Kopf- bzw. Fußzeile; leer = keine
    fuss_seitenzahl: str = ""


@dataclass(frozen=True)
class BlattZeilen:
    """Welche Kopf- und Fußzeile ein Blatt trägt: die Feldnamen der Seiteneinrichtung (``header``, ``first_footer``, ``even_header`` …),
    die angezeigte Seitenzahl des Blattes und die wirksame Ausrichtung beider Zeilen (``left``, ``center`` oder ``right``)."""
    kopf: str
    fuss: str
    nummer: str
    kopf_ausrichtung: str
    fuss_ausrichtung: str
    art: str


@dataclass(frozen=True)
class MenueEintrag:
    """Ein Eintrag einer Klappe als Daten: ``aktion`` ist ein Name für ``KopfFussBefehle.ausfuehren``; ohne ``text`` ist es ein Trenner.
    ``symbol`` ist der Name eines Symbols; ``unter`` sind die Einträge eines Untermenüs."""
    text: str = ""
    aktion: str = ""
    aktiv: bool = True
    symbol: str = ""
    unter: tuple["MenueEintrag", ...] = ()

    @property
    def ist_trenner(self) -> bool:
        """Wahr, wenn der Eintrag nur ein Trenner ist."""
        return not self.text


TRENNER = MenueEintrag()
