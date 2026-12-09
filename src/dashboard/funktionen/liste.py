"""Dokumentliste: Art bestimmen, filtern, sortieren, gruppieren und Angaben als Text aufbereiten."""
from __future__ import annotations

import os
from datetime import datetime, timedelta

from dashboard.werte import Dokumenteintrag, Reiter

ALLE = "alle"
_KILO = 1024


def art_von(pfad: str, reiter: tuple[Reiter, ...]) -> str:
    """Dokumentart einer Datei nach ihrer Endung; unbekannte Endungen gehören nur zu „Alle“."""
    endung = os.path.splitext(pfad)[1].lower()
    return next((r.art for r in reiter if endung in r.endungen), ALLE)


def filtern(eintraege: tuple[Dokumenteintrag, ...], art: str, suche: str = "", nur_favoriten: bool = False) -> tuple[Dokumenteintrag, ...]:
    """Einträge einer Art, deren Name oder Ordner den Suchtext enthält."""
    text = suche.strip().casefold()
    return tuple(e for e in eintraege
                 if (art == ALLE or e.art == art) and (e.favorit or not nur_favoriten)
                 and (not text or text in e.name.casefold() or text in e.ordner.casefold()))


def sortieren(eintraege: tuple[Dokumenteintrag, ...], nach: str) -> tuple[Dokumenteintrag, ...]:
    """Nach „name“, „art“ (Dateiendung) oder „datum“ (neueste zuerst, fehlende Dateien zuletzt)."""
    if nach == "name":
        return tuple(sorted(eintraege, key=lambda e: e.name.casefold()))
    if nach == "art":
        return tuple(sorted(eintraege, key=lambda e: (os.path.splitext(e.name)[1].lower(), e.name.casefold())))
    return tuple(sorted(eintraege, key=lambda e: e.geaendert or 0, reverse=True))


def sichtbare(alle: tuple[Dokumenteintrag, ...], zuletzt: tuple[str, ...], bereich: str, art: str, suche: str,
              nach: str) -> tuple[Dokumenteintrag, ...]:
    """Die Dokumente eines Bereichs („favoriten“ oder die zuletzt verwendeten), gefiltert und sortiert."""
    favoriten = bereich == "favoriten"
    liste = filtern(alle, art, suche, favoriten)
    if not favoriten:
        liste = tuple(e for e in liste if e.pfad in zuletzt)
    return sortieren(liste, nach)


def gruppieren(eintraege: tuple[Dokumenteintrag, ...]) -> tuple[tuple[str, tuple[Dokumenteintrag, ...]], ...]:
    """Nach Änderungstag: „heute“, „gestern“, „aelter“, „fehlt“; leere Gruppen entfallen."""
    heute = datetime.now().date()
    gruppen: dict[str, list[Dokumenteintrag]] = {"heute": [], "gestern": [], "aelter": [], "fehlt": []}
    for e in eintraege:
        if e.geaendert is None:
            gruppen["fehlt"].append(e)
            continue
        tag = datetime.fromtimestamp(e.geaendert).date()
        gruppen["heute" if tag >= heute else "gestern" if tag == heute - timedelta(days=1) else "aelter"].append(e)
    return tuple((name, tuple(teil)) for name, teil in gruppen.items() if teil)


def datumstext(zeit: float | None) -> str:
    """Änderungszeit: heute die Uhrzeit, sonst Tag und Monat, in anderen Jahren mit Jahr."""
    if zeit is None:
        return ""
    datum, jetzt = datetime.fromtimestamp(zeit), datetime.now()
    if datum.date() == jetzt.date():
        return datum.strftime("%H:%M")
    return datum.strftime("%d.%m." if datum.year == jetzt.year else "%d.%m.%Y")


def tagtext(iso: str) -> str:
    """„2026-10-23“ als „23.10.2026“."""
    return datetime.strptime(iso, "%Y-%m-%d").strftime("%d.%m.%Y") if iso else ""


def groessentext(anzahl: int | None) -> str:
    """Dateigröße in B, KB oder MB."""
    if anzahl is None:
        return ""
    if anzahl < _KILO:
        return f"{anzahl} B"
    if anzahl < _KILO * _KILO:
        return f"{round(anzahl / _KILO)} KB"
    return f"{anzahl / _KILO / _KILO:.1f} MB".replace(".", ",")
