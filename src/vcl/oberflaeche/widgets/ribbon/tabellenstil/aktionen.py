"""Aktionen im Reiter „Tabellenstil“: Stil, Haken, Themenfarbe, Rahmen, Rahmenstift, Zelldiagonalen, Format löschen."""
from __future__ import annotations

from writer.funktionen.tabellenstil import OHNE_LINIE, alle_seiten, neuer_stift, seiten
from writer.werkzeugleisten import tabellenstil as TS
from vcl.oberflaeche.widgets.bausteine.farben import Farbe, TABELLENRAND_SCHWARZ
from vcl.oberflaeche.widgets.bausteine.zustaende import ausfuehren
from vcl.oberflaeche.widgets.dialoge.tabellen import MultidiagonaleDialog


class TabellenStilAktionen:
    """Bedienaktionen des Reiters „Tabellenstil“."""
    def _ts_tun(self, befehl) -> bool:
        """``befehl(kennung, tabellen_id)`` als Änderung an der Tabelle der Schreibmarke."""
        e, t = self._tab()
        return bool(t) and e.ansicht._befehl(lambda: befehl(e.kennung, t.id))

    def ts_stil(self, vorlage: str) -> None:
        """Tabellenstil anwenden."""
        self._ts_tun(lambda k, tid: TS.stil_anwenden(k, tid, vorlage, TABELLENRAND_SCHWARZ))

    def ts_option(self, bit: int) -> None:
        """Stiloption umschalten."""
        farbe = self.ts_farbe()
        self._ts_tun(lambda k, tid: TS.option_umschalten(k, tid, bit, farbe, TABELLENRAND_SCHWARZ))

    def ts_themenfarbe(self, farbe: str) -> None:
        """Themenfarbe setzen."""
        self._ts_farbe = farbe
        self._ts_tun(lambda k, tid: TS.themenfarbe_setzen(k, tid, farbe, TABELLENRAND_SCHWARZ))

    def ts_rahmen(self, schluessel: str) -> None:
        """Rahmen auf den Zellbereich anwenden."""
        e, t = self._tab()
        bereich = e.zellen_im_bereich() if t else None
        if bereich is not None:
            linie = self.ts_stift().linie(Farbe.SCHWARZ)
            e.ansicht._befehl(lambda: TS.rahmen(e.kennung, bereich[0], bereich[1], seiten(schluessel), linie))

    def ts_stift_setzen(self, **werte) -> None:
        """Linienart, Stärke oder Farbe wählen; in einer Tabelle ist damit wie in der Vorlage der Stift in der Hand („Tabelle zeichnen“ an,
        Esc oder erneuter Klick darauf beendet ihn)."""
        self._ts_stift = self.ts_stift().mit(**werte)
        e, t = self._tab()
        if t:
            self.ts_zeichnen_vorbereiten()
            e.ansicht.tabellen_modus_setzen("stift")
            e.ansicht.setFocus()
        else:
            self.w.band.aktualisieren()

    def ts_zeichnen_vorbereiten(self) -> None:
        """Belegt die Rückrufe des Stifts: Klick auf eine Linie bemalt sie, eine neu gezeichnete Tabelle bekommt die gewählten Linien."""
        e = self.ed
        if not e:
            return

        def malen(tid, zelle, kante):
            """Linie mit dem Stift an eine Zellkante malen."""
            linie = self.ts_stift().linie(Farbe.SCHWARZ)
            e.ansicht._befehl(lambda: TS.linie_malen(e.kennung, tid, zelle, kante, linie))
        e.ansicht.tabelle_linie_malen = malen
        e.ansicht.tabelle_gezeichnet = self._ts_neue_tabelle
        e.ansicht.tabellen_modus_gemeldet = lambda: self.w.band.aktualisieren()      # Knopf „Tabelle zeichnen“ folgt, auch bei Esc

    def _ts_neue_tabelle(self) -> None:
        """Eigenen Stift auf die neue Tabelle anwenden."""
        e, t = self._tab()
        if not t or self.ts_stift() == neuer_stift():
            return
        zellen = [(z, s) for z in range(t.tabelle.zeilen) for s in range(t.tabelle.spalten) if t.tabelle.zellen[z][s].verdeckt_von is None]
        alles = alle_seiten()
        linie = self.ts_stift().linie(Farbe.SCHWARZ)
        e.ansicht._befehl(lambda: TS.rahmen(e.kennung, t.id, zellen, alles, linie))

    def tsMultidiagonale(self, k=None):
        """Bedienaktion »ts Multidiagonale«."""
        e, t = self._tab()
        bereich = e.zellen_im_bereich() if t else None
        if bereich is None:
            return
        d = MultidiagonaleDialog(self.w, TS.diagonalmuster(), mehrere=len(bereich[1]) > 1)
        if not ausfuehren(d):
            return
        stift = self.ts_stift()
        art = "einfach" if stift.art == OHNE_LINIE else stift.art
        muster, zusammen = d.muster(), d.zusammenfuehren()
        e.ansicht._befehl(lambda: TS.diagonale(e.kennung, bereich[0], bereich[1], muster, stift.farbe or Farbe.SCHWARZ, stift.breite_pt, art, zusammen))

    def tsFormatLoeschen(self, k=None):
        """Bedienaktion »ts Format Loeschen«."""
        self._ts_tun(lambda kennung, tid: TS.format_loeschen(kennung, tid, TABELLENRAND_SCHWARZ))
