"""Dialog für Texteffekte."""
from __future__ import annotations
from vcl.oberflaeche.widgets.bausteine.zustaende import spalte as _spalte
from PySide6.QtWidgets import QDialog
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig
from vcl.oberflaeche.widgets.bausteine.abstaende import HOEHE_TEXTEFFEKT_KNOPFZEILE, HOEHE_TEXTEFFEKT_MIN
from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_FENSTER_TEXTEFFEKT
from vcl.oberflaeche.widgets.dialoge.formatierung.texteffekt_panel import TexteffektPanel


class TexteffektDialog(PanelFaehig, QDialog):
    """Das Fenster „Texteffekte formatieren“: das Panel mit „OK“ (wie in der Vorlage; das Schließen-Kreuz bricht ab). Felder des Panels sind hier erreichbar."""

    def __init__(self, parent=None, werte: dict | None = None):
        """Baut TexteffektDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Texteffekte formatieren")
        v = _spalte("standard", self)
        self.panel = TexteffektPanel(self, werte)
        v.addWidget(self.panel, 1)
        self.resize(*GROESSE_FENSTER_TEXTEFFEKT)
        fussleiste(self, v, nur_ok=True)

    def passe_an(self, breite: int, hoehe: int) -> None:
        """Die Seite nimmt die ganze Höhe der Seitenleiste: die Abschnitte rollen sonst in einem winzigen Streifen."""
        self.setMinimumHeight(max(HOEHE_TEXTEFFEKT_MIN, hoehe - HOEHE_TEXTEFFEKT_KNOPFZEILE))                       # abzüglich Knopfzeile

    def __getattr__(self, name: str):
        """Zugriffe an das Panel weiterreichen."""
        if name == "panel":                                  # noch nicht gebaut: kein Umweg über das Panel
            raise AttributeError(name)
        return getattr(self.panel, name)
