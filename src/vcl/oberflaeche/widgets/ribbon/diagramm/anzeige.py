"""Der ``DiagrammPort`` der Oberfläche: gibt dem Framework die Daten des gewählten Diagramms und übernimmt dessen Änderungen.

Setzt den Vertrag ``framework.schnittstellen.DiagrammPort`` strukturell um; gelesen und geändert wird über die freien Objekte des Editors."""
from __future__ import annotations

from collections.abc import Callable, Mapping

from vcl.oberflaeche.widgets.objektwerkzeuge.freiobjekte import daten_lesen, aendern_aus_frei_objekt

ART = "diagramm"


class DiagrammAnzeige:
    """Zugriff auf das gewählte Diagramm."""
    def __init__(self, editor, nach_aenderung: Callable[[], None]):
        """``nach_aenderung``: läuft nach jeder übernommenen Änderung (das Band frischt seine Zustände auf)."""
        self._editor = editor
        self._nach_aenderung = nach_aenderung

    def diagramm_daten(self) -> Mapping | None:
        """Daten des Diagramms."""
        return daten_lesen(self._editor, ART)

    def diagramm_aendern(self, aenderung: Mapping) -> bool:
        """Diagramm ändern."""
        if not aendern_aus_frei_objekt(self._editor, ART, **dict(aenderung)):
            return False
        self._nach_aenderung()
        return True
