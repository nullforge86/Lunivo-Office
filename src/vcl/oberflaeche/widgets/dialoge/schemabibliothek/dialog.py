"""„Schemabibliothek“: die bekannten XML-Schemas verwalten. Hier wird nur zusammengesetzt: Daten, Aktionen, Teile, Zustand.

    d = SchemabibliothekDialog(parent, bibliothek)      # if d.exec(): d.bibliothek → die neue Liste

Das Fenster ändert weder Einstellungen noch Dokument."""
from __future__ import annotations

from PySide6.QtWidgets import QDialog

from vcl.oberflaeche.widgets.bausteine.felder import teile_aus_daten
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig, anordnen, spalte

from .aktionen import aktionen
from .zustaende import fuellen, nachziehen


class SchemabibliothekDialog(PanelFaehig, QDialog):
    """Dialog der Schemabibliothek."""
    def __init__(self, parent=None, bibliothek: tuple = ()):
        """Baut SchemabibliothekDialog auf."""
        super().__init__(parent)
        self.daten = lade("xml_struktur")
        eigen = self.daten["bibliothek"]
        self.setWindowTitle(_t(eigen["titel"]))
        self.bibliothek = tuple(bibliothek)
        v = spalte("panel", self)
        self.teile = teile_aus_daten(eigen, aktionen(self))
        anordnen(v, eigen["aufbau"], self.teile)
        fussleiste(self, v, ok_text=_t(eigen["bestaetigen"]))
        self.teile["schemas"].currentItemChanged.connect(lambda *_: nachziehen(self))
        fuellen(self)
