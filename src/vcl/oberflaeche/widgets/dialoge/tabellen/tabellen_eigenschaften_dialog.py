"""„Tabelleneigenschaften“ mit den Reitern Tabelle, Zeile, Spalte, Zelle und Alternativtext; jeder Reiter steht in seiner eigenen Datei."""
from __future__ import annotations

from PySide6.QtWidgets import QDialog

from vcl.oberflaeche.widgets.bausteine.felder import AngepassteReiter
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig, spalte
from vcl.oberflaeche.widgets.dialoge.tabellen.eigenschaften_alternativtext import AlternativtextSeite
from vcl.oberflaeche.widgets.dialoge.tabellen.eigenschaften_spalte import SpaltenSeite
from vcl.oberflaeche.widgets.dialoge.tabellen.eigenschaften_tabelle import TabellenSeite
from vcl.oberflaeche.widgets.dialoge.tabellen.eigenschaften_zeile import ZeilenSeite
from vcl.oberflaeche.widgets.dialoge.tabellen.eigenschaften_zelle import ZellenSeite


class TabellenEigenschaftenDialog(PanelFaehig, QDialog):
    """Ändert die Tabelle nicht selbst; der Aufrufer liest ``werte()`` (dieselben Namen wie ``stand``).

    ``stand``: der Stand der Tabelle an der Schreibmarke; ``breiten``/``hoehen``: die vom Layout gemessenen Maße in Bildpunkten;
    ``rahmen``: öffnet „Rahmen und Schattierung“ (``None``: ohne diesen Knopf)."""

    def __init__(self, parent, stand, *, breiten, hoehen, rahmen=None):
        """Baut TabellenEigenschaftenDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Tabelleneigenschaften")
        v = spalte("standard", self)
        self.reiter = AngepassteReiter(); v.addWidget(self.reiter, 1)
        self.spaltenbreiten = list(stand.spaltenbreiten)
        self.tabelle = TabellenSeite(self, stand, rahmen)
        self.zeile = ZeilenSeite(stand, hoehen)
        self.spalte = SpaltenSeite(stand, self.spaltenbreiten, breiten)
        self.zelle = ZellenSeite(self, stand, self.spaltenbreiten, breiten, self.tabelle.polster)
        self.alternativtext = AlternativtextSeite(stand)
        for seite, name in ((self.tabelle, "&Tabelle"), (self.zeile, "Zei&le"), (self.spalte, "&Spalte"), (self.zelle, "&Zelle"),
                            (self.alternativtext, "&Alternativtext")):
            self.reiter.addTab(seite, name)
        self._breitenfeld = None                                     # das Breitenfeld des gezeigten Reiters („Spalte“ oder „Zelle“)
        self.reiter.currentChanged.connect(self._reiter_gewechselt)
        fussleiste(self, v)

    def _reiter_gewechselt(self, _index: int) -> None:
        """Beide Breitenfelder zeigen dieselben Spaltenbreiten: das verlassene merkt, das neue liest."""
        if self._breitenfeld is not None:
            self._breitenfeld.merken()
        seite = self.reiter.currentWidget()
        self._breitenfeld = seite.feld if seite in (self.spalte, self.zelle) else None
        if self._breitenfeld is not None:
            seite.zeigen()

    def werte(self) -> dict:
        """Werte aller Reiter."""
        if self._breitenfeld is not None:
            self._breitenfeld.merken()
        return {**self.tabelle.werte(), **self.zeile.werte(), **self.zelle.werte(), **self.alternativtext.werte(),
                "spaltenbreiten": tuple(self.spaltenbreiten)}
