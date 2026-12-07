"""Aktionen im Reiter „Tabellentools“: Eigenschaften, Teilen, Formel, Schnelle Kalkulation, Kopfzeilen, Sortieren, Auswählen."""
from __future__ import annotations

from PySide6.QtWidgets import QMessageBox

from vcl.oberflaeche.widgets.bausteine.zustaende import ausfuehren, zeige_unter
from vcl.oberflaeche.widgets.dialoge.formatierung import RahmenSchattierungDialog
from vcl.oberflaeche.widgets.dialoge.tabellen import TabelleSortierenDialog, TabellenEigenschaftenDialog, TabellenFormelDialog, ZellenTeilenDialog
from writer.funktionen import bearbeiten as _bearbeiten, tabellentools as TT
from writer.werte import Stelle

_VERBUNDEN = "Tabellen mit zusammengeführten Zellen können nicht sortiert werden."


class TabellenToolsAktionen:
    """Bedienaktionen des Reiters „Tabellenlayout“."""
    def tabelleEigenschaften(self, k=None):
        """Bedienaktion »tabelle Eigenschaften«."""
        e, t = self._tab()
        if not t:
            return
        zeile, spalte = t.tabelle.anker(t.zeile, t.spalte)
        stand = TT.eigenschaften(e.kennung, t.id, zeile, spalte)
        bereich = e.zellen_im_bereich()
        zellen = bereich[1] if bereich is not None else [(zeile, spalte)]

        def rahmen():
            """Rahmendialog aus den Eigenschaften öffnen."""
            r = RahmenSchattierungDialog(d, rahmen=e.tabelle_rahmen_lesen(), fuell=e.zell_fuellung(), mit_seitenrand=False, innen_h=False,
                                         fuer=["Tabelle"])
            zeige_unter(d, r, lambda: self._tabelle_rahmen_schattierung_anwenden(e, r.rahmen(), r.schattierung()[0]))

        d = TabellenEigenschaftenDialog(self.w, stand, breiten=e._spaltenbreiten_gemessen(t),
                                        hoehen=[e._zeilenhoehe_gemessen(t.id, i) for i in range(t.rows())], rahmen=rahmen)
        if not ausfuehren(d):
            return
        aenderung = TT.aenderung(stand, d.werte())
        if any(aenderung.values()):
            e.ansicht._befehl(lambda: TT.eigenschaften_anwenden(e.kennung, t.id, aenderung, zellen))

    def tabelleTeilen(self, k=None):
        """Bedienaktion »tabelle Teilen«."""
        e, t = self._tab()
        if not t:
            return
        d = ZellenTeilenDialog(self.w)
        if ausfuehren(d):
            e.zelle_teilen(*d.werte())

    def tabelleSpaltenTeilen(self, k=None):
        """Die Spalten ab der Schreibmarke kommen in eine neue Tabelle darunter."""
        e, t = self._tab()
        if not t:
            return
        spalte = t.tabelle.anker(t.zeile, t.spalte)[1]
        if not self._spalten_teilbar(e, t):
            self.w.lbl_msg.setText("Nach Spalten teilen geht erst ab der zweiten Spalte und nicht durch verbundene Zellen.")
            return
        e.ansicht._befehl(lambda: TT.spalten_teilen(e.kennung, t.id, spalte))

    def tabelleFormel(self, k=None):
        """Bedienaktion »tabelle Formel«."""
        e, t = self._tab()
        if not t:
            return
        zeile, spalte = t.tabelle.anker(t.zeile, t.spalte)
        d = TabellenFormelDialog(self.w, TT.formelvorschlag(e.kennung, t.id, zeile, spalte), TT.formelfunktionen(), TT.formelrichtungen())
        if not ausfuehren(d):
            return
        formel, stellen = d.werte()
        if not e.ansicht._befehl(lambda: TT.formel_einfuegen(e.kennung, t.id, zeile, spalte, formel, stellen)):
            self.w.lbl_msg.setText("Die Formel wurde nicht eingefügt. Erwartet wird zum Beispiel =SUM(ABOVE).")

    def tabelle_schnell_rechnen(self, funktion: str) -> None:
        """Schnellberechnung über den Zellbereich."""
        e, t = self._tab()
        bereich = e.zellen_im_bereich() if t else None
        if bereich is None:
            return
        if not e.ansicht._befehl(lambda: TT.schnell_rechnen(e.kennung, bereich[0], bereich[1], funktion)):
            self.w.lbl_msg.setText("Bitte mehrere Zellen mit Zahlen markieren.")

    def tabelleKopfWiederholen(self, k=None):
        """Die ersten Zeilen auf jeder Seite wiederholen; beginnt die Auswahl in der ersten Zeile, zählen alle markierten Zeilen."""
        e, t = self._tab()
        if not t:
            return
        if TT.kopfzeilen(e.kennung, t.id):
            e.tabellenformat({"kopfzeilen": None})
            return
        bereich = e.zellen_im_bereich()
        zeilen = [z for z, _s in bereich[1]] if bereich is not None else [t.zeile]
        e.tabellenformat({"kopfzeilen": max(zeilen) + 1 if min(zeilen) == 0 else 1})

    def tabelleSortieren(self, k=None):
        """Bedienaktion »tabelle Sortieren«."""
        e, t = self._tab()
        if not t:
            return
        if TT.hat_verbundene_zellen(e.kennung, t.id):
            QMessageBox.warning(self.w, "Tabelle sortieren", _VERBUNDEN)
            return
        d = TabelleSortierenDialog(self.w, t.columns(), t.spalte)
        if ausfuehren(d):
            e.tabelle_sortieren(t.id, *d.werte())

    def _tabelle_bereich_waehlen(self, e, tabelle, von: tuple, bis: tuple) -> None:
        """Markiert das Rechteck von der Zelle ``von`` bis zur Zelle ``bis``."""
        z, s = tabelle.anker(*bis)
        letzter = list(tabelle.zellen[z][s].absatz_ids)[-1]
        anfang = _bearbeiten.zelle_anfang(e.kennung, tabelle.id, *tabelle.anker(*von))
        _bearbeiten.auswahl_setzen(e.kennung, anfang, Stelle(letzter, _bearbeiten.absatz_laenge(e.kennung, letzter)))
        e.ansicht.nach_bewegung()

    def tabelle_waehlen(self, was: str) -> None:
        """``was``: zelle, zeile, spalte oder tabelle — um die Zelle der Schreibmarke."""
        e, t = self._tab()
        if not t:
            return
        z, s, tabelle = t.zeile, t.spalte, t.tabelle
        if was == "tabelle":
            e.tabelle_ganz_waehlen(t.id)
            return
        von, bis = {"zelle": ((z, s), (z, s)), "zeile": ((z, 0), (z, tabelle.spalten - 1)), "spalte": ((0, s), (tabelle.zeilen - 1, s))}[was]
        self._tabelle_bereich_waehlen(e, tabelle, von, bis)
