"""Die Seite „XML-Struktur“ der rechten Seitenleiste: Erklärung, das Fenster dazu und die am Dokument angefügten Schemas.
Hier wird nur zusammengesetzt: Daten, Teile, Aufbau, Zustand."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.felder import teile_aus_daten
from vcl.oberflaeche.widgets.bausteine.skalierung import lade
from vcl.oberflaeche.widgets.bausteine.zustaende import anordnen
from vcl.oberflaeche.widgets.seitenleisten.bereiche import BereichSeite
from writer.funktionen.seitenbereiche import bereichskatalog

from .aktionen import aktionen
from .zustaende import nachziehen


class XmlPanel(BereichSeite):
    """Bereich XML-Struktur."""
    def __init__(self, fenster, leiste):
        """Baut XmlPanel auf."""
        super().__init__(leiste, bereichskatalog.XML)
        self.fenster = fenster
        self.daten = lade("xml_struktur")
        self.teile = teile_aus_daten(self.daten["seite"], aktionen(self))
        anordnen(self.inhalt, self.daten["seite"]["aufbau"], self.teile)

    def aktualisieren(self) -> None:
        """Anzeige nachführen."""
        nachziehen(self)

    nachziehen = aktualisieren
