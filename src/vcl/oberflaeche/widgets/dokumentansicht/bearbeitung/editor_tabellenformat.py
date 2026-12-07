"""Gestaltung der Tabelle an der Schreibmarke: Rahmen, Gitternetz, Vorlage und Optionen, Ausrichtung in der Zelle, Spaltenbreite und
Zeilenhöhe, Anpassen an Inhalt oder Fenster."""
from __future__ import annotations

from writer.funktionen import bearbeiten as _bearbeiten
from writer.werte import mm_zu_px as mm_to_px
from vcl.oberflaeche.widgets.bausteine.farben import GITTER_FARBE, TABELLENRAND_STANDARD
from vcl.oberflaeche.rendering.formen.flaechen import Linie
from writer.anbindung import vorlagen_aus_tabellenstil


class TabellenformatTeil:
    """Tabellen- und Zellformatierung im Editor."""
    def _zellen_der_auswahl(self):
        """(Tabelle, [(Zeile, Spalte)]) der Zellen der Auswahl (sonst der Zelle der Schreibmarke); ``None`` außerhalb einer Tabelle."""
        r = self.zellen_im_bereich()
        if r is None:
            return None
        tabelle = _bearbeiten.dok_tabelle(self.kennung, r[0])
        return tabelle, [(z, s) for z, s in r[1] if tabelle.zellen[z][s].verdeckt_von is None]

    @staticmethod
    def _absaetze_der_zelle(zelle) -> list:
        """Absätze der Zelle."""
        return list(zelle.absatz_ids)

    # ---- Rahmen und Lage ---------------------------------------------------------------------------------------------------------------
    def tabelle_rahmen_umschalten(self) -> bool:
        """Tabellenrahmen ein- oder ausschalten."""
        t = self.tabelle_an_marke()
        if t is None:
            return False
        an = float(t.tabelle.format.get("rahmen_breite") or 0) > 0
        return self.tabellenformat({"rahmen_breite": None if an else 1.0, "rahmen_farbe": None if an else TABELLENRAND_STANDARD, "rahmen_art": None if an else "einfach"})

    def tabelle_rahmen_an(self) -> bool:
        """Wahr, wenn die Tabelle einen Rahmen hat."""
        t = self.tabelle_an_marke()
        return t is not None and float(t.tabelle.format.get("rahmen_breite") or 0) > 0

    def tabelle_ist_frei(self) -> bool:
        """Ob die Tabelle an der Schreibmarke frei platziert ist (am Verschiebegriff versetzt)."""
        t = self.tabelle_an_marke()
        return t is not None and ("frei_x" in t.tabelle.format or "frei_y" in t.tabelle.format)

    def tabelle_in_textfluss(self) -> bool:
        """Die frei platzierte Tabelle steht wieder im Textfluss, an der Stelle ihres Ankers."""
        return self.tabelle_ist_frei() and self.tabellenformat({"frei_x": None, "frei_y": None})

    def tabelle_rahmen_linie(self, linie) -> bool:
        """Rahmen der Tabelle aus einer ``Linie`` (``None`` = ohne Rahmen)."""
        if linie is None:
            return self.tabellenformat({"rahmen_breite": None, "rahmen_farbe": None, "rahmen_art": None})
        return self.tabellenformat({"rahmen_breite": max(1.0, linie.breite_pt / 0.75), "rahmen_farbe": linie.farbe, "rahmen_art": linie.art})

    def tabelle_rahmen_lesen(self):
        """Rahmenangaben der Tabelle."""
        t = self.tabelle_an_marke()
        f = t.tabelle.format if t is not None else {}
        if float(f.get("rahmen_breite") or 0) <= 0:
            return None
        return Linie(f.get("rahmen_farbe") or TABELLENRAND_STANDARD, round(f["rahmen_breite"] * 0.75, 2), f.get("rahmen_art") or "einfach", "tblr")

    def zell_fuellung(self):
        """Füllung der ersten gewählten Zelle."""
        r = self._zellen_der_auswahl()
        return r[0].zellen[r[1][0][0]][r[1][0][1]].format.get("hintergrund") if r and r[1] else None

    # ---- Vorlage und Optionen ----------------------------------------------------------------------------------------------------------
    def tabelle_optionen(self) -> dict:
        """Kopfzeile, Streifen, erste Spalte und Vorlage der Tabelle an der Schreibmarke."""
        t = self.tabelle_an_marke()
        f = t.tabelle.format if t is not None else {}
        bits = int(f.get("optionen") or 0)
        return {"gesetzt": "optionen" in f or "vorlage" in f, "kopf": bool(bits & 1), "streifen": bool(bits & 2), "spalte": bool(bits & 4), "vorlage": f.get("vorlage", "")}

    def tabelle_vorlage_anwenden(self, name: str, kopf: bool, streifen: bool, spalte: bool) -> bool:
        """Wendet eine Tabellenvorlage (Füllungen, Fettdruck, Rahmen) auf die Zellen an; die Optionen bleiben an der Tabelle gespeichert."""
        t = self.tabelle_an_marke()
        if t is None or name not in vorlagen_aus_tabellenstil():
            return False
        tid = t.id
        return self.ansicht._befehl(lambda: _bearbeiten.aenderung_tabellenvorlage_anwenden(self.kennung, tid, name, kopf, streifen, spalte, TABELLENRAND_STANDARD))

    def tabelle_option_umschalten(self, schluessel: str) -> None:
        """Tabellenstiloption umschalten."""
        o = self.tabelle_optionen()
        o[schluessel] = not o[schluessel]
        if o["vorlage"]:
            self.tabelle_vorlage_anwenden(o["vorlage"], o["kopf"], o["streifen"], o["spalte"])
        else:
            self.tabellenformat({"optionen": (1 if o["kopf"] else 0) | (2 if o["streifen"] else 0) | (4 if o["spalte"] else 0) or None,
                                 "kopfzeilen": 1 if o["kopf"] else None})

    # ---- Ausrichtung in der Zelle --------------------------------------------------------------------------------------------------------
    def zell_senkrecht(self, wo: str) -> bool:
        """Senkrechte Ausrichtung setzen."""
        return self.zellformat({"vertikal": wo})

    def zell_waagrecht(self, ausrichtung: str) -> bool:
        """Waagrechte Ausrichtung setzen."""
        r = self._zellen_der_auswahl()
        if r is None:
            return False
        ids = [i for z, s in r[1] for i in self._absaetze_der_zelle(r[0].zellen[z][s])]
        return bool(ids) and self.ansicht._befehl(lambda: _bearbeiten.aenderung_absatzformat_anwenden(self.kennung, {"ausrichtung": ausrichtung}, absatz_ids=ids))

    def zell_richtung(self, richtung: str) -> bool:
        """Textrichtung der Zellen setzen."""
        r = self._zellen_der_auswahl()
        if r is None:
            return False
        ids = [i for z, s in r[1] for i in self._absaetze_der_zelle(r[0].zellen[z][s])]

        return self.ansicht._befehl(lambda: _bearbeiten.aenderung_zell_richtung(self.kennung, r[0].id, r[1], ids, richtung))

    # ---- Gitternetz --------------------------------------------------------------------------------------------------------------------
    def tabelle_gitternetz_an(self) -> bool:
        """Wahr, wenn Gitternetzlinien gezeigt werden."""
        t = self.tabelle_an_marke()
        return t is not None and str(t.tabelle.zellen[0][0].format.get("rahmen_oben", "")).startswith(GITTER_FARBE)

    def tabelle_gitternetz(self) -> bool:
        """Gitternetzlinien umschalten."""
        t = self.tabelle_an_marke()
        if t is None:
            return False
        an = not self.tabelle_gitternetz_an()
        kante = f"{GITTER_FARBE}|0.75|gestrichelt" if an else None
        alle = [(z, s) for z in range(t.tabelle.zeilen) for s in range(t.tabelle.spalten) if t.tabelle.zellen[z][s].verdeckt_von is None]
        return self.ansicht._befehl(lambda: _bearbeiten.aenderung_zellformat_anwenden(self.kennung, t.id, {f"rahmen_{k}": kante for k in ("oben", "unten", "links", "rechts")}, alle))

    # ---- Maße ---------------------------------------------------------------------------------------------------------------------------
    def zellmasse(self):
        """(Breite, Höhe) der Zelle an der Schreibmarke in Bildpunkten, wie sie das Layout setzt; ``None`` außerhalb einer Tabelle."""
        t = self.tabelle_an_marke()
        if t is None:
            return None
        for seite in self.ansicht.ergebnis().seiten:
            for p in seite.plaetze:
                if p.art == "zelle" and p.block_id == t.id and not p.kopie and p.zeile == t.zeile and p.spalte == t.tabelle.anker(t.zeile, t.spalte)[1]:
                    return p.rect.width, p.rect.height
        return None

    def spalte_breite_setzen(self, mm: float) -> bool:
        """Spaltenbreite setzen."""
        t = self.tabelle_an_marke()
        if t is None or mm <= 0:
            return False
        sp = t.tabelle.anker(t.zeile, t.spalte)[1]
        breiten = self._spaltenbreiten_gemessen(t)
        breiten[sp] = mm_to_px(mm)
        return self.ansicht._befehl(lambda: _bearbeiten.aenderung_spaltenbreiten_setzen(self.kennung, t.id, breiten))

    def zeile_hoehe_setzen(self, mm: float) -> bool:
        """Zeilenhöhe setzen."""
        t = self.tabelle_an_marke()
        if t is None or mm <= 0:
            return False
        return self.ansicht._befehl(lambda: _bearbeiten.aenderung_zeilenhoehen_setzen(self.kennung, t.id, {t.tabelle.anker(t.zeile, t.spalte)[0]: mm_to_px(mm)}))

    def _spaltenbreiten_gemessen(self, t) -> list:
        """Breiten aller Spalten: die gesetzten, sonst die vom Layout gemessenen."""
        breiten = list(t.tabelle.spaltenbreiten)
        if all(b > 0 for b in breiten):
            return breiten
        gemessen = {}
        for seite in self.ansicht.ergebnis().seiten:
            for p in seite.plaetze:
                if p.art == "zelle" and p.block_id == t.id and not p.kopie and p.spalte >= 0:
                    gemessen.setdefault(p.spalte, p.rect.width)
        return [b if b > 0 else gemessen.get(i, 96.0) for i, b in enumerate(breiten)]

    def tabelle_anpassen(self, art: str) -> bool:
        """``inhalt``, ``fenster``, ``spalten_gleich``, ``zeilen_gleich``, ``fest``."""
        t = self.tabelle_an_marke()
        if t is None:
            return False
        n = t.tabelle.spalten
        if art == "inhalt":
            return self.ansicht._befehl(lambda: _bearbeiten.aenderung_tabelle_an_inhalt(self.kennung, t.id, n, t.tabelle.zeilen))
        if art == "fenster":
            breite = self.page.content_width_px
            return self.ansicht._befehl(lambda: _bearbeiten.aenderung_tabelle_an_fenster(self.kennung, t.id, n, breite))
        if art == "spalten_gleich":
            breiten = self._spaltenbreiten_gemessen(t)
            return self.ansicht._befehl(lambda: _bearbeiten.aenderung_spaltenbreiten_setzen(self.kennung, t.id, [sum(breiten) / n] * n))
        if art == "zeilen_gleich":
            hoehen = [p.rect.height for seite in self.ansicht.ergebnis().seiten for p in seite.plaetze
                      if p.art == "zelle" and p.block_id == t.id and not p.kopie and p.spalte == 0]
            return bool(hoehen) and self.ansicht._befehl(lambda: _bearbeiten.aenderung_zeilen_gleich(self.kennung, t.id, max(hoehen)))
        if art == "fest":
            breiten = self._spaltenbreiten_gemessen(t)
            return self.ansicht._befehl(lambda: _bearbeiten.aenderung_spaltenbreiten_setzen(self.kennung, t.id, breiten))
        return False
