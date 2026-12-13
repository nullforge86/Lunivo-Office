"""Aktionen für Abschnitte: Abschnittsumbruch einfügen und entfernen, Abschnittsnavigationsbereich, Abschnitt einrichten."""
from __future__ import annotations
from vcl.oberflaeche.widgets.dialoge.seite import SeiteEinrichtenDialog
from vcl.oberflaeche.widgets.dialoge.dokument import EingabeFenster


class AbschnitteAktionen:
    """Bedienaktionen für Abschnitte."""
    ABSCHNITT_ART = {"NextPage": "naechste", "Continuous": "fortlaufend", "EvenPage": "gerade", "OddPage": "ungerade"}

    def abschnittsumbruch(self, k=None, art="NextPage"):
        """Bedienaktion »abschnittsumbruch«."""
        if not self.ed:
            return
        nr = self.ed.abschnitt_einfuegen(self.ABSCHNITT_ART.get(art, "naechste"))
        self.w.statusBar().showMessage(f"Abschnitt {nr + 1} beginnt hier (Einrichtung wie der vorige; Orientierung, Größe, Ränder gelten für den Abschnitt der Schreibmarke).", 7000)

    def kann_abschnittLoeschen(self) -> bool:
        """Wie in der Vorlage: grau, solange das Dokument nur einen Abschnitt hat."""
        return bool(self.ed) and self.ed.abschnitte_anzahl() > 1

    def abschnittLoeschen(self, k=None):
        """Bedienaktion »abschnitt Loeschen«."""
        if self.ed:
            ok = self.ed.abschnitt_entfernen()
            self.w.statusBar().showMessage("Abschnittsumbruch entfernt — die beiden Abschnitte sind einer (mit der Einrichtung des früheren)."
                                           if ok else "Das Dokument hat nur einen Abschnitt.", 6000)

    def abschnittNavigation(self, k=None):
        """Abschnittsnavigationsbereich: das Feld „Abschnitte“ der linken Leiste öffnen; steht es schon vorn, schließt der Klick es."""
        if self.an_abschnittNavigation():
            self.w.navigation.hide()
        else:
            self.w.zeige_navigation("abschnitte")

    def an_abschnittNavigation(self) -> bool:
        """Wahr, solange das Feld „Abschnitte“ offen ist."""
        nav = getattr(self.w, "navigation", None)
        return nav is not None and nav.isVisible() and nav.aktuelle_seite == "abschnitte"

    def abschnittEinstellungen(self, k=None):
        """Bedienaktion »abschnitt Einstellungen«."""
        t = self.w.current_tab()
        if not t:
            return
        TYPEN = {"naechste": "Nächste Seite", "fortlaufend": "Fortlaufend", "gerade": "Gerade Seite", "ungerade": "Ungerade Seite"}
        e = t.editor
        nr = e.abschnitt_nr()
        d = SeiteEinrichtenDialog(e.abschnitt_seite(), self.w)
        d.setWindowTitle(f"Abschnitt {nr + 1} einrichten")
        if d.exec():
            e.seiteneinrichtung_geaendert(d.ergebnis())
        if nr > 0:
            namen = list(TYPEN.values())
            gewaehlt, ok = EingabeFenster.getItem(self.w, f"Abschnitt {nr + 1}", "Der Abschnitt beginnt:", namen, list(TYPEN).index(e.abschnitt_beginn(nr)), False)
            if ok:
                e.abschnitt_beginn_setzen(nr, list(TYPEN)[namen.index(gewaehlt)])
