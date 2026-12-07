"""Anzeige-Port für Befehle am gewählten Diagramm: Was die Oberfläche dem Framework dafür zur Verfügung stellt.

Die Oberfläche setzt diesen Vertrag um; das Framework kennt nur diese Schnittstelle und nie die Oberfläche. Die Daten des Diagramms gehen als
Kopie hinaus (Art, Titel, Rubriken, Reihen, Elemente …); geändert wird nur über ``diagramm_aendern``."""
from __future__ import annotations

from collections.abc import Mapping
from typing import Protocol


class DiagrammPort(Protocol):
    """Vertrag der Oberfläche für das gewählte Diagramm."""
    def diagramm_daten(self) -> Mapping | None:
        """Kopie der Daten des gewählten Diagramms; ``None``, wenn kein Diagramm gewählt ist."""

    def diagramm_aendern(self, aenderung: Mapping) -> bool:
        """Die genannten Angaben des gewählten Diagramms setzen (``None`` entfernt eine Angabe) und es neu zeichnen. → ob es ein Diagramm gab."""
