"""Die Bereiche der rechten Seitenleiste: eine Liste für Randleiste und Titelmenü, in der Reihenfolge ihrer Knöpfe."""
from __future__ import annotations

from dataclasses import dataclass

FORMATVORLAGEN = "Vorlagen"
AUSWAHL = "Auswahl"
SCHUTZ = "Schutz"
FORMATIERUNG = "Format"
SICHERUNG = "Sicherung"
XML = "XML"

ART_FENSTER = "fenster"            # ein vorhandenes Fenster, das sich als Seite in der Seitenleiste zeigt (``befehl`` öffnet es)
ART_FORMAT = "format"              # der Bereich „Formatierung“ passend zur Markierung
ART_SEITE = "seite"                # eine eigene Seite der Seitenleiste


@dataclass(frozen=True)
class Bereich:
    """Bereich der Randleiste mit Schlüssel und Titel."""
    schluessel: str                # Kurzname: Name des Knopfes in der Randleiste
    titel: str                     # Titel im Menü und in der Kopfzeile
    symbol: str
    art: str
    befehl: str = ""               # nur ``ART_FENSTER``
    fenstertitel: str = ""         # nur ``ART_FENSTER``: Titel des Fensters, daran wird die offene Seite erkannt
    in_randleiste: bool = True     # False: kein eigenes Symbol in der Randleiste, nur im Titelmenü


BEREICHE: tuple[Bereich, ...] = (
    Bereich(FORMATVORLAGEN, "Formatvorlagen und Formatierung", "stile", ART_FENSTER, "formatvorlagenBereich", "Formatvorlagen und Formatierung"),
    Bereich(AUSWAHL, "Auswahlbereich", "mouse-pointer", ART_FENSTER, "auswahlbereich", "Auswahl"),
    Bereich(SCHUTZ, "Bearbeitung einschränken", "lock", ART_SEITE, in_randleiste=False),        # selten: nur im Titelmenü (und im Band)
    Bereich(XML, "XML-Struktur", "code", ART_SEITE, in_randleiste=False),
    Bereich(FORMATIERUNG, "Formatierung", "sliders-horizontal", ART_FORMAT, in_randleiste=False),
    Bereich(SICHERUNG, "Sicherungsverwaltung", "rotate-ccw", ART_SEITE, in_randleiste=False),
)
