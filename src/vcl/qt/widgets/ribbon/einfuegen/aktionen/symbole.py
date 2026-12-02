"""Einfügen ▸ Symbol und Zahl: Fenster „Symbol“, Klappe mit zuletzt verwendeten und benutzerdefinierten Symbolen, Tastenkombinationen."""
from __future__ import annotations


class EinfuegenSymbole:
    def sonderzeichen(self, k=None):
        """Fenster „Symbol“ (Weitere Symbole …) in der Seitenleiste; „Einfügen“ setzt das Zeichen an die Schreibmarke."""
        from vcl.qt.widgets.dialoge.einfuegen import SonderzeichenDialog
        e = self.ed
        if e:
            SonderzeichenDialog(self.w, e.klartext_einfuegen, self._symbol_daten(), bei_tasten=self.symbol_tasten_anwenden).exec()

    def _symbol_daten(self):
        """Die eine Datenbasis von Klappe und Fenster „Symbol“: zuletzt verwendet, benutzerdefinierte Liste, Tastenkombinationen."""
        from vcl.qt.widgets.dialoge.einfuegen import SymbolDaten
        return SymbolDaten(self.w.settings, self.BENUTZER_SYMBOLE, self.ZULETZT_ANZAHL)

    def symbol_tasten_anwenden(self) -> None:
        """Tastenkombinationen der benutzerdefinierten Symbole als Kürzel des Hauptfensters setzen (alte werden ersetzt)."""
        from PySide6.QtGui import QKeySequence, QShortcut
        for sc in getattr(self, "_symbol_kuerzel", []):
            sc.setEnabled(False); sc.deleteLater()
        self._symbol_kuerzel = []
        daten = self._symbol_daten()
        sichtbar = set(daten.sichtbar())
        for z, t in daten.tasten().items():
            if z in sichtbar and t:
                sc = QShortcut(QKeySequence(t), self.w)
                sc.activated.connect(lambda z=z: self._symbol_einfuegen(z))
                self._symbol_kuerzel.append(sc)

    def menue_symbolKlappe(self):
        """Symbol wie in der Vorlage: zuletzt verwendete und benutzerdefinierte Symbole als Kacheln, darunter „Weitere Symbole …“.
        Die zuletzt verwendeten werden bei jedem Aufklappen neu gesetzt (das Menü entsteht nur einmal)."""
        from PySide6.QtCore import QSize
        from vcl.qt.widgets.menues.dropdown.auswahl import RasterAuswahl, textkachel
        m = RasterAuswahl(self.w, titel="Aktuell verwendete Symbole:", spalten=12, groesse=QSize(24, 24))
        for i in range(self.ZULETZT_ANZAHL):
            m.kachel(f"zuletzt{i}")
        m.abschnitt("Benutzerdefinierte Symbole:")
        m.kacheln([(z, f"„{z}“ einfügen", textkachel(z)) for z in self._symbol_daten().sichtbar()])
        m.fuss("Weitere Symbole …", self.sonderzeichen)
        for b in m.knoepfe.values():
            b.setCheckable(False)
        if not hasattr(self, "_symbol_kuerzel"):
            self.symbol_tasten_anwenden()                        # Tastenkombinationen der Symbole gelten ab dem ersten Öffnen der Klappe
        belegt: dict[str, str] = {}

        def auffrischen():
            zuletzt = self._symbole_zuletzt()
            belegt.clear()
            for i in range(self.ZULETZT_ANZAHL):
                schl = f"zuletzt{i}"
                z = zuletzt[i] if i < len(zuletzt) else ""
                m.knoepfe[schl].setVisible(bool(z))
                if z:
                    belegt[schl] = z
                    m.bild_setzen(schl, textkachel(z), f"„{z}“ einfügen")
        m.aboutToShow.connect(auffrischen)
        m.gewaehlt.connect(lambda schl: self._symbol_einfuegen(belegt.get(schl, schl)))
        auffrischen()
        return m

    def _symbole_zuletzt(self) -> list[str]:
        return self._symbol_daten().zuletzt()

    def _symbol_merken(self, z: str) -> None:
        self._symbol_daten().merken(z)

    def _symbol_einfuegen(self, z: str) -> None:
        if self.ed:
            self.ed.klartext_einfuegen(z)
            self._symbol_merken(z)

    def symbol(self, k=None):
        self._popup(self.menue_symbolKlappe())

    def zahl(self, k=None):
        if not self.ed:
            return
        from vcl.qt.widgets.dialoge.einfuegen import ZahlDialog
        d = ZahlDialog(self.w)
        if d.exec():
            self.ed.klartext_einfuegen(d.ergebnis())
