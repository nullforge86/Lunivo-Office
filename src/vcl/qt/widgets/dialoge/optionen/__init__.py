"""Tür des Pakets ``vcl.qt.widgets.dialoge.optionen``: Optionen des Programms und Anpassen der Oberfläche (Register, Schnellzugriff). Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .oberflaeche_dialoge import IMMER, OberflaecheDialog, RegisterAnpassenDialog, SchnellzugriffDialog
from .oberflaeche_dialoge_hilfen import erklaer_satz, lade_json
from .optionen import OptionenAnsicht, OptionenDialog

__all__ = ["IMMER", "OberflaecheDialog", "OptionenAnsicht", "OptionenDialog", "RegisterAnpassenDialog", "SchnellzugriffDialog", "erklaer_satz", "lade_json"]
