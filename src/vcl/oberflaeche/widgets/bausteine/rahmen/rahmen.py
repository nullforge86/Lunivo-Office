"""Rahmen als Baustein aus Form, Inhalt und Verhalten.

    rahmen("flach", karte="nutzer")                 # Karte der Art „nutzer“ ohne eigenen Rahmenstrich
    rahmen("panel", name="sfPfad")                  # Kasten mit Rahmen des Themas
    rahmen("linie_waagerecht")                      # Trennlinie"""
from __future__ import annotations

from PySide6.QtWidgets import QFrame, QWidget

from vcl.oberflaeche.widgets.bausteine.rahmen.rahmen_form import formen
from vcl.oberflaeche.widgets.bausteine.rahmen.rahmen_inhalt import beschriften
from vcl.oberflaeche.widgets.bausteine.rahmen.rahmen_verhalten import verbinden


def rahmen(form: str = "flach", *, karte: str = "", name: str = "", sichtbar: bool = True, eigenschaften: dict[str, object] | None = None,
           eltern: QWidget | None = None) -> QFrame:
    """Baustein Rahmen."""
    r = QFrame(eltern)
    formen(r, form)
    beschriften(r, name, karte)
    verbinden(r, sichtbar, eigenschaften)
    return r
