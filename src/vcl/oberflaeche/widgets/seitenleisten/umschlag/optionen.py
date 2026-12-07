"""Das Fenster „Umschlagoptionen“ mit den Reitern „Umschlagoptionen“ (Format, Schriftart und Lage beider Anschriften, Vorschau) und „Druckoptionen“.
Es arbeitet auf einer Kopie der Eingaben; erst „OK“ übernimmt sie."""
from __future__ import annotations

import dataclasses

from PySide6.QtWidgets import QDialog, QWidget

from vcl.oberflaeche.widgets.bausteine.abstaende import HOEHE_UMSCHLAG_VORSCHAU_KLEIN
from vcl.oberflaeche.widgets.bausteine.felder import AngepassteReiter
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.rahmen import knopfzeile
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, PanelFaehig, abschnittstitel, spalte
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld
from writer.funktionen.umschlag import UmschlagEingaben, umschlagaktionen, umschlagwerte as w

from .bilder import umschlag_vorschau
from .druckoptionen import DruckoptionenSeite
from .felder import lage_feld
from .schrift import schrift_waehlen

ANSCHRIFTEN = (("empfaenger", "Empfänger(adresse)"), ("absender", "Absenderadresse"))


class UmschlagOptionenDialog(PanelFaehig, QDialog):
    """Dialog der Umschlagoptionen."""
    def __init__(self, parent, fenster, eingaben: UmschlagEingaben, merker: dict):
        """Baut UmschlagOptionenDialog auf."""
        super().__init__(parent)
        self.setWindowTitle(w.OPTIONEN_TITEL)
        self.fenster, self.merker = fenster, dict(merker)
        self.e = dataclasses.replace(eingaben)
        v = spalte("fenster", self)
        self.reiter = AngepassteReiter(); v.addWidget(self.reiter, 1)
        self.reiter.addTab(self._umschlagseite(), "Umschlagoptionen")
        self.druck = DruckoptionenSeite(self.e)
        self.reiter.addTab(self.druck, "Druckoptionen")
        v.addWidget(knopfzeile(self))

    def _umschlagseite(self) -> QWidget:
        """Reiter Umschlag."""
        seite = QWidget(); f = FormularGitter(seite)
        self.format = Auswahlfeld(); self.format.addItems(list(umschlagaktionen.formate())); self.format.setCurrentText(self.e.format_name)
        f.reihe(("Umschlagformat:", self.format))
        self.format.currentTextChanged.connect(lambda t: self._setzen("format_name", t))
        for wer, titel in ANSCHRIFTEN:
            f.breit(abschnittstitel(titel))
            f.breit(knopf("standard", "Schriftart …", name=f"Schriftart {titel}", aktion=lambda wer=wer: self._schrift(wer)))
            paare = []
            for art, text in (("links", "Von links:"), ("oben", "Von oben:")):
                feld = lage_feld(getattr(self.e, f"{wer}_{art}_cm"), f"{titel} {text}")
                feld.valueChanged.connect(lambda wert, n=f"{wer}_{art}_cm": self._setzen(n, wert))
                paare.append((text, feld))
            f.reihe(*paare)
        f.breit(abschnittstitel("Vorschau"))
        self.vorschau = umschlag_vorschau(lambda: self.e, HOEHE_UMSCHLAG_VORSCHAU_KLEIN)
        f.breit(self.vorschau)
        return seite

    def _setzen(self, name: str, wert) -> None:
        """Wert setzen und Vorschau erneuern."""
        setattr(self.e, name, wert)
        self.vorschau.update()

    def _schrift(self, wer: str) -> None:
        """Schrift wählen."""
        schrift_waehlen(self, self.fenster, self.e, self.merker, wer)

    def ergebnis(self) -> UmschlagEingaben:
        """Eingestellte Werte."""
        self.druck.uebernehmen()
        return self.e
