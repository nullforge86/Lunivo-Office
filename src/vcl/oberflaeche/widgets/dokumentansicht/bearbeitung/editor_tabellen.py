"""Tabellen im Editor: die Tabelle an der Schreibmarke, einfügen, sortieren, Zeilen und Spalten, Zellen verbinden und teilen, Zell- und Tabellenformat.

``TabellenTeil`` ist ein Teil von ``KernEditor`` (``kern_editor.py``)."""
from __future__ import annotations

from writer.funktionen import bearbeiten as _bearbeiten
from vcl.oberflaeche.widgets.bausteine.farben import TABELLENRAND_SCHWARZ


class KernTabelle:
    """Die Tabelle an der Schreibmarke: Id, Zeile und Spalte; Maße über Zeilen- und Spaltenzahl."""

    def __init__(self, tabelle, zeile: int, spalte: int):
        """Baut KernTabelle auf."""
        self.tabelle, self.zeile, self.spalte = tabelle, zeile, spalte
        self.id = tabelle.id

    def rows(self) -> int:
        """Zeilenzahl."""
        return self.tabelle.zeilen

    def columns(self) -> int:
        """Spaltenzahl."""
        return self.tabelle.spalten


class TabellenTeil:
    """Tabellenfunktionen des Editors."""
    def tabelle_an_marke(self):
        """``KernTabelle`` der Tabelle, in der die Schreibmarke steht (sonst ``None``)."""
        stelle = _bearbeiten.dok_tabelle_von(self.kennung, _bearbeiten.auswahl(self.kennung).kopf.absatz_id)
        return KernTabelle(*stelle) if stelle is not None else None

    def tabelle_sortieren(self, tabellen_id: int, spalte: int, aufsteigend: bool = True) -> None:
        """Sortiert die Zeilen der Tabelle nach einer Spalte (zentrale Bearbeitung ``tabelle_sortieren``)."""
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_tabelle_sortieren(self.kennung, tabellen_id, spalte, aufsteigend))

    def tabelle_einfuegen(self, zeilen: int, spalten: int) -> None:
        """Tabelle einfügen."""
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_tabelle_einfuegen(self.kennung, zeilen, spalten, format={"rahmen_breite": 1.0, "rahmen_farbe": TABELLENRAND_SCHWARZ}))      # wie in Word: Tabellenraster

    def tabelle_aktion(self, art: str) -> bool:
        """Zeilen und Spalten einfügen und löschen, ganze Tabelle löschen — an der Zelle der Schreibmarke. ``False``, wenn keine Tabelle gewählt ist."""
        t = self.tabelle_an_marke()
        if t is None:
            return False
        z, sp, tid = t.zeile, t.spalte, t.id
        k, B = self.kennung, _bearbeiten
        wirkt = {"zeile_oben": lambda: B.aenderung_zeilen_einfuegen(k, tid, z),
                 "zeile_unten": lambda: B.aenderung_zeilen_einfuegen(k, tid, z + t.tabelle.zellen[z][sp].zeilenspanne
                                                                     if t.tabelle.zellen[z][sp].verdeckt_von is None else z + 1),
                 "spalte_links": lambda: B.aenderung_spalten_einfuegen(k, tid, sp), "spalte_rechts": lambda: B.aenderung_spalten_einfuegen(k, tid, sp + 1),
                 "zeile_loeschen": lambda: B.aenderung_zeilen_loeschen(k, tid, z), "spalte_loeschen": lambda: B.aenderung_spalten_loeschen(k, tid, sp),
                 "tabelle_loeschen": lambda: B.aenderung_tabelle_loeschen(k, tid)}.get(art)
        if wirkt is None:
            return False
        return self.ansicht._befehl(wirkt)

    def zellen_im_bereich(self):
        """(Tabelle, [(Zeile, Spalte)]) der Zellen, die die Auswahl überstreicht; ohne Auswahl die Zelle der Schreibmarke."""
        r = _bearbeiten.dok_zellen_im_bereich(self.kennung)
        if r is not None:
            return r[0], list(r[1])
        t = self.tabelle_an_marke()
        return (t.id, [(t.zeile, t.spalte)]) if t is not None else None

    def zellen_verbinden(self) -> bool:
        """Verbindet die überstrichenen Zellen zu einer; ``False``, wenn nichts zu verbinden ist."""
        r = _bearbeiten.dok_zellen_im_bereich(self.kennung)
        if r is None or len(r[1]) < 2:
            return False
        tid, zellen = r
        tabelle = _bearbeiten.dok_tabelle(self.kennung, tid)
        z1, z2 = min(z for z, _ in zellen), max(z + tabelle.zellen[z][s].zeilenspanne - 1 for z, s in zellen)
        s1, s2 = min(s for _, s in zellen), max(s + tabelle.zellen[z][s].spaltenspanne - 1 for z, s in zellen)
        return self.ansicht._befehl(lambda: _bearbeiten.aenderung_zellen_verbinden(self.kennung, tid, z1, s1, z2 - z1 + 1, s2 - s1 + 1))

    def zelle_teilen(self, spalten: int, zeilen: int) -> bool:
        """Zelle teilen."""
        t = self.tabelle_an_marke()
        return t is not None and self.ansicht._befehl(lambda: _bearbeiten.aenderung_zelle_teilen(self.kennung, t.id, t.zeile, t.spalte, zeilen, spalten))

    def tabelle_teilen(self) -> bool:
        """Teilt die Tabelle oberhalb der Zeile der Schreibmarke: Die Zeilen ab hier bilden eine neue Tabelle darunter."""
        t = self.tabelle_an_marke()
        if t is None or t.zeile < 1:
            return False
        return self.ansicht._befehl(lambda: _bearbeiten.tabelle_teilen(self.kennung, t.tabelle.id, t.zeile))

    def zellformat(self, aenderung: dict) -> bool:
        """Wendet ein Zellformat auf die überstrichenen Zellen (sonst die der Schreibmarke) an."""
        r = self.zellen_im_bereich()
        return r is not None and self.ansicht._befehl(lambda: _bearbeiten.aenderung_zellformat_anwenden(self.kennung, r[0], aenderung, r[1]))

    def tabellenformat(self, aenderung: dict) -> bool:
        """Tabellenformat ändern."""
        t = self.tabelle_an_marke()
        return t is not None and self.ansicht._befehl(lambda: _bearbeiten.aenderung_tabellenformat_anwenden(self.kennung, t.id, aenderung))
