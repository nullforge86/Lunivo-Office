"""Aktionen der Knöpfe im Reiter „Diagrammtools“: ruft die Befehle des Frameworks auf und stellt ihm das gewählte Diagramm bereit."""
from __future__ import annotations

from vcl.oberflaeche.widgets.ribbon.diagramm.anzeige import DiagrammAnzeige


class DiagrammAktionen:
    """Bedienaktionen des Reiters „Diagramm“."""
    def _dg_anzeige(self) -> DiagrammAnzeige | None:
        """Das gewählte Diagramm des aktuellen Editors für das Framework (``None`` ohne Dokument)."""
        return DiagrammAnzeige(self.ed, self.w.band.aktualisieren) if self.ed else None

    def diagrammDatenBearbeiten(self, k=None):
        """„Daten bearbeiten“: Rubriken und Datenreihen im Tabellenprogramm des Rechners öffnen (wie in der Vorlage); jedes Speichern dort
        übernimmt sie ins Diagramm. Ohne Tabellenprogramm öffnet die eingebaute Datentabelle."""
        if not self.diagrammDatenExtern():
            self._dg_daten_eingebaut()

    def diagrammDatenAuswaehlen(self, k=None):
        """„Daten auswählen“: öffnet wie in der Vorlage dieselbe Tabelle wie „Daten bearbeiten“."""
        self.diagrammDatenBearbeiten(k)

    def _dg_daten_eingebaut(self) -> None:
        """Die eingebaute Datentabelle (Rückfall ohne Tabellenprogramm und ohne gewähltes Diagramm: dort erscheint der Hinweis)."""
        super().diagrammDatenBearbeiten()

    def diagrammTypSetzen(self, k=None, untertyp=None):
        """Die Diagrammart direkt setzen (``diagrammTypSetzen:["ring"]``), für Typ-Knöpfe ohne Untertypen."""
        fw = self._dfw()
        if fw is not None:
            fw.typ_setzen(untertyp)
