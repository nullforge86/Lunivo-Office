"""Suchen und Ersetzen: zählen, weitersuchen, ersetzen, Treffer hervorheben und der Suchbereich."""
from __future__ import annotations

from writer.funktionen import bearbeiten as G
from PySide6.QtWidgets import QApplication, QComboBox


class SuchenAblauf:
    """Ablauf von Suchen und Ersetzen."""
    def zaehlen(self) -> list[tuple[int, int]]:
        """Treffer zählen."""
        ed = self.get_editor()
        a = self.auftrag()
        if ed is None or a.leer:
            self.treffer.setText("Keine Suchergebnisse")
            if ed is not None:
                ed.suchtreffer_setzen([])
            return []
        if not G.suche_gueltig(a):
            self.treffer.setText("Der Suchtext enthält ungültige Platzhalter.")
            ed.suchtreffer_setzen([])
            return []
        von, bis = self._bereich()
        alle = G.suche_treffer(ed.kennung, a, von, bis)
        ed.suchtreffer_setzen(alle if self.hervorheben else [])
        if not alle:
            self.treffer.setText("Keine Suchergebnisse")
            return alle
        sel = ed.auswahl_grenzen()
        nr = next((i + 1 for i, t in enumerate(alle) if t == sel), 0)
        self.treffer.setText(f"{nr} von {len(alle)}" if nr else f"{len(alle)} Treffer")
        return alle

    def weitersuchen(self, vorherige: bool = False) -> bool:
        """„Weitersuchen“ (in der eingestellten Richtung) oder „Vorherige suchen“ (entgegen). Abwärts und Aufwärts halten am Ende an,
        „Alles“ läuft herum."""
        ed = self.get_editor()
        a = self.auftrag()
        if ed is None or a.leer or not G.suche_gueltig(a):
            return False
        self._merken(self.such_combo)
        richtung = self.richtung.currentData()
        rueck = (richtung == "aufwaerts") != vorherige
        anfang, ende = ed.auswahl_grenzen()           # ohne Auswahl beide die Schreibmarke
        ab = anfang if rueck else ende
        von, bis = self._bereich()
        t = G.suche_naechster(ed.kennung, a, ab, rueck, von, bis, umlauf=richtung == "alles" or self.bereich is not None)
        if t is None:
            self.treffer.setText("Das Ende des Dokuments ist erreicht." if not rueck else "Der Anfang des Dokuments ist erreicht.")
            if not G.suche_treffer(ed.kennung, a, von, bis):
                self.treffer.setText("Keine Suchergebnisse")
            return False
        self._waehle(ed, t)
        ed.marke_zeigen()
        self.zaehlen()
        return True

    @staticmethod
    def _waehle(ed, t) -> None:
        """Treffer auswählen."""
        ed.bereich_waehlen(t[0], t[1])

    def _merken(self, combo: QComboBox) -> None:
        """Suchbegriff in die Liste aufnehmen."""
        t = combo.currentText()
        if t and combo.findText(t) < 0:
            combo.insertItem(0, t)
            combo.setCurrentIndex(0)

    def ersetzen_eins(self) -> None:
        """Aktuellen Treffer ersetzen."""
        ed = self.get_editor()
        a = self.auftrag()
        if ed is None or a.leer:
            return
        self._merken(self.ersatz_combo)
        sel = ed.auswahl_grenzen()
        von, bis = self._bereich()
        if sel[0] != sel[1] and sel in G.suche_treffer(ed.kennung, a, von, bis):
            cf, absatz, stil = self._ersatz_formate()
            roh = G.rohtext(ed.kennung)[sel[0]:sel[1]]
            neu = G.suche_ersatz_text(a,self.ersatzfeld.text(), roh, QApplication.clipboard().text())
            ed.ersetze_roh(sel[0], sel[1], neu, cf, absatz, stil)
        self.weitersuchen(False)

    def ersetzen_alle(self) -> int:
        """Alle Treffer ersetzen."""
        ed = self.get_editor()
        a = self.auftrag()
        if ed is None or a.leer or not G.suche_gueltig(a):
            return 0
        self._merken(self.ersatz_combo)
        cf, absatz, stil = self._ersatz_formate()
        von, bis = self._bereich()
        n = ed.alle_ersetzen_roh(a, self.ersatzfeld.text(), von, bis, cf, absatz, stil, QApplication.clipboard().text())
        self.zaehlen()
        self.treffer.setText(f"{n} Ersetzung(en)" if n else "Keine Suchergebnisse")
        return n

    def _hervorheben(self, an: bool) -> None:
        """Hervorhebung der Treffer schalten."""
        self.hervorheben = an
        self.zaehlen()

    def _suchen_in_fuellen(self) -> None:
        """Menü „Suchen in“ füllen."""
        m = self.suchen_in; m.clear()
        ed = self.get_editor()
        auswahl = ed is not None and ed.hat_auswahl() and self.bereich is None
        if auswahl or self.bereich is not None:                       # wie in der Vorlage nur, wenn etwas markiert ist
            m.eintrag("Aktuelle Auswahl", lambda: self._suchen_in(True), haken=self.bereich is not None)
        m.eintrag("&Hauptdokument", lambda: self._suchen_in(False), haken=self.bereich is None)

    def _suchen_in(self, auswahl: bool) -> None:
        """Wie in der Vorlage: alle Treffer im gewählten Teil finden und zeigen; „Aktuelle Auswahl“ begrenzt auch die weitere Suche."""
        ed = self.get_editor()
        if ed is None:
            return
        if auswahl and self.bereich is None:
            self.bereich = ed.auswahl_grenzen()
        elif not auswahl:
            self.bereich = None
        self.hervorheben = True
        self._optionen_neu()
        alle = self.zaehlen()
        if alle:
            self.treffer.setText(f"{len(alle)} Treffer " + ("in der Auswahl" if self.bereich else "im Dokument"))
