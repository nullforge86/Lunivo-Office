"""Ordnet die „Lokale Suche“ der Seitenleiste dem vorhandenen Dokumentindex der KI-Dokumentensuche zu und siebt die Treffer nach den Filtern."""
from __future__ import annotations

import os
from dataclasses import dataclass
from datetime import date

from framework.schnittstellen.datentypen import Fundstelle
from writer.funktionen import ki as KD

from .werte import ANZAHL_TREFFER, ANZAHL_VOR_FILTER, AUSZUG_ZEICHEN, DATEITYPEN, LEER, MINDESTLAENGE, OHNE_ORDNER, OHNE_TYP, ZEITRAUM_VERKEHRT, ZU_KURZ


@dataclass(frozen=True)
class Suchfilter:
    """``typen``: Namen aus ``DATEITYPEN``; ``von``/``bis``: Änderungsdatum der Datei (beide None: beliebig)."""
    typen: tuple[str, ...] = tuple(name for name, _ in DATEITYPEN)
    von: date | None = None
    bis: date | None = None

    def siebt(self) -> bool:
        """Wahr, wenn der Filter Treffer ausschließt."""
        return len(self.typen) < len(DATEITYPEN) or self.von is not None or self.bis is not None


def einwand(frage: str, ordner: tuple[str, ...], filter_: Suchfilter) -> str:
    """Warum nicht gesucht werden kann; leer, wenn alles da ist."""
    if not frage.strip():
        return LEER
    if not ordner:
        return OHNE_ORDNER
    if len(frage.strip()) < MINDESTLAENGE:
        return ZU_KURZ
    if not filter_.typen:
        return OHNE_TYP
    if filter_.von is not None and filter_.bis is not None and filter_.von > filter_.bis:
        return ZEITRAUM_VERKEHRT
    return ""


def passt(pfad: str, filter_: Suchfilter) -> bool:
    """Wahr, wenn die Datei zum Filter passt."""
    endungen = tuple(e for name, liste in DATEITYPEN if name in filter_.typen for e in liste)
    if len(filter_.typen) < len(DATEITYPEN) and not pfad.lower().endswith(endungen):
        return False
    if filter_.von is None and filter_.bis is None:
        return True
    try:
        geaendert = date.fromtimestamp(os.path.getmtime(pfad))
    except OSError:
        return False
    return (filter_.von is None or geaendert >= filter_.von) and (filter_.bis is None or geaendert <= filter_.bis)


def suchen(index_pfad: str, frage: str, freigegeben: tuple[str, ...], gesucht: tuple[str, ...], filter_: Suchfilter) -> tuple[Fundstelle, ...]:
    """Index nachziehen, suchen und sieben. Dauert beim ersten Mal; im Hintergrund aufrufen.

    Der Index wird immer mit allen freigegebenen Ordnern nachgezogen (sonst fielen die übrigen heraus); gesucht wird nur in ``gesucht``."""
    KD.dokumentindex_aktualisieren(index_pfad, freigegeben)
    anzahl = ANZAHL_VOR_FILTER if filter_.siebt() else ANZAHL_TREFFER
    treffer = KD.dokumentindex_suchen(index_pfad, frage, gesucht, anzahl)
    return tuple(t for t in treffer if passt(t.pfad, filter_))[:ANZAHL_TREFFER]


def zeile(treffer: Fundstelle) -> str:
    """Treffer als Anzeigezeile mit Auszug."""
    auszug = " ".join(treffer.text.split())[:AUSZUG_ZEICHEN]
    return f"{treffer.datei} — {treffer.ort}\n{auszug}"
