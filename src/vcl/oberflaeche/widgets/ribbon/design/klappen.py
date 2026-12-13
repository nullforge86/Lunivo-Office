"""Klappen (Galerien) des Reiters „Entwurf“ wie in der Vorlage: Designs, Farben, Schriftarten, Effekte."""
from __future__ import annotations

from PySide6.QtCore import QSize

from writer.formatierungswerkzeuge.formatvorlagen import designs, farbschemen, schriftpaare, effekte
from vcl.oberflaeche.widgets.menues.vorschaubilder import design_zeichner, effekt_zeichner, farbreihe_zeichner, schriftpaar_zeichner
from vcl.oberflaeche.widgets.menues.auswahl import RasterAuswahl


class DesignKlappen:
    """Aufklappmenüs des Reiters „Entwurf“."""
    def menue_designsKlappe(self):
        """Klappe der Designs."""
        m = RasterAuswahl(self.w, spalten=4, groesse=QSize(72, 50), hoehe_max=620)
        for name, (schema, paar) in designs().items():
            m.kachel(name, name, design_zeichner(farbschemen()[schema], schriftpaare()[paar][0]))
        m.gewaehlt.connect(lambda n: self.designSetzen(None, n))
        return m

    def menue_farbenKlappe(self):
        """Klappe der Farbschemata."""
        m = RasterAuswahl(self.w, titel="Standardfarbe", spalten=1, groesse=QSize(310, 24), hoehe_max=620)
        for name, farben in farbschemen().items():
            m.kachel(name, name, farbreihe_zeichner(farben, name))
        m.trenner()
        m.fuss("Benutzerdefinierte Farben …", self._farbe_eigen, symbol="farbe")
        m.gewaehlt.connect(lambda n: self.farbschemaSetzen(None, n))
        return m

    def menue_schriftartenKlappe(self):
        """Klappe der Schriftartenpaare. Eigene Paare kennt Lunivo noch nicht; der Fuß der Vorlage bleibt grau."""
        m = RasterAuswahl(self.w, titel="Voreingestellte Stile", spalten=1, groesse=QSize(290, 70), hoehe_max=640)
        for name, (kopf, text) in schriftpaare().items():
            m.kachel(name, f"{name}: Überschriften {kopf}, Text {text}", schriftpaar_zeichner(name, kopf, text))
        m.trenner()
        eigene = m.fuss("Benutzerdefinierte Schriftarten …", lambda: None, symbol="Stil")
        eigene.setEnabled(False)
        eigene.setToolTip("Eigene Schriftartenpaare kennt Lunivo noch nicht.")
        m.gewaehlt.connect(lambda n: self.schriftpaarSetzen(None, n))
        return m

    def menue_effekteKlappe(self):
        """Klappe der Effekte."""
        m = RasterAuswahl(self.w, spalten=4, groesse=QSize(112, 60), beschriftet=True, hoehe_max=640)
        for name, fx in effekte().items():
            m.kachel(name, name, effekt_zeichner(fx))
        m.gewaehlt.connect(lambda n: self.effektSetzen(None, n))
        return m
