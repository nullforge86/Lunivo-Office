"""„Formatvorlagen und Add-Ins“: Dokumentvorlage anfügen und XML-Schemas an das Dokument anfügen. Hier wird nur zusammengesetzt.

    d = VorlagenAddinsDialog(parent, vorlage, bibliothek, angefuegt)
    if d.exec(): d.vorlage_neu, d.bibliothek, d.angefuegt()

Das Fenster ändert weder Einstellungen noch Dokument."""
from __future__ import annotations

from PySide6.QtWidgets import QDialog, QTabWidget, QWidget

from vcl.oberflaeche.widgets.bausteine.felder import teile_aus_daten
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig, anordnen, spalte

from .aktionen import aktionen
from .zustaende import angaben_zeigen, angefuegte, fuellen, haken, vorlage_zeigen


class VorlagenAddinsDialog(PanelFaehig, QDialog):
    """Dialog Vorlagen und Add-Ins."""
    def __init__(self, parent=None, vorlage: str = "", bibliothek: tuple = (), angefuegt: tuple = ()):
        """Baut VorlagenAddinsDialog auf."""
        super().__init__(parent)
        self.daten = lade("xml_struktur")
        eigen = self.daten["addins"]
        self.setWindowTitle(_t(eigen["titel"]))
        self.vorlage_neu = ""                       # Pfad, sobald „Anfügen …“ eine Datei gewählt hat
        self.bibliothek = tuple(bibliothek)
        self.angehakt = set(angefuegt)
        v = spalte("panel", self)
        self.teile = teile_aus_daten(eigen, aktionen(self))
        reiter = QTabWidget()
        for blatt in eigen["reiter"]:
            seite = QWidget()
            anordnen(spalte("panel", seite), blatt["aufbau"], self.teile)
            reiter.addTab(seite, _t(blatt["text"]))
        v.addWidget(reiter, 1)
        fussleiste(self, v)
        self.teile["schemas"].currentItemChanged.connect(lambda *_: angaben_zeigen(self))
        self.teile["schemas"].itemChanged.connect(lambda eintrag: haken(self, eintrag))
        vorlage_zeigen(self, vorlage)
        fuellen(self)

    def angefuegt(self) -> tuple[str, ...]:
        """Angefügte Schemata."""
        return angefuegte(self)
