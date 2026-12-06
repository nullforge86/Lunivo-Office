"""Neutrale Übergabedaten der Funktion „Umschläge“."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class UmschlagAuftrag:
    """Was auf den Umschlag kommt. ``*_zeichen``: ((Merkmal, Wert), …) des Zeichenformats; ``*_mm``: Lage von der linken oberen Blattecke,
    ``None`` = automatisch. Ein leerer ``absender`` lässt die Absenderanschrift weg."""
    format_name: str
    empfaenger: str
    absender: str = ""
    empfaenger_zeichen: tuple[tuple[str, str | float | bool | None], ...] = ()
    absender_zeichen: tuple[tuple[str, str | float | bool | None], ...] = ()
    empfaenger_links_mm: float | None = None
    empfaenger_oben_mm: float | None = None
    absender_links_mm: float | None = None
    absender_oben_mm: float | None = None


@dataclass(frozen=True)
class UmschlagMasse:
    """Blattgröße und die Lage beider Anschriften in Millimetern."""
    breite_mm: float
    hoehe_mm: float
    absender_links_mm: float
    absender_oben_mm: float
    empfaenger_links_mm: float
    empfaenger_oben_mm: float
