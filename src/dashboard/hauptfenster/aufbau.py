"""Aufbau der Startseite aus ``daten/dashboard.json``: linke Leiste, Anwendungen und Knöpfe der Dokumentdetails."""
from __future__ import annotations

from dashboard.anbindung import daten
from dashboard.werte import Eintrag, Neuknopf


def navigation() -> tuple[Eintrag, ...]:
    """Die Einträge der linken Leiste; der erste ist die Startseite."""
    return tuple(Eintrag(**e) for e in daten()["navigation"])


def neuknoepfe() -> tuple[Neuknopf, ...]:
    """Die Anwendungen mit „Neu …“."""
    return tuple(Neuknopf(n["art"], n["text"], n["bereit"]) for n in daten()["neu"])


def detailknoepfe() -> tuple[dict, ...]:
    """Die Knöpfe der Dokumentdetails als Beschreibung für ``knopf_aus_daten`` (Form, Text, Rolle) samt Aktion."""
    return tuple(daten()["detailknoepfe"])
