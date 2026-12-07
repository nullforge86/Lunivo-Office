"""Dialog „Quelle“: Typ und Angaben einer Literaturquelle eingeben oder ändern."""
from __future__ import annotations

from PySide6.QtWidgets import QDialog

from writer.anbindung import quellentypen
from vcl.oberflaeche.widgets.bausteine.rahmen import knopfzeile
from vcl.oberflaeche.widgets.bausteine.interaktion import zeilenfeld
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig


class QuelleDialog(PanelFaehig, QDialog):
    """Dialog zum Erfassen einer Literaturquelle."""
    FELDER = [("autor", "Autor(en) — „Nachname, Vorname; …“"), ("titel", "Titel"), ("jahr", "Jahr"), ("verlag", "Verlag"),
              ("ort", "Ort"), ("url", "Adresse (URL)")]

    def __init__(self, parent, q=None):
        """``q``: die zu ändernde Quelle (aus ``quellen()``); ohne sie ein leeres Fenster für eine neue."""
        super().__init__(parent)
        self.setWindowTitle("Quelle")
        f = FormularGitter(self)
        self.typ = Auswahlfeld(); self.typ.addItems(list(quellentypen())); self.typ.setCurrentText((q.typ if q else "") or "Buch")
        f.zeile("Typ", self.typ)
        self.eingaben = {}
        for k, t in self.FELDER:
            e = zeilenfeld("frei", getattr(q, k) if q else ""); self.eingaben[k] = e; f.zeile(t, e)
        f.breit(knopfzeile(self))

    def ergebnis(self) -> dict:
        """Angaben der Quelle."""
        d = {k: e.text().strip() for k, e in self.eingaben.items()}
        d["typ"] = self.typ.currentText()
        return d
