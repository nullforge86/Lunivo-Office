"""Daten des Menübands: die Register aus ``register.json`` und der Katalog der Formatvorlagen-Namen."""
from __future__ import annotations

from system import pfade
import json
import os


STILE_KATALOG = ["Standard", "Überschrift 1", "Überschrift 2", "Überschrift 3", "Überschrift 4", "Überschrift 5", "Überschrift 6", "Überschrift 7", "Überschrift 8", "Überschrift 9", "Titel", "Untertitel", "Zitat", "Kein Abstand"]


def lade_register() -> dict:
    """Register der Reiter aus der Ressourcendatei laden."""
    with open(os.path.join(pfade.RESSOURCEN, "register.json"), encoding="utf-8") as fh:
        d = json.load(fh)
    # Start ▸ Stile: Startknopf für „Formatvorlagen verwalten“ (alt: Dialog unter „Neue Formatvorlage“)
    for t in d["register"]:
        for g in t.get("gruppen", []):
            pass
    return d
