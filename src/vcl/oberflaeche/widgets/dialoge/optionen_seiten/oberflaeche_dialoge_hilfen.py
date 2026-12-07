"""Oberflaeche dialoge hilfen: aus ``vcl.oberflaeche.widgets.dialoge.optionen.oberflaeche_dialoge`` herausgelöst."""
from __future__ import annotations
import json
from PySide6.QtWidgets import QLabel
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_stil


def lade_json(settings, key: str, standard):
    """JSON-Einstellung laden, sonst Standardwert."""
    try:
        v = json.loads(settings.get(key, "") or "null")
        return standard if v is None else v
    except ValueError:
        return standard


def erklaer_satz(text: str, gedaempft: bool = False) -> QLabel:
    """Erklärung über den Feldern: bricht um."""
    t = QLabel(text); t.setWordWrap(True)
    if gedaempft:
        hinweis_stil(t)
    return t


IMMER = ("Datei",)          # dieser Reiter lässt sich nicht ausblenden
