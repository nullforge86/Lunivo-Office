"""Die Felder der Übersetzungsansicht (Sprachauswahl, Eingabe, Ergebnis), gebaut aus ihrer Beschreibung in den Daten."""
from __future__ import annotations

from PySide6.QtWidgets import QPlainTextEdit

from vcl.oberflaeche.widgets.bausteine.abstaende import HOEHE_LISTE_KURZ
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld


def auswahlfeld(daten: dict, eintraege: tuple) -> Auswahlfeld:
    """``eintraege``: (Beschriftung, Wert); ``voran`` aus den Daten steht als erste Zeile davor."""
    feld = Auswahlfeld()
    feld.setAccessibleName(_t(daten["name"]))
    feld.setToolTip(_t(daten["name"]))
    if "voran" in daten:
        feld.addItem(_t(daten["voran"]["text"]), daten["voran"]["wert"])
    for text, wert in eintraege:
        feld.addItem(text, wert)
    return feld


def textfeld(daten: dict) -> QPlainTextEdit:
    """Benanntes Textfeld."""
    feld = QPlainTextEdit()
    feld.setAccessibleName(_t(daten["name"]))
    feld.setPlaceholderText(_t(daten["platzhalter"]))
    feld.setMinimumHeight(HOEHE_LISTE_KURZ)
    feld.setReadOnly(daten.get("nur_lesen", False))
    return feld
