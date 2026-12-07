"""Fenster „Zellenoptionen“ (Tabelleneigenschaften ▸ Zelle ▸ Optionen): eigene Zellenbegrenzungen oder wie die ganze Tabelle."""
from __future__ import annotations

from PySide6.QtWidgets import QDialog

from vcl.oberflaeche.widgets.bausteine.interaktion import haken_haken as haken
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, PanelFaehig, abschnittstitel, spalte
from vcl.oberflaeche.widgets.dialoge.tabellen.masse import laengenfeld, lies_px

_SEITEN = ("Oben", "Unten", "Links", "Rechts")


class ZellenoptionenDialog(PanelFaehig, QDialog):
    """``raender``: (oben, unten, links, rechts) in Bildpunkten oder ``None`` (wie die ganze Tabelle mit ``polster``)."""

    def __init__(self, parent, raender, polster: float):
        """Baut ZellenoptionenDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Zellenoptionen")
        self._start = tuple(raender) if raender is not None else (polster,) * len(_SEITEN)
        v = spalte("standard", self)
        g = FormularGitter()
        g.breit(abschnittstitel("Zellenbegrenzungen"))
        self.wie_tabelle = haken("standard", "&Wie gesamte Tabelle", an=raender is None, aktion=lambda _an: self._aktiv())
        g.breit(self.wie_tabelle)
        self.felder = [laengenfeld(px) for px in self._start]
        for name, feld in zip(_SEITEN, self.felder):
            g.zeile(name, feld)
        v.addLayout(g)
        v.addStretch(1)
        fussleiste(self, v)
        self._aktiv()

    def _aktiv(self) -> None:
        """Randfelder freigeben."""
        for feld in self.felder:
            feld.setEnabled(not self.wie_tabelle.isChecked())

    def werte(self):
        """Zellränder; ``None``, wenn wie die Tabelle."""
        if self.wie_tabelle.isChecked():
            return None
        return tuple(lies_px(f, alt) for f, alt in zip(self.felder, self._start))
