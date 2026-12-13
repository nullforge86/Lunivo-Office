"""Gemeinsame Hilfe der Sendungen: mehrzeiligen Text auf eine Zeile ziehen."""
from __future__ import annotations


def einzeilig(text: str) -> str:
    """Text auf eine Zeile zusammenziehen."""
    return " ".join(z.strip() for z in text.splitlines() if z.strip())
