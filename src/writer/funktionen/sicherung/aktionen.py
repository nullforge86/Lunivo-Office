"""Die früheren Fassungen eines Dokuments aus dem Sicherungsordner, aufbereitet für die Seitenleiste."""
from __future__ import annotations

import os
import re
from dataclasses import dataclass

from writer.anbindung import sicherung_loeschen, sicherungen, sicherungs_ordner

from .werte import BESCHRIFTUNG

_ZEIT = re.compile(r"^(\d{4})(\d{2})(\d{2})-(\d{2})(\d{2})(\d{2})-")


@dataclass(frozen=True)
class Fassung:
    """Gesicherte Fassung mit Pfad und Beschriftung."""
    pfad: str
    beschriftung: str


def beschriftung(pfad: str) -> str:
    """Beschriftung der Fassung aus dem Dateinamen."""
    name = os.path.basename(pfad)
    t = _ZEIT.match(name)
    if t is None:
        return name
    jahr, monat, tag, stunde, minute, sekunde = t.groups()
    return BESCHRIFTUNG.format(tag=tag, monat=monat, jahr=jahr, stunde=stunde, minute=minute, sekunde=sekunde)


def fassungen(pfad: str | None) -> tuple[Fassung, ...]:
    """Frühere Fassungen der Datei ``pfad``, neueste zuerst."""
    if not pfad:
        return ()
    return tuple(Fassung(p, beschriftung(p)) for p in sicherungen(pfad))


def loeschen(kopien: tuple[str, ...]) -> int:
    """Die genannten Sicherungskopien löschen. → Zahl der Dateien, die sich nicht löschen ließen."""
    return sum(not sicherung_loeschen(k) for k in kopien)


def ordner() -> str:
    """Ordner der Sicherungen."""
    return sicherungs_ordner()
