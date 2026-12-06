"""Klappen im Reiter „Tabellentools“: Tabelle teilen, Schnelle Kalkulation, Auswählen."""
from __future__ import annotations

from vcl.oberflaeche.widgets.menues.dropdown import MenueListe

_RECHNEN = (("Summe", "SUM"), ("Mittelwert", "AVERAGE"), ("Maximum", "MAX"), ("Minimum", "MIN"))
_WAEHLEN = (("Zelle", "zelle"), ("Spalte", "spalte"), ("Zeile", "zeile"), ("Tabelle", "tabelle"))


class TabellenToolsKlappen:
    def menue_tabelleTeilenArten(self):
        m = MenueListe()
        zeilen = m.eintrag("Tabelle nach Zeilen teilen", lambda: self.tun("tabelleTabelleTeilen"))
        spalten = m.eintrag("Tabelle nach Spalten teilen", lambda: self.tun("tabelleSpaltenTeilen"))

        def zustand():
            e, t = self._tab()
            zeilen.setEnabled(bool(t) and t.zeile > 0)
            spalten.setEnabled(bool(t) and self._spalten_teilbar(e, t))
        m.aboutToShow.connect(zustand)
        return m

    def menue_tabelleSchnellrechnen(self):
        m = MenueListe()
        for name, funktion in _RECHNEN:
            m.eintrag(name, lambda f=funktion: self.tabelle_schnell_rechnen(f))
        return m

    def menue_tabelleAuswaehlen(self):
        m = MenueListe()
        for name, was in _WAEHLEN:
            m.eintrag(name, lambda w=was: self.tabelle_waehlen(w))
        return m
