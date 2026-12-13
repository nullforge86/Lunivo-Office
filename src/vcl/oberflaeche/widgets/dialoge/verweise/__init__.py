"""Fenster der Funktion „Verweise“. Tür des Pakets: Aufrufer außerhalb des Pakets importieren die hier genannten Namen von hier."""
from __future__ import annotations

from .beschriftung_aufbau import formular as formular_aus_daten, teile as teile_aus_fensterdaten
from .beschriftung_dialog import BeschriftungDialog
from .indexeintrag_dialog import IndexeintragDialog
from .indizes_dialog import IndizesDialog
from .inhaltsverzeichnis_dialog import InhaltsverzeichnisDialog
from .quelle_dialog import QuelleDialog
from .quellen_dialog import QuellenDialog
from .querverweis_dialog import QuerverweisDialog
from .textmarke_dialog import TextmarkeDialog

__all__ = ["BeschriftungDialog", "IndexeintragDialog", "IndizesDialog", "InhaltsverzeichnisDialog", "QuelleDialog", "QuellenDialog", "QuerverweisDialog", "TextmarkeDialog",
           "formular_aus_daten", "teile_aus_fensterdaten"]
