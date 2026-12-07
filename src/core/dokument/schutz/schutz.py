"""Der Dokumentschutz im Modell. Er steht als ``dokument.eigenschaften["schutz"]`` im Dokument und wird mit ihm gespeichert:

    {"art": "" | "lesen" | "aenderungen" | "kommentare" | "formulare",
     "formate": bool, "vorlagen": [Name, …],                      # nur diese Formatvorlagen, keine direkte Formatierung
     "kennwort": {"salz": …, "wert": …, "runden": …} | {}}

Absätze, die trotz „lesen“ oder „kommentare“ bearbeitet werden dürfen, tragen im Absatzformat ``frei``.
"""
from __future__ import annotations

from dataclasses import dataclass, field

SCHLUESSEL = "schutz"
LESEN, AENDERUNGEN, KOMMENTARE, FORMULARE = "lesen", "aenderungen", "kommentare", "formulare"
ARTEN = (LESEN, AENDERUNGEN, KOMMENTARE, FORMULARE)
FREI = "frei"
IMMER_ERLAUBT = ("", "Standard", "Fließtext")                      # die Grundvorlage lässt sich nie sperren


@dataclass(frozen=True)
class Schutz:
    """Dokumentschutz: Art, Kennwort, Formatschutz und erlaubte Vorlagen."""
    art: str = ""
    formate: bool = False
    vorlagen: tuple = ()
    kennwort: dict = field(default_factory=dict)

    @property
    def aktiv(self) -> bool:
        """Wahr, wenn ein Schutz oder Formatschutz gilt."""
        return bool(self.art) or self.formate

    def erlaubt_vorlage(self, name: str) -> bool:
        """Wahr, wenn die Vorlage trotz Formatschutz verwendet werden darf."""
        return not self.formate or name in IMMER_ERLAUBT or name in self.vorlagen


def von_angaben(angaben) -> Schutz:
    """Aus dem gespeicherten Wörterbuch; Unbekanntes oder Beschädigtes fällt weg."""
    a = angaben if isinstance(angaben, dict) else {}
    art = a.get("art") if a.get("art") in ARTEN else ""
    kennwort = a.get("kennwort") if isinstance(a.get("kennwort"), dict) else {}
    return Schutz(art, bool(a.get("formate")), tuple(str(n) for n in a.get("vorlagen") or ()), dict(kennwort))


def als_angaben(s: Schutz) -> dict:
    """Schutzeinstellung als Wörterbuch für die Speicherung."""
    return {"art": s.art, "formate": s.formate, "vorlagen": list(s.vorlagen), "kennwort": dict(s.kennwort)}


def von_dokument(dokument) -> Schutz:
    """Schutzeinstellung des Dokuments."""
    return von_angaben(dokument.eigenschaften.get(SCHLUESSEL))
