"""Ordnet die Bedienung der Seitenleiste „Umschläge“ den Framework-Befehlen zu."""
from __future__ import annotations

from framework.befehle.ansicht import ausgabe_aus_umschlag
from framework.schnittstellen.datentypen import UmschlagMasse
from framework.serienbriefe.erstellung import umschlag_groessen, umschlag_hinzufuegen, umschlag_masse
from .zustand import UmschlagEingaben


def formate() -> tuple[str, ...]:
    return umschlag_groessen()


def masse(e: UmschlagEingaben) -> UmschlagMasse:
    return umschlag_masse(e.auftrag())


def zum_dokument_hinzufuegen(kennung: int, e: UmschlagEingaben) -> bool:
    return umschlag_hinzufuegen(kennung, e.auftrag())


def druckausgabe(e: UmschlagEingaben) -> int:
    """→ Nummer der Ausgabe des Umschlags."""
    return ausgabe_aus_umschlag(e.auftrag())


def hat_inhalt(e: UmschlagEingaben) -> bool:
    return bool(e.empfaenger.strip())
