"""Meldet dem Kern die Orte an, die er braucht (Programmdaten, Vorlagenordner, Schriftordner); der Kern liest nicht aus ``system``."""
from __future__ import annotations

from core.dokument.umgebung import orte_anmelden
from system import pfade


def anmelden() -> None:
    """Orte der Ressourcen, Vorlagen und Schriften beim Kern anmelden."""
    orte_anmelden(pfade.RESSOURCEN, pfade.vorlagen_dir, pfade.schrift_ordner)
