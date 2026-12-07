"""Haken (Kontrollkästchen) als Baustein aus Form, Inhalt und Verhalten (das Optionsfeld steht im Baustein ``option``)."""
from __future__ import annotations

from collections.abc import Callable

from PySide6.QtWidgets import QCheckBox, QWidget

from vcl.oberflaeche.widgets.bausteine.interaktion.haken_form import formen
from vcl.oberflaeche.widgets.bausteine.interaktion.haken_inhalt import beschriften
from vcl.oberflaeche.widgets.bausteine.interaktion.haken_verhalten import verbinden


def haken(form: str = "standard", text: str = "", *, an: bool = False, aktion: Callable[[bool], object] | None = None, tooltip: str = "",
          name: str = "", aktiv: bool = True, eltern: QWidget | None = None) -> QCheckBox:
    """Baustein Kontrollkästchen."""
    h = QCheckBox(eltern)
    formen(h, form)
    beschriften(h, text, tooltip, name)
    verbinden(h, an, aktion, aktiv)
    return h

