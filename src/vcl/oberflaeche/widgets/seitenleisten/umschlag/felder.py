"""Die Eingabefelder der Umschläge: Anschriften und Lage „Von links“ / „Von oben“."""
from __future__ import annotations

from PySide6.QtWidgets import QDoubleSpinBox, QPlainTextEdit

from vcl.oberflaeche.widgets.bausteine.felder import spin
from writer.funktionen.umschlag import umschlagwerte as w


def anschrift_feld(text: str, hoehe: int, name: str) -> QPlainTextEdit:
    """Mehrzeiliges Anschriftfeld."""
    feld = QPlainTextEdit(text)
    feld.setFixedHeight(hoehe)
    feld.setTabChangesFocus(True)
    feld.setAccessibleName(name)
    return feld


def lage_feld(wert: float, name: str) -> QDoubleSpinBox:
    """Zentimeter von der linken oder oberen Blattkante; ganz unten steht „Automatisch“."""
    feld = spin(wert, w.LAGE_AUTOMATISCH_CM, w.LAGE_HOECHSTENS_CM, w.LAGE_EINHEIT, w.LAGE_SCHRITT_CM, w.LAGE_STELLEN)
    feld.setSpecialValueText(w.AUTOMATISCH)
    feld.setAccessibleName(name)
    return feld
