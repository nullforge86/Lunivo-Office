"""Tabellenbedienung mit der Maus: Griffe, Ränder, Stift und Radiergummi der Zeichenfläche wirken über diese Rückrufe auf die Tabelle."""
from __future__ import annotations

from writer.funktionen import bearbeiten as _bearbeiten
from writer.werte import Stelle
from writer.werte import mm_zu_px as mm_to_px
from vcl.oberflaeche.widgets.bausteine.farben import TABELLENRAND_SCHWARZ


class TabellenMausTeil:
    """Tabellenänderungen durch die Maus."""
    def tabellen_verbinden(self) -> None:
        """Belegt die Rückrufe der Zeichenfläche für die Tabellenbedienung."""
        a = self.ansicht
        a.tabelle_aktiv = lambda: (lambda t: t.id if t is not None else None)(self.tabelle_an_marke())
        a.tabelle_aendern = self.tabelle_maus_aendern
        a.tabelle_waehlen = self.tabelle_ganz_waehlen
        a.tabelle_zeichnen = self.tabelle_zeichnen_an
        a.tabelle_linie_loeschen = self.tabelle_zellen_vereinen

    def tabelle_ganz_waehlen(self, tid: int) -> None:
        """Wählt die ganze Tabelle (von der ersten bis zur letzten Zelle) und zeigt die Minileiste."""
        t = _bearbeiten.dok_tabelle(self.kennung, tid)
        von = _bearbeiten.zelle_anfang(self.kennung, tid, 0, 0)
        letzte = t.zellen[-1][-1]
        letzte = t.zellen[t.anker(t.zeilen - 1, t.spalten - 1)[0]][t.anker(t.zeilen - 1, t.spalten - 1)[1]]
        ids = list(letzte.absatz_ids)
        bis = Stelle(ids[-1], _bearbeiten.absatz_laenge(self.kennung, ids[-1])) if ids else von
        _bearbeiten.auswahl_setzen(self.kennung, von, bis)
        self.ansicht.nach_bewegung()
        if callable(self.mini_hook):
            self.mini_per_griff = True
            from PySide6.QtGui import QCursor
            self.mini_hook(self, QCursor.pos())

    def tabelle_maus_aendern(self, art: str, tid: int, wert) -> None:
        """Per Maus ausgelöste Tabellenänderung ausführen."""
        t = _bearbeiten.dok_tabelle(self.kennung, tid)
        if art == "spalte_plus":
            self.ansicht._befehl(lambda: _bearbeiten.aenderung_spalten_einfuegen(self.kennung, tid, t.spalten))
        elif art == "zeile_plus":
            self.ansicht._befehl(lambda: _bearbeiten.aenderung_zeilen_einfuegen(self.kennung, tid, t.zeilen))
        elif art == "loeschen":
            self.ansicht._befehl(lambda: _bearbeiten.aenderung_tabelle_loeschen(self.kennung, tid))
        elif art == "versetzen":                         # frei platzieren: Blattkoordinaten → Lage ab der oberen linken Ecke des Satzspiegels
            seite, x, y, absatz_id = wert
            e = self.ansicht.ergebnis().seiten[seite].einrichtung
            links, oben = (mm_to_px(e.margin_left_mm), mm_to_px(e.margin_top_mm)) if e is not None else (0.0, 0.0)
            self.ansicht._befehl(lambda: _bearbeiten.aenderung_tabelle_frei_setzen(self.kennung, tid, x - links, y - oben, absatz_id))
        elif art == "skalieren":
            breiten = tuple(self._spaltenbreiten_gemessen(_TabellenRef(t)))          # automatische Spalten und Zeilen haben keine Vorgabe: Ausgangswert ist das gemessene Maß
            hoehen = tuple(self._zeilenhoehe_gemessen(tid, z) for z in range(t.zeilen))
            self.ansicht._befehl(lambda: _bearbeiten.aenderung_tabelle_skalieren(self.kennung, tid, wert[0], wert[1], breiten, hoehen))
        elif art == "spalte":                               # Rand rechts der Spalte ``index`` um ``delta`` verschieben: die Nachbarspalte gibt ab oder bekommt
            index, delta = wert
            breiten = self._spaltenbreiten_gemessen(self.tabelle_an_marke() if self.tabelle_an_marke() and self.tabelle_an_marke().id == tid else _TabellenRef(t))
            if index + 1 < len(breiten):
                delta = max(-(breiten[index] - 12.0), min(breiten[index + 1] - 12.0, delta))
                breiten[index] += delta
                breiten[index + 1] -= delta
            else:
                breiten[index] = max(12.0, breiten[index] + delta)
            self.ansicht._befehl(lambda: _bearbeiten.aenderung_spaltenbreiten_setzen(self.kennung, tid, breiten))
        elif art == "zeile":
            index, delta = wert
            aktuell = t.zeilenhoehen[index] or self._zeilenhoehe_gemessen(tid, index)
            self.ansicht._befehl(lambda: _bearbeiten.aenderung_zeilenhoehen_setzen(self.kennung, tid, {index: max(8.0, aktuell + delta)}))

    def _zeilenhoehe_gemessen(self, tid: int, zeile: int) -> float:
        """Dargestellte Höhe einer Zeile."""
        for seite in self.ansicht.ergebnis().seiten:
            for p in seite.plaetze:
                if p.art == "zelle" and p.block_id == tid and not p.kopie and p.zeile == zeile:
                    return p.rect.height
        return 20.0

    def tabelle_zeichnen_an(self, stelle, zeilen: int, spalten: int, breite: float = 0.0) -> None:
        """Tabelle mit dem Stift gezeichnet: sie entsteht an der Stelle, an der das Ziehen begann, mit Tabellenraster (wie ``tabelle_einfuegen``) und der
        aufgezogenen Breite (Bildpunkte bei 100 %)."""
        form = {"rahmen_breite": 1.0, "rahmen_farbe": TABELLENRAND_SCHWARZ}
        if breite > 0:
            form.update({"breite": float(breite), "breite_art": "fest"})
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_tabelle_einfuegen(self.kennung, zeilen, spalten, form, (stelle[0], stelle[1])))

    def tabelle_zellen_vereinen(self, tid: int, a: tuple, b: tuple) -> None:
        """Radiergummi: die Zellen ``a`` und ``b`` (Anker) werden zu einer Zelle verbunden, wenn sie ein Rechteck bilden."""
        t = _bearbeiten.dok_tabelle(self.kennung, tid)
        za, zb = t.zellen[a[0]][a[1]], t.zellen[b[0]][b[1]]
        z1, s1 = min(a[0], b[0]), min(a[1], b[1])
        z2 = max(a[0] + za.zeilenspanne, b[0] + zb.zeilenspanne)
        s2 = max(a[1] + za.spaltenspanne, b[1] + zb.spaltenspanne)
        flaeche = za.zeilenspanne * za.spaltenspanne + zb.zeilenspanne * zb.spaltenspanne
        if flaeche != (z2 - z1) * (s2 - s1):
            return
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_zellen_verbinden(self.kennung, tid, z1, s1, z2 - z1, s2 - s1))


class _TabellenRef:
    """Wie ``KernTabelle``, wenn die Tabelle nicht an der Schreibmarke steht (nur Id und Tabelle)."""

    def __init__(self, tabelle):
        """Baut _TabellenRef auf."""
        self.tabelle, self.id = tabelle, tabelle.id
