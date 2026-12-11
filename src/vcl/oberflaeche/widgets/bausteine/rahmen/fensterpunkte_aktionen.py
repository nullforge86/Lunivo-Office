"""Aktionen der Fensterknöpfe: Schlüssel aus ``fensterknoepfe.json`` → Handlung am Fenster."""
from __future__ import annotations

from PySide6.QtWidgets import QWidget


def umschalten_maximiert(fenster: QWidget) -> None:
    """Fenster maximieren oder wiederherstellen."""
    fenster.showNormal() if fenster.isMaximized() else fenster.showMaximized()


AKTIONEN = {
    "minimieren": lambda fenster: fenster.showMinimized(),
    "maximieren": umschalten_maximiert,
    "schliessen": lambda fenster: fenster.close(),
}
