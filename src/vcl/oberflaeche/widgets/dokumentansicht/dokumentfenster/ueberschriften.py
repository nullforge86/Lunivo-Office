"""Navigationsleiste, Feld Überschriften: Gliederung des Dokuments mit Schrift, Umbruch und Ebenen; Klick springt zur Stelle."""
from __future__ import annotations

from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelRahmen
from PySide6.QtGui import QActionGroup, QFont
from PySide6.QtWidgets import QFrame, QTreeWidget, QTreeWidgetItem
from PySide6.QtCore import Qt
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.navigation_werte import SCHRIFT, TITEL
from writer.funktionen import bearbeiten as _bearbeiten
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_label


class NavigationUeberschriften:
    # ---- Überschriften -----------------------------------------------------------------------------------------------
    """Seite Überschriften der Seitenleiste."""
    def _bau_ueberschriften(self) -> PanelRahmen:
        """Seite aufbauen."""
        m = MenueListe(self)
        m.eintrag("Alle ausklappen", lambda: self.baum.expandAll())
        m.eintrag("Alle einklappen", lambda: self.baum.collapseAll())
        ebene = m.untermenue("Auf Ebene erweitern")
        for n in range(1, 10):
            ebene.eintrag(str(n), lambda n=n: self._ebene(n))
        m.trenner()
        sg = m.untermenue("Schriftgröße")
        grp = QActionGroup(sg); grp.setExclusive(True)
        aktuell = self._einstellung("navigation/schrift", "mittel")
        for key, text, _pt in SCHRIFT:
            sg.eintrag(text, lambda k=key: self._schrift(k), haken=key == aktuell, gruppe=grp)
        self._umbruch = m.eintrag("Lange Überschriften umbrechen",
                                  haken=str(self._einstellung("navigation/umbrechen", "1")) in ("1", "true", "True"))
        self._umbruch.toggled.connect(self._umbrechen)
        r = PanelRahmen(TITEL["ueberschriften"], "settings", m, kopf=self._reiterzeile("ueberschriften"))
        self.baum = QTreeWidget(); self.baum.setHeaderHidden(True); self.baum.setFrameShape(QFrame.NoFrame)
        self.baum.itemClicked.connect(self._klick)
        self.baum.setUniformRowHeights(False)
        self._schrift(aktuell, speichern=False); self._umbrechen(self._umbruch.isChecked(), speichern=False)
        r.inhalt.addWidget(self.baum, 1)
        self.leer = hinweis_label("Dieses Dokument enthält keine Überschriften. Wenden Sie ein Überschriftenformat auf den Text an, damit er hier angezeigt wird.")
        r.inhalt.addWidget(self.leer)
        return r

    def _einstellung(self, key: str, std):
        """Gespeicherte Einstellung lesen."""
        return self.settings.get(key, std) if self.settings is not None else std

    def _merke(self, key: str, wert) -> None:
        """Einstellung speichern."""
        if self.settings is not None:
            self.settings.set(key, wert)

    def _schrift(self, key: str, speichern: bool = True) -> None:
        """Schriftgröße der Gliederung setzen."""
        pt = next((p for k, _t, p in SCHRIFT if k == key), 10.5)
        f = QFont(self.baum.font()); f.setPointSizeF(pt); self.baum.setFont(f)
        if speichern:
            self._merke("navigation/schrift", key)

    def _umbrechen(self, an: bool, speichern: bool = True) -> None:
        """Zeilenumbruch schalten."""
        self.baum.setWordWrap(bool(an))
        self.baum.setTextElideMode(Qt.ElideNone if an else Qt.ElideRight)
        self.baum.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff if an else Qt.ScrollBarAsNeeded)
        if speichern:
            self._merke("navigation/umbrechen", "1" if an else "0")

    def _ebene(self, n: int) -> None:
        """Alles bis zur Ebene ``n`` aufklappen, tiefere Ebenen zuklappen."""
        def lauf(it, tiefe):
            """Einträge bis zur Ebene aufklappen."""
            for i in range(it.childCount()):
                kind = it.child(i)
                kind.setExpanded(tiefe + 1 < n)
                lauf(kind, tiefe + 1)
        wurzel = self.baum.invisibleRootItem()
        for i in range(wurzel.childCount()):
            top = wurzel.child(i); top.setExpanded(n > 1); lauf(top, 1)

    def _ueberschriften(self) -> None:
        """Gliederung neu aufbauen."""
        self.baum.clear()
        ed = self.get_editor()
        if ed is None:
            self.leer.show()
            return
        eltern = {0: self.baum.invisibleRootItem()}
        n = 0
        for pos, lvl, titel in _bearbeiten.ueberschriften(ed.kennung):
            it = QTreeWidgetItem([titel])
            it.setData(0, Qt.UserRole, pos)
            p = eltern.get(lvl - 1) or eltern[max(k for k in eltern if k < lvl)]
            p.addChild(it)
            eltern[lvl] = it
            for k in [k for k in eltern if k > lvl]:
                del eltern[k]
            n += 1
        self.baum.expandAll()
        self.leer.setVisible(n == 0)

    def _klick(self, item, _col) -> None:
        """Zur angeklickten Überschrift springen."""
        ed = self.get_editor()
        if ed is not None:
            pos = item.data(0, Qt.UserRole)
            ed.bereich_waehlen(pos, pos)
            ed.marke_zeigen()
