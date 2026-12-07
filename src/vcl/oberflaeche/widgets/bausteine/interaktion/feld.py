"""Zeilenfeld als Baustein aus Form, Inhalt und Verhalten."""
from __future__ import annotations

from collections.abc import Callable

from PySide6.QtWidgets import QLineEdit, QWidget

from vcl.oberflaeche.widgets.bausteine.interaktion.feld_form import formen
from vcl.oberflaeche.widgets.bausteine.interaktion.feld_inhalt import beschriften
from vcl.oberflaeche.widgets.bausteine.interaktion.feld_verhalten import verbinden


def zeilenfeld(form: str = "standard", text: str = "", *, platzhalter: str = "", name: str = "", nur_lesen: bool = False,
               bei_aenderung: Callable[[str], object] | None = None, bei_eingabe: Callable[[], object] | None = None,
               passwort: bool = False, aktiv: bool = True, eltern: QWidget | None = None) -> QLineEdit:
    """Baustein Eingabezeile aus Form, Inhalt und Verhalten."""
    f = QLineEdit(eltern)
    formen(f, form)
    beschriften(f, text, platzhalter, name)
    verbinden(f, nur_lesen, bei_aenderung, bei_eingabe, passwort, aktiv)
    return f
