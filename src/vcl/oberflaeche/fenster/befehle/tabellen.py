"""Befehle: Kontext-Reiter „Tabellentools“, Aufbau: Zeilen/Spalten einfügen und löschen, Zellen verbinden, Tabelle nach Zeilen teilen
(Eigenschaften, Zellen teilen, Formel, Sortieren, Auswählen: ``vcl/oberflaeche/widgets/ribbon/tabellentools``).

Ein Baustein von ``KontextBefehle`` (``vcl/oberflaeche/fenster/befehle/kontextreiter/kontext.py``) und damit von ``Befehle`` (siehe ``kern/befehlsliste.py``)."""
from __future__ import annotations

from vcl.oberflaeche.widgets.dialoge.dokument import EingabeFenster
from vcl.oberflaeche.widgets.tabellenwerkzeuge import GRUPPEN
import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe


class TabellenBefehle:
    # ==== Tabellentools (Kontext) ===================================================================================================
    def _tab(self):
        e = self.ed
        if not e:
            return None, None
        t = None if e.nur_lesen() else e.tabelle_an_marke()               # im Nur-Lesen-Modus gibt es keine Tabelle zum Ändern
        return (e, t) if t else (e, None)

    def tabelleZeileOben(self, k=None):
        e, t = self._tab()
        if t: e.tabelle_aktion("zeile_oben")

    def tabelleZeileUnten(self, k=None):
        e, t = self._tab()
        if t: e.tabelle_aktion("zeile_unten")

    def tabelleSpalteLinks(self, k=None):
        e, t = self._tab()
        if t: e.tabelle_aktion("spalte_links")

    def tabelleSpalteRechts(self, k=None):
        e, t = self._tab()
        if t: e.tabelle_aktion("spalte_rechts")

    def tabelleZeileLoeschen(self, k=None):
        e, t = self._tab()
        if t: e.tabelle_aktion("zeile_loeschen")

    def tabelleSpalteLoeschen(self, k=None):
        e, t = self._tab()
        if t: e.tabelle_aktion("spalte_loeschen")

    def tabelleLoeschen(self, k=None):
        e, t = self._tab()
        if t: e.tabelle_aktion("tabelle_loeschen")

    _ZELLEN_LOESCHEN = {"Ganze Zeile löschen": "zeile", "Ganze Spalte löschen": "spalte"}

    def tabelleZellenLoeschen(self, k=None):
        """Löschen ▸ Zellen löschen …: ganze Zeile oder Spalte der Zelle."""
        e, t = self._tab()
        if not t:
            return
        n, ok = EingabeFenster.getItem(self.w, "Zellen löschen", "Löschen:", list(self._ZELLEN_LOESCHEN), 0, False)
        if ok:
            e.tabelle_aktion("zeile_loeschen" if self._ZELLEN_LOESCHEN[n] == "zeile" else "spalte_loeschen")

    def tabelleVerbinden(self, k=None):
        e, t = self._tab()
        if t: e.zellen_verbinden()

    def tabelleTabelleTeilen(self, k=None):
        """Tabelle oberhalb der Zeile der Schreibmarke teilen: die Zeilen ab hier kommen in eine neue Tabelle darunter."""
        e, t = self._tab()
        if not t:
            return
        if not e.tabelle_teilen():
            self.w.lbl_msg.setText("Die Schreibmarke muss unterhalb der ersten Zeile stehen, damit die Tabelle geteilt werden kann.")

    def tabelleImFluss(self, k=None):
        """Eine frei platzierte (am Verschiebegriff versetzte) Tabelle wieder in den Textfluss setzen."""
        e, t = self._tab()
        if not t:
            return
        if not e.tabelle_in_textfluss():
            self.w.lbl_msg.setText("Die Tabelle steht bereits im Textfluss.")

    def _tabellen_aktionsmenue(self, name: str):
        """Menü „Einfügen“ bzw. „Löschen“ aus der gemeinsamen Definition (``kern/tabellenaktionen.py``): Band, Mini-Leiste und Kontextmenü."""
        m = MenueListe()
        for a in GRUPPEN[name]:
            m.eintrag(a.name, lambda bf=a.befehl: self.tun(bf), symbol=symbole.symbolbild(a.symbol, 16) if symbole.hat(a.symbol) else None)
        return m

    def menue_tabelleEinfuegenAktionen(self):
        return self._tabellen_aktionsmenue("Einfügen")

    def menue_tabelleLoeschenAktionen(self):
        return self._tabellen_aktionsmenue("Löschen")
