"""Aktionen für Abschnitte: Abschnittsumbruch einfügen und entfernen, zum vorigen oder nächsten Abschnitt springen, Abschnitt einrichten."""
from __future__ import annotations
from vcl.oberflaeche.widgets.dialoge.seite import PageSetupDialog
from vcl.oberflaeche.widgets.dialoge.dokument import EingabeFenster


class AbschnitteAktionen:
    """Bedienaktionen des Reiters „Abschnitte“."""
    ABSCHNITT_ART = {"NextPage": "naechste", "Continuous": "fortlaufend", "EvenPage": "gerade", "OddPage": "ungerade"}

    def abschnittsumbruch(self, k=None, art="NextPage"):
        """Bedienaktion »abschnittsumbruch«."""
        if not self.ed:
            return
        nr = self.ed.abschnitt_einfuegen(self.ABSCHNITT_ART.get(art, "naechste"))
        self.w.statusBar().showMessage(f"Abschnitt {nr + 1} beginnt hier (Einrichtung wie der vorige; Orientierung, Größe, Ränder gelten für den Abschnitt der Schreibmarke).", 7000)

    def abschnittLoeschen(self, k=None):
        """Bedienaktion »abschnitt Loeschen«."""
        if self.ed:
            ok = self.ed.abschnitt_entfernen()
            self.w.statusBar().showMessage("Abschnittsumbruch entfernt — die beiden Abschnitte sind einer (mit der Einrichtung des früheren)."
                                           if ok else "Das Dokument hat nur einen Abschnitt.", 6000)

    def abschnittVorher(self, k=None):
        """Bedienaktion »abschnitt Vorher«."""
        if self.ed:
            self.ed.abschnitt_gehe(self.ed.abschnitt_nr() - 1)

    def abschnittNaechster(self, k=None):
        """Bedienaktion »abschnitt Naechster«."""
        if self.ed:
            self.ed.abschnitt_gehe(self.ed.abschnitt_nr() + 1)

    def abschnittNavigation(self, k=None):
        """Bedienaktion »abschnitt Navigation«."""
        self.geheZu(k, "Abschnitt")

    def abschnittEinstellungen(self, k=None):
        """Bedienaktion »abschnitt Einstellungen«."""
        t = self.w.current_tab()
        if not t:
            return
        TYPEN = {"naechste": "Nächste Seite", "fortlaufend": "Fortlaufend", "gerade": "Gerade Seite", "ungerade": "Ungerade Seite"}
        e = t.editor
        nr = e.abschnitt_nr()
        d = PageSetupDialog(e.abschnitt_seite(), self.w)
        d.setWindowTitle(f"Abschnitt {nr + 1} einrichten")
        if d.exec():
            e.seiteneinrichtung_geaendert(d.result_page())
        if nr > 0:
            namen = list(TYPEN.values())
            gewaehlt, ok = EingabeFenster.getItem(self.w, f"Abschnitt {nr + 1}", "Der Abschnitt beginnt:", namen, list(TYPEN).index(e.abschnitt_beginn(nr)), False)
            if ok:
                e.abschnitt_beginn_setzen(nr, list(TYPEN)[namen.index(gewaehlt)])
