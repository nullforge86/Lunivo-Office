"""Tür des Pakets ``vcl.oberflaeche.widgets.dialoge.optionen``: Optionen des Programms und Anpassen der Oberfläche (Register, Schnellzugriff). Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .oberflaeche_dialoge import OberflaecheDialog, RegisterAnpassenDialog, SchnellzugriffDialog
from .optionen import OptionenAnsicht, OptionenDialog

__all__ = ["OberflaecheDialog", "OptionenAnsicht", "OptionenDialog", "RegisterAnpassenDialog", "SchnellzugriffDialog"]
