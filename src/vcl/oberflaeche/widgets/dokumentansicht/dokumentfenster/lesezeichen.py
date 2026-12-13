"""Navigationsleiste, Feld Lesezeichen wie in der Vorlage: oben „Nach Name sortieren“ und „Nach Position sortieren“, darunter die Lesezeichen
des Dokuments; ein Klick springt zum Lesezeichen. Die Lesezeichen liefert das Framework über die Verweisbefehle des Writers."""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QListWidget, QListWidgetItem

import writer.referenzwerkzeuge.steuerung as RW
from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_PANELKNOPF
from vcl.oberflaeche.widgets.bausteine.interaktion import werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelRahmen, reihe as _reihe
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.navigation_werte import TITEL


class NavigationLesezeichen:
    """Seite Lesezeichen der Seitenleiste."""
    def _bau_lesezeichen(self) -> PanelRahmen:
        """Seite aufbauen."""
        r = PanelRahmen(TITEL["lesezeichen"], kopf=self._reiterzeile("lesezeichen"))
        self._lz_sortierung = "name"
        self._lz_knoepfe = {}
        leiste = _reihe("eng")
        for art, sym, tipp in (("name", "arrow-down-a-z", "Nach Name sortieren"), ("position", "arrow-down-wide-narrow", "Nach Position sortieren")):
            b = werkzeugknopf("fest", symbol=sym, tooltip=tipp, name=tipp, groesse=GROESSE_PANELKNOPF, flach=False, umschaltbar=True,
                              an=art == self._lz_sortierung, aktion=lambda a=art: self._lesezeichen_sortieren(a))
            leiste.addWidget(b)
            self._lz_knoepfe[art] = b
        leiste.addStretch(1)
        r.inhalt.addLayout(leiste)
        self.lz_liste = QListWidget(); self.lz_liste.setFrameShape(QFrame.NoFrame)
        self.lz_liste.itemClicked.connect(self._lesezeichen_gehe)
        r.inhalt.addWidget(self.lz_liste, 1)
        return r

    def _lesezeichen_sortieren(self, art: str) -> None:
        """Sortierung wählen; der gewählte Knopf bleibt gedrückt."""
        self._lz_sortierung = art
        for a, b in self._lz_knoepfe.items():
            b.setChecked(a == art)
        self._lesezeichen()

    def _lesezeichen(self) -> None:
        """Liste neu füllen, solange das Feld vorn steht."""
        if self.aktuelle_seite != "lesezeichen":
            return
        self.lz_liste.clear()
        ed = self.get_editor()
        if ed is None:
            return
        marken = RW.verweise_befehle(ed.kennung).textmarken_liste(versteckte=False)
        schluessel = (lambda m: m.name.casefold()) if self._lz_sortierung == "name" else (lambda m: (m.von, m.name.casefold()))
        for m in sorted(marken, key=schluessel):
            it = QListWidgetItem(m.name); it.setData(Qt.UserRole, m.name)
            self.lz_liste.addItem(it)

    def _lesezeichen_gehe(self, item) -> None:
        """Zum angeklickten Lesezeichen springen."""
        ed = self.get_editor()
        if ed is not None and RW.verweise_befehle(ed.kennung).lesezeichen_gehe(item.data(Qt.UserRole)):
            ed.marke_zeigen()
            ed.fokus_setzen()
