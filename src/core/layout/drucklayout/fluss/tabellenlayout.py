"""Tabellen im Fluss: Spaltenbreiten, verbundene Zellen, wiederholte Kopfzeilen, Teilung hoher Zeilen. Teil des Flusses in ``seitenlayout.py``."""
from __future__ import annotations

from core.dokument import Tabelle
from core.geometrie import Rect, mm_to_px
import core.layout.drucklayout.grundlagen as F
from core.layout.drucklayout.grundlagen import Platz, Seite
from core.layout.drucklayout.grundlagen import (ZELLEN_POLSTER, ZELLEN_ZWISCHENRAUM, MIN_TEILHOEHE, MIN_TABELLENBREITE, MIN_SPALTENBREITE,
    FREIE_TABELLE_ABSTAND, UMFLUSS_MINDESTBREITE, _Z)


class _TabellenMass:
    """Maße einer Tabelle beim Setzen: Zellabstand, Polster, Rahmenbreite, Spaltenbreiten, Spaltenanfänge und der waagerechte Versatz."""

    def __init__(self, t: Tabelle, luecke: float, polster: float, rand: float, breiten: list, xs: list, dx_tab: float) -> None:
        """Maße einer Tabelle (Lücke, Polster, Rand, Spaltenbreiten und -lagen) anlegen."""
        self.t, self.luecke, self.polster, self.rand, self.breiten, self.xs, self.dx_tab = t, luecke, polster, rand, breiten, xs, dx_tab

    def breite_von(self, c: _Z) -> float:
        """Breite der Zelle über alle verbundenen Spalten."""
        return sum(self.breiten[c.s:c.s + c.zelle.spaltenspanne]) + self.luecke * (c.zelle.spaltenspanne - 1)

    def polster_von(self, c: _Z, name: str) -> float:
        """Polster der Zelle an einer Seite; Standard der Tabelle, wenn nichts gesetzt ist."""
        v = c.zelle.format.get(f"polster_{name}")
        return max(0.0, F._zahl(v)) if v is not None else self.polster

    def innen(self, c: _Z) -> tuple:
        """Innenabstände der Zelle (links, oben, rechts, unten)."""
        return self.polster_von(c, "links"), self.polster_von(c, "oben"), self.polster_von(c, "rechts"), self.polster_von(c, "unten")

    def zelle_platz(self, c: _Z, seite: Seite, links: float, y: float, h: float, kopie: bool = False) -> Rect:
        """Platz der Zelle auf der Seite vermerken."""
        zr = Rect(links + self.dx_tab + self.xs[c.s], y, self.breite_von(c), h)
        seite.plaetze.append(Platz("zelle", zr, self.t.id, c.z, c.s, (c.zelle.format, self.t.format), kopie))
        return zr


class TabellenLayout:
    """Tabellen im Fluss: Spaltenbreiten, verbundene Zellen, wiederholte Kopfzeilen, Teilung hoher Zeilen."""

    @staticmethod
    def masz(wert, art, gesamt: float):
        """Eine Maßangabe (Bildpunkte, Art fest/prozent/auto) in Bildpunkten; ``None`` bei automatischer Größe."""
        if not isinstance(wert, (int, float)) or isinstance(wert, bool) or wert <= 0 or art == "auto":
            return None
        return gesamt * wert / 100.0 if art == "prozent" else float(wert)

    @staticmethod
    def spaltenbreiten(t: Tabelle, breite_tab: float, luecke: float, vorgaben: list | None = None) -> list:
        """Spaltenbreiten aus den Vorgaben (größer 0 = fest, 0 = frei): freie Spalten teilen sich den Rest; passt die Summe nicht, wird auf die
        Tabellenbreite gebracht. ``vorgaben``: statt der gespeicherten Breiten (die Inhaltsbreiten bei „An Inhalt anpassen“)."""
        n = t.spalten
        if vorgaben is None:
            vorgaben = list(t.spaltenbreiten)[:n] + [0.0] * max(0, n - len(t.spaltenbreiten))
        innen = max(MIN_SPALTENBREITE, breite_tab - luecke * (n + 1))
        b, frei = [0.0] * n, []
        for i, v in enumerate(vorgaben):
            if v > 0:
                b[i] = v
            else:
                frei.append(i)
        rest = innen - sum(b)
        for i in frei:
            b[i] = max(MIN_SPALTENBREITE, rest / len(frei)) if rest > 0 else MIN_SPALTENBREITE
        summe = sum(b)
        if summe > 0 and abs(summe - innen) > 0.5 and (summe > innen or not frei):
            b = [w * innen / summe for w in b]
        return b

    def inhaltsbreiten(self, t: Tabelle, polster: float, rand: float, verfuegbar: float) -> list:
        """„An Inhalt anpassen“ (Tabellenbreite ``auto``): je freie Spalte die Breite ihres breitesten Zelleninhalts samt Polster und Rahmen, ohne
        Umbruch gemessen (umbrochen erst an der verfügbaren Breite); verbundene Zellen zählen nicht mit, feste Spaltenbreiten bleiben."""
        n = t.spalten
        breiten = list(t.spaltenbreiten)[:n] + [0.0] * max(0, n - len(t.spaltenbreiten))
        frei = [i for i, v in enumerate(breiten) if v <= 0]
        mass = _TabellenMass(t, 0.0, polster, rand, breiten, [], 0.0)
        noten = len(self.endnoten)
        for i in frei:
            breiten[i] = MIN_SPALTENBREITE
        for z, zeile in enumerate(t.zellen):
            for s, c in enumerate(zeile):
                if s not in frei or c.verdeckt_von is not None or c.spaltenspanne != 1:
                    continue
                l, _o, r, _u = mass.innen(_Z(z, s, c))
                _h, plaetze = self.teilfluss(c.bloecke, max(MIN_SPALTENBREITE, verfuegbar - l - r - rand))
                inhalt = 0.0
                for b in c.bloecke:                                         # Absätze: die längste gesetzte Zeile
                    ort = self.erg.absaetze.get(b.id)
                    if ort is not None:
                        inhalt = max([inhalt] + [zl.box.width for zl in ort.satz.zeilen])
                for pl in plaetze:                                          # anderes (Tabellen, Objekte): seine rechte Kante
                    if pl.art != "zeile":
                        inhalt = max(inhalt, pl.rect.x + pl.rect.width)
                breiten[s] = max(breiten[s], inhalt + l + r + rand + 1.0)  # 1 px Luft: gleich breit gemessen bricht sonst um
        del self.endnoten[noten:]                                           # das Messen zählt keine Endnoten
        return breiten

    def tabelle(self, t: Tabelle) -> None:
        """Eine Tabelle setzen: Spaltenbreiten aus den Vorgaben, Zeilenhöhen aus dem Inhalt (und der Mindesthöhe), Zeilen untereinander. Passt eine
        Zeile nicht mehr, beginnt sie in der nächsten Spalte oder Seite; dort stehen die Kopfzeilen noch einmal. Eine Zeile, die höher ist als eine
        ganze Seite, wird zwischen ihren Textzeilen geteilt."""
        if not t.spalten or not t.zeilen:
            return
        eig = t.format
        if ("frei_x" in eig or "frei_y" in eig) and self.seite.index >= 0 and not self.opt.get("web"):
            self.tabelle_frei(t)
            return
        m = self.tabellenmass(t)
        zellen = [_Z(z, s, c) for z, zeile in enumerate(t.zellen) for s, c in enumerate(zeile) if c.verdeckt_von is None]
        inhalt, hoehen, ueberspannt = self.zeilenhoehen(t, m, zellen)
        im_fluss = self.seite.index >= 0
        kopf_n = min(max(0, int(F._zahl(eig.get("kopfzeilen")))), t.zeilen - 1) if im_fluss else 0
        self.abstand_vor(m.luecke + m.rand)
        orte, kopien, geteilt = self.zeilen_setzen(t, m, zellen, inhalt, hoehen, ueberspannt, kopf_n)
        self.zellen_setzen(t, m, zellen, inhalt, hoehen, orte, geteilt)
        for neu in kopien:                                                  # wiederholte Kopfzeilen
            for c in zellen:
                if c.z < kopf_n and c.zelle.zeilenspanne == 1:
                    seite, links, y = neu[c.z]
                    l, o, _r, _u = m.innen(c)
                    zr = m.zelle_platz(c, seite, links, y, hoehen[c.z], kopie=True)
                    self.auf_seite_setzen(inhalt[(c.z, c.s)][1], zr.x + m.rand / 2 + l, zr.y + m.rand / 2 + o, seite, kopie=True)
        self.unten = m.rand
        self.y += self.unten

    def tabellenmass(self, t: Tabelle) -> _TabellenMass:
        """Abstände, Spaltenbreiten und waagerechte Lage der Tabelle aus ihrem Format und der verfügbaren Breite."""
        eig = t.format
        luecke = max(0.0, F._zahl(eig.get("zellabstand"), ZELLEN_ZWISCHENRAUM))
        polster = max(0.0, F._zahl(eig.get("zellpolster"), ZELLEN_POLSTER))
        rand = max(0.0, F._zahl(eig.get("rahmen_breite")))
        einzug = max(0.0, F._zahl(eig.get("einzug_links")))
        verfuegbar = max(MIN_TABELLENBREITE, self.breite() - einzug)
        fest = self.masz(eig.get("breite"), eig.get("breite_art"), verfuegbar)
        vorgaben = None
        if fest is None and eig.get("breite_art") == "auto":                 # „An Inhalt anpassen“: so breit wie der Inhalt, höchstens die verfügbare Breite
            vorgaben = self.inhaltsbreiten(t, polster, rand, verfuegbar)
            fest = sum(vorgaben) + luecke * (t.spalten + 1)
        breite_tab = min(verfuegbar, max(MIN_TABELLENBREITE, fest)) if fest is not None else verfuegbar
        breiten = self.spaltenbreiten(t, breite_tab, luecke, vorgaben)
        xs = [luecke]
        for b in breiten[:-1]:
            xs.append(xs[-1] + b + luecke)
        frei_b = max(0.0, verfuegbar - breite_tab)
        ausr = eig.get("ausrichtung", "links")
        dx_tab = einzug + (frei_b / 2 if ausr == "mitte" else frei_b if ausr == "rechts" else 0.0)
        return _TabellenMass(t, luecke, polster, rand, breiten, xs, dx_tab)

    def zeilenhoehen(self, t: Tabelle, m: _TabellenMass, zellen: list) -> tuple:
        """Den Inhalt jeder Zelle setzen und daraus die Zeilenhöhen bestimmen: ``(Inhalt je Zelle, Höhen, Zeilen unter verbundenen Zellen)``."""
        luecke, rand = m.luecke, m.rand
        inhalt: dict = {}
        hoehen = [0.0] * t.zeilen
        for c in zellen:
            l, o, r, u = m.innen(c)
            inhalt[(c.z, c.s)] = self.teilfluss(c.zelle.bloecke, max(MIN_SPALTENBREITE, m.breite_von(c) - l - r - rand))
            if c.zelle.zeilenspanne == 1:
                mindest = F._zahl(t.zeilenhoehen[c.z]) if c.z < len(t.zeilenhoehen) else 0.0
                hoehen[c.z] = max(hoehen[c.z], inhalt[(c.z, c.s)][0] + o + u + rand, mindest)
        for z in range(t.zeilen):                                           # Zeilen ohne Einzelzelle behalten ihre Mindesthöhe
            if z < len(t.zeilenhoehen):
                hoehen[z] = max(hoehen[z], F._zahl(t.zeilenhoehen[z]))
        ueberspannt: set = set()
        for c in zellen:
            if c.zelle.zeilenspanne > 1:
                _l, o, _r, u = m.innen(c)
                letzte = min(t.zeilen - 1, c.z + c.zelle.zeilenspanne - 1)
                ueberspannt.update(range(c.z, letzte + 1))
                fehlt = inhalt[(c.z, c.s)][0] + o + u + rand - sum(hoehen[c.z:letzte + 1]) - luecke * (letzte - c.z)
                if fehlt > 0:                                               # fehlende Höhe geht an die letzte Zeile der Zelle
                    hoehen[letzte] += fehlt
        return inhalt, hoehen, ueberspannt

    def zeilen_setzen(self, t: Tabelle, m: _TabellenMass, zellen: list, inhalt: dict, hoehen: list, ueberspannt: set, kopf_n: int) -> tuple:
        """Die Zeilen untereinander in den Fluss stellen: ``(Ort je Zeile, Orte der wiederholten Kopfzeilen je Seitenwechsel, geteilte Zeilen)``."""
        luecke, rand = m.luecke, m.rand
        im_fluss = self.seite.index >= 0
        orte: list = [None] * t.zeilen                                      # je Zeile (Seite, linker Rand der Spalte, y auf der Seite)
        kopien: list = []                                                   # je Seitenwechsel die Orte der wiederholten Kopfzeilen
        geteilt: set = set()
        for r in range(t.zeilen):
            h = hoehen[r]
            passt_nicht = self.y + h + luecke > self.frei() + 0.01
            if im_fluss and passt_nicht and h + luecke > self.frei() and r not in ueberspannt:
                self.zeile_teilen([c for c in zellen if c.z == r], inhalt, m.innen, m.zelle_platz, rand, luecke)
                geteilt.add(r)
                continue
            if kopf_n and r >= kopf_n and not self.leer and passt_nicht and sum(hoehen[:kopf_n]) + h < self.frei():
                self.weiter()                                               # die Zeile steht auf der nächsten Seite: die Kopfzeilen davor wiederholen
                neu = []
                for k in range(kopf_n):
                    neu.append((self.seite, self.links(), self.rand_oben + self.y))
                    self.y += hoehen[k] + luecke
                self.leer = False
                kopien.append(neu)
            else:
                self.platz_fuer(h + luecke)
            orte[r] = (self.seite, self.links(), self.rand_oben + self.y)
            self.y += h + luecke
            self.leer = False
        return orte, kopien, geteilt

    def zellen_setzen(self, t: Tabelle, m: _TabellenMass, zellen: list, inhalt: dict, hoehen: list, orte: list, geteilt: set) -> None:
        """Die Zellen der ungeteilten Zeilen an ihren Ort stellen und ihren Inhalt senkrecht ausrichten."""
        rand = m.rand
        for c in zellen:
            if c.z in geteilt:
                continue
            seite, links, y0 = orte[c.z]
            bis = min(t.zeilen - 1, c.z + c.zelle.zeilenspanne - 1)
            h = hoehen[c.z]
            if bis > c.z and orte[bis] is not None and orte[bis][0] is seite and orte[bis][2] > y0:
                h = orte[bis][2] + hoehen[bis] - y0
            l, o, _r, u = m.innen(c)
            zr = m.zelle_platz(c, seite, links, y0, h)
            h_inhalt, plaetze = inhalt[(c.z, c.s)]
            frei_h = max(0.0, h - o - u - rand - h_inhalt)
            senkrecht = c.zelle.format.get("vertikal", "oben")
            versatz = frei_h / 2 if senkrecht == "mitte" else frei_h if senkrecht == "unten" else 0.0
            self.auf_seite_setzen(plaetze, zr.x + rand / 2 + l, zr.y + rand / 2 + o + versatz, seite)

    def tabelle_frei(self, t: Tabelle) -> None:
        """Eine frei platzierte Tabelle (``frei_x``/``frei_y`` ab der oberen linken Ecke des Satzspiegels): sie steht auf der Seite, auf der ihr Anker im
        Fluss liegt, braucht dort keinen Platz im Fluss, und der folgende Text läuft um sie herum. Sie bleibt auf dem Blatt und wird nicht geteilt."""
        eig = t.format
        _h, plaetze = self.teilfluss([t], self.breite())
        zellen = [p.rect for p in plaetze if p.art == "zelle" and p.block_id == t.id]
        if not zellen:
            return
        x1, y1 = min(r.x for r in zellen), min(r.y for r in zellen)
        b, h = max(r.right for r in zellen) - x1, max(r.bottom for r in zellen) - y1
        blatt_b = mm_to_px(self.einr.width_mm)
        x = min(max(0.0, self.rand_links + F._zahl(eig.get("frei_x"))), max(0.0, blatt_b - b))
        y = self.rand_oben + min(max(0.0, F._zahl(eig.get("frei_y"))), max(0.0, self.frei() - h))
        self.auf_seite_setzen(plaetze, x - x1, y - y1)
        a = FREIE_TABELLE_ABSTAND
        links_x, breite = self.links(), self.breite()
        platz_links, platz_rechts = x - a - links_x, links_x + breite - (x + b + a)
        art = "voll" if max(platz_links, platz_rechts) < UMFLUSS_MINDESTBREITE else "links" if platz_rechts >= platz_links else "rechts"
        self.ausschluesse.append((self.seite.index, self.spalte, Rect(x - a, y - a, b + 2 * a, h + 2 * a), art))

    def zeile_teilen(self, zellen: list, inhalt: dict, innen, zelle_platz, rand: float, luecke: float) -> None:
        """Eine Tabellenzeile, die höher ist als eine ganze Seite, über mehrere Seiten setzen: je Seite so viele Zeilen jeder Zelle, wie passen."""
        schluessel = lambda c: (c.z, c.s)
        rest = {schluessel(c): list(inhalt[schluessel(c)][1]) for c in zellen}
        ab = {schluessel(c): 0.0 for c in zellen}                           # bis zu dieser Höhe ist der Inhalt der Zelle gesetzt
        while True:
            raum = self.frei() - self.y - luecke
            if raum < MIN_TEILHOEHE and not self.leer:
                self.weiter()
                continue
            teile, teil_h, fertig = [], 0.0, True
            for c in zellen:
                k = schluessel(c)
                _l, o, _r, u = innen(c)
                liste = rest[k]
                grenze = ab[k] + raum - o - u - rand
                n = 0
                while n < len(liste) and liste[n].rect.bottom <= grenze + 0.01:
                    n += 1
                if n == 0 and liste and self.leer:                          # passt auf keine Seite: das erste Stück steht trotzdem hier
                    n = 1
                    while n < len(liste) and liste[n].rect.bottom <= liste[0].rect.bottom + 0.01:
                        n += 1
                nimm, rest[k] = liste[:n], liste[n:]
                unten = max((p.rect.bottom for p in nimm), default=ab[k])
                teile.append((c, nimm, ab[k]))
                teil_h = max(teil_h, unten - ab[k] + o + u + rand)
                if rest[k]:
                    fertig = False
                    ab[k] = min(p.rect.y for p in rest[k])
            if not fertig and not self.leer and not any(nimm for _c, nimm, _a in teile):
                for c, _nimm, a in teile:
                    ab[schluessel(c)] = a
                self.weiter()
                continue
            if not fertig:
                teil_h = max(teil_h, raum)                                  # die Zelle reicht bis zum Seitenende
            y0 = self.rand_oben + self.y
            for c, nimm, a in teile:
                l, o, _r, _u = innen(c)
                zr = zelle_platz(c, self.seite, self.links(), y0, teil_h)
                self.auf_seite_setzen(nimm, zr.x + rand / 2 + l, zr.y + rand / 2 + o - a)
            self.y += teil_h + luecke
            self.leer = False
            if fertig:
                return
            self.weiter()
