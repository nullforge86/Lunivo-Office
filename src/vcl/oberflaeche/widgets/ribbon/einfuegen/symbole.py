"""Einfügen ▸ Symbol und Zahl: Fenster „Symbol“, Klappe mit zuletzt verwendeten und benutzerdefinierten Symbolen, Tastenkombinationen."""
from __future__ import annotations
from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_SYMBOLKLAPPE_KACHEL, SYMBOLKLAPPE_SPALTEN
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.dialoge.einfuegen import SonderzeichenDialog, SymbolDaten, ZahlDialog
from vcl.oberflaeche.widgets.menues.auswahl import RasterAuswahl, textkachel


class EinfuegenSymbole:
    """Befehle „Symbole“ des Reiters „Einfügen“."""
    def sonderzeichen(self, k=None):
        """Fenster „Symbol“ (Weitere Symbole …) in der Seitenleiste; „Einfügen“ setzt das Zeichen an die Schreibmarke."""
        e = self.ed
        if e:
            SonderzeichenDialog(self.w, e.klartext_einfuegen, self._symbol_daten(), bei_tasten=self.symbol_tasten_anwenden).exec()

    def _symbol_daten(self):
        """Die eine Datenbasis von Klappe und Fenster „Symbol“: zuletzt verwendet, benutzerdefinierte Liste, Tastenkombinationen."""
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
        """Symbol wie in der Vorlage: zuletzt verwendete und benutzerdefinierte Symbole als Kacheln, darunter nach einer Linie
        „Weitere Symbole …“ und „Zahl“ mit Symbol. Die zuletzt verwendeten werden bei jedem Aufklappen neu gesetzt (das Menü entsteht nur einmal)."""
        from PySide6.QtCore import QSize
        tipp = _t("symbol.klappe.einfuegen_tipp")
        m = RasterAuswahl(self.w, titel=_t("symbol.klappe.zuletzt"), spalten=SYMBOLKLAPPE_SPALTEN, groesse=QSize(*GROESSE_SYMBOLKLAPPE_KACHEL))
        for i in range(self.ZULETZT_ANZAHL):
            m.kachel(f"zuletzt{i}")
        m.abschnitt(_t("symbol.klappe.benutzer"))
        m.kacheln([(z, tipp.format(z), textkachel(z)) for z in self._symbol_daten().sichtbar()])
        m.trenner()
        m.fuss(_t("symbol.klappe.weitere"), self.sonderzeichen, symbol="omega")
        m.fuss(_t("symbol.klappe.zahl"), self.zahl, symbol="zahl")
        for b in m.knoepfe.values():
            b.setCheckable(False)
        if not hasattr(self, "_symbol_kuerzel"):
            self.symbol_tasten_anwenden()                        # Tastenkombinationen der Symbole gelten ab dem ersten Öffnen der Klappe
        belegt: dict[str, str] = {}

        def auffrischen():
            """Zuletzt verwendete Symbole zeigen."""
            zuletzt = self._symbole_zuletzt()
            belegt.clear()
            for i in range(self.ZULETZT_ANZAHL):
                schl = f"zuletzt{i}"
                z = zuletzt[i] if i < len(zuletzt) else ""
                m.knoepfe[schl].setVisible(bool(z))
                if z:
                    belegt[schl] = z
                    m.bild_setzen(schl, textkachel(z), tipp.format(z))
        m.aboutToShow.connect(auffrischen)
        m.gewaehlt.connect(lambda schl: self._symbol_einfuegen(belegt.get(schl, schl)))
        auffrischen()
        return m

    def _symbole_zuletzt(self) -> list[str]:
        """Zuletzt verwendete Symbole."""
        return self._symbol_daten().zuletzt()

    def _symbol_merken(self, z: str) -> None:
        """Symbol als verwendet merken."""
        self._symbol_daten().merken(z)

    def _symbol_einfuegen(self, z: str) -> None:
        """Symbol einfügen."""
        if self.ed:
            self.ed.klartext_einfuegen(z)
            self._symbol_merken(z)

    def symbol(self, k=None):
        """Bedienaktion »symbol«."""
        self._popup(self.menue_symbolKlappe())

    def zahl(self, k=None):
        """Bedienaktion »zahl«."""
        if not self.ed:
            return
        d = ZahlDialog(self.w)
        if d.exec():
            self.ed.klartext_einfuegen(d.ergebnis())
