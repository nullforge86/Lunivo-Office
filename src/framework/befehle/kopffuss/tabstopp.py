"""Der Ausrichtungstabstopp für die Oberfläche: Marke bilden, Marken eines Textes finden und ihr Füllzeichen. Nur Grundtypen; die Regeln stehen
im Kern."""
from __future__ import annotations

from core.dokument import kopf_fusszeilen as _k


def marke(ausrichtung: str, bezug: str, fuellung: str) -> str:
    """Tabstoppmarke aus Ausrichtung, Bezug und Füllung."""
    return _k.tabstopp_marke(ausrichtung, bezug, fuellung)


def marken_muster() -> str:
    """Regulärer Ausdruck (ohne Gruppen) für den Inhalt einer Marke zwischen den geschweiften Klammern."""
    return _k.TABSTOPP_INHALT


def fuellzeichen(fuellung: str) -> str:
    """Das Zeichen, das die Strecke füllt; leer ohne Füllung."""
    return _k.TABSTOPP_FUELLZEICHEN.get(fuellung, "")
