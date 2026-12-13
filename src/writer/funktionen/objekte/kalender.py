"""Kalender der Datumsklappen (Datumsfeld, „Datum und Uhrzeit“): das Monatsblatt als unveränderliche Daten.

Die Oberfläche zeigt es nur an; welche Tage ein Monat zeigt und wie sie gekennzeichnet sind, steht allein hier. Das Blatt hat immer gleich viele
Wochen, damit die Klappe beim Blättern nicht springt."""
from __future__ import annotations

import calendar
from dataclasses import dataclass
from datetime import date, timedelta

WOCHEN = 6                                           # Wochen je Blatt
_WOCHENENDE = (calendar.SATURDAY, calendar.SUNDAY)


@dataclass(frozen=True)
class Kalendertag:
    """Ein Tag des Blatts mit seinen Kennzeichen."""
    jahr: int
    monat: int
    tag: int
    fremd: bool                                       # gehört zum Monat davor oder danach
    wochenende: bool
    heute: bool
    gewaehlt: bool


@dataclass(frozen=True)
class Monatsblatt:
    """Ein Monat: Wochentage (ISO-Nummern, Montag zuerst), die Tage Woche für Woche und die Nachbarmonate zum Blättern."""
    jahr: int
    monat: int
    wochentage: tuple[int, ...]
    tage: tuple[Kalendertag, ...]
    vorher: tuple[int, int]
    nachher: tuple[int, int]


def kalender_monat(tag: tuple[int, int, int] | None = None) -> tuple[int, int]:
    """(Jahr, Monat), mit dem der Kalender aufgeht: der Monat des Tages ``tag`` (Jahr, Monat, Tag), sonst der heutige."""
    jahr, monat, _tag = tag if tag is not None else kalender_heute()
    return jahr, monat


def kalender_blatt(jahr: int, monat: int, gewaehlt: tuple[int, int, int] | None = None) -> Monatsblatt:
    """Das Blatt des Monats; ``gewaehlt`` (Jahr, Monat, Tag) ist markiert."""
    woche = calendar.Calendar(calendar.MONDAY)                     # die Woche beginnt am Montag
    erster = date(jahr, monat, 1)
    beginn = erster - timedelta(days=(erster.weekday() - calendar.MONDAY) % len(calendar.day_name))
    heute = date(*kalender_heute())
    tage = tuple(_kalendertag(beginn + timedelta(days=n), monat, heute, gewaehlt) for n in range(WOCHEN * len(calendar.day_name)))
    wochentage = tuple(tag + 1 for tag in woche.iterweekdays())
    vorher = erster - timedelta(days=1)
    nachher = erster + timedelta(days=calendar.monthrange(jahr, monat)[1])
    return Monatsblatt(jahr, monat, wochentage, tage, (vorher.year, vorher.month), (nachher.year, nachher.month))


def kalender_heute() -> tuple[int, int, int]:
    """Der heutige Tag als (Jahr, Monat, Tag)."""
    heute = date.today()
    return heute.year, heute.month, heute.day


def _kalendertag(d: date, monat: int, heute: date, gewaehlt: tuple[int, int, int] | None) -> Kalendertag:
    """Den Tag ``d`` mit seinen Kennzeichen im Blatt des Monats ``monat``."""
    return Kalendertag(d.year, d.month, d.day, fremd=d.month != monat, wochenende=d.weekday() in _WOCHENENDE, heute=d == heute,
                       gewaehlt=gewaehlt is not None and (d.year, d.month, d.day) == tuple(gewaehlt))
