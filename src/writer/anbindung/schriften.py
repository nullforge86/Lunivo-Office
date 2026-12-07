"""Schriften für die Oberfläche: die Schriftfamilien der Schriftdatenbank des Kerns, über ``framework.anbindung.schriften``."""
from __future__ import annotations

from framework.anbindung import hat_familie as _fw_hat_familie, familien as _fw_familien


def familien() -> list[str]:
    """Die Namen aller Schriftfamilien, die der Kern setzen kann."""
    return list(_fw_familien())


def hat_familie(familie: str) -> bool:
    """Wahr, wenn die Schriftfamilie vorhanden ist."""
    return _fw_hat_familie(familie)
