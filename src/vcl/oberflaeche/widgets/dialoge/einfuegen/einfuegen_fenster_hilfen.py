"""Einfuegen fenster hilfen: aus ``vcl.oberflaeche.widgets.dialoge.einfuegen.einfuegen_fenster`` herausgelöst."""
from __future__ import annotations
from PySide6.QtWidgets import QLabel


def _titel(text: str, feld) -> QLabel:
    """Beschriftung mit zugehörigem Feld."""
    t = QLabel(text); t.setBuddy(feld)
    return t
