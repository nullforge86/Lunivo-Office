"""Kartesisch: aus ``core.diagramme.typen.diagrammzeichner`` herausgelöst."""
from __future__ import annotations
import math
from core.geometrie import Point, Rect
from core.layout.drucklayout.ausgabe import Style
import core.layout.drucklayout.ausgabe as DF
from core.diagramme.achsen import printf_format, achsenskala, zahl_text
from core.layout.drucklayout.ausgabe import Zeichenlauf, farbe_rgba, diagramm_heller as heller, reihenfarbe
from core.diagramme.daten import elemente_aufgeloest
from core.diagramme.typen.elementrechnung import FEHLER_ANTEIL, beschriftungsfeld, fehler_spanne, trend_punkte  # noqa: F401  (FEHLER_ANTEIL: Name an der Paket-Tür)
from core.diagramme.typen.elementrechnung import gerade as trend  # noqa: F401  (Name an der Paket-Tür)


TABELLE_ZEILE = 20.0
HILFSGITTER_TEILE = 5               # Hilfsgitter der Wertachse: so viele Teile je Hauptintervall, wenn die Achse kein Nebenintervall nennt


def _marke(z: Zeichenlauf, x: float, y: float, farbe: tuple, r: float = 3.5) -> None:
    """Runde Datenmarke mit weißem Rand zeichnen."""
    z.b.draw_ellipse(Point(x, y), r, r, Style(color=farbe, width=1, filled=True, outline=(255, 255, 255, 255)))


def _glatt(pts: list) -> list:
    """Geglättete Linie (Catmull-Rom) als Pfadanweisungen durch die Punkte."""
    if len(pts) < 3:
        return [("M", pts[0][0], pts[0][1])] + [("L", q[0], q[1]) for q in pts[1:]]
    ops = [("M", pts[0][0], pts[0][1])]
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(0, i - 1)], pts[i], pts[i + 1], pts[min(len(pts) - 1, i + 2)]
        ops.append(("C", p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1]))
    return ops


# ---- Kartesisch (Säulen, Balken, Linien, Flächen, Punkt, Blase, Kombination) --------------------------------------------------
def _spezifikation(v: dict) -> list:
    """Je Reihe: (Art ``saeule``/``linie``/``flaeche``, gestapelt, Sekundärachse, Punkte, Linie, glatt, Blase)."""
    art, namen = v["art"], list(v["reihen"])
    kombi = v["kombi"]
    if art.startswith("kombi"):
        kombi = kombi or [("saeule", False)] * max(1, len(namen) - 1) + [("linie", art == "kombi_sekundaer")] * (len(namen) > 1)
        aus = []
        for i, _n in enumerate(namen):
            k, sek = kombi[i] if i < len(kombi) else ("saeule", False)
            grund = k.split("_")[0]
            aus.append((grund, k.endswith("gestapelt"), sek, k == "linie_punkte", True, False, False))
        return aus
    prozent = art.endswith("_100")
    gest = art.endswith("_gestapelt") or prozent
    if art.startswith(("saeule", "balken")):
        return [("saeule", gest, False, False, False, False, False)] * len(namen)
    if art.startswith("linie"):
        return [("linie", gest, False, "punkte" in art, True, art == "linie_glatt", False)] * len(namen)
    if art.startswith("flaeche"):
        return [("flaeche", gest, False, False, True, False, False)] * len(namen)
    if art.startswith("punkte"):
        gerade, glatt = "gerade" in art or "glatt" in art, "glatt" in art
        return [("linie", False, False, "blase" not in art, gerade, glatt, "blase" in art)] * len(namen)
    return [("saeule", False, False, False, False, False, False)] * len(namen)


class _Stand:
    """Zwischenstand einer kartesischen Zeichnung: Eingaben, Optionen der Achsen und die Ergebnisse der einzelnen Schritte."""

    def __init__(self, z: Zeichenlauf, flaeche: Rect) -> None:
        """Zeichenstand aus den aufbereiteten Diagrammdaten und der Diagrammfläche anlegen."""
        v = z.v
        self.z, self.b, self.v, self.flaeche = z, z.b, v, flaeche
        self.art, self.kat, self.reihen = v["art"], v["kat"], v["reihen"]
        self.namen = list(self.reihen)
        self.spez = _spezifikation(v)
        self.waagrecht = self.art.startswith("balken")
        self.prozent = self.art.endswith("_100") and not self.art.startswith("kombi")
        self.el, self.wert = v["el"], dict(v["wert"])
        self.n = len(self.kat)
        self.wk, self.kk = ("achse_horizontal", "achse_vertikal") if self.waagrecht else ("achse_vertikal", "achse_horizontal")      # Wert- und Rubrikenachse
        self.wo, self.ko = (z.tf.get(self.wk) or {}).get("achse") or {}, (z.tf.get(self.kk) or {}).get("achse") or {}
        for schl in ("min", "max", "intervall"):                                                                           # Optionen der Wertachse
            if self.wo.get(schl) is not None:
                self.wert[schl] = self.wo[schl]
        self.w_umkehr, self.k_umkehr = bool(self.wo.get("umkehren")), bool(self.ko.get("umkehren"))
        self.w_labels, self.k_labels = self.wo.get("beschriftung") != "keine", self.ko.get("beschriftung") != "keine"

    def nr(self, i: int) -> int:
        """Ursprüngliche Reihennummer zur Anzeigenummer ``i`` (nach Ausblenden von Reihen)."""
        return self.v["nummern"][i] if i < len(self.v["nummern"]) else i

    def rf(self, i: int) -> dict:
        """Formatwerte der Reihe ``i``."""
        return self.z.tf.get(f"reihe_{self.nr(i)}") or {}

    def reihe(self, i: int) -> list:
        """Werte der Reihe ``i``, fehlende Werte als 0."""
        w = self.reihen[self.namen[i]]
        return [(w[j] if j < len(w) else 0.0) for j in range(self.n)]

    def beschr(self, m: float, k: int) -> str:
        """Beschriftungstext zum Wert ``m`` auf der Achse ``k`` (Zahlenmuster, Prozent oder Zahl)."""
        if self.muster and k == 0 and not self.prozent:
            return printf_format(self.muster, m)
        return (zahl_text(m * 100) + " %") if self.prozent else zahl_text(m, self.stellen if k == 0 else 0)

    def pos(self, w: float, k: int = 0) -> float:
        """Relative Lage des Wertes ``w`` auf der Achse ``k`` (0 bis 1), bei umgekehrter Achse gespiegelt."""
        l_, h_, _s = self.skalen[k]
        a = (w - l_) / (h_ - l_)
        return 1.0 - a if (self.w_umkehr and k == 0) else a

    def y_von(self, w: float, k: int = 0) -> float:
        """y-Koordinate des Wertes ``w`` auf der Achse ``k`` in der Zeichenfläche."""
        return self.p.bottom - self.pos(w, k) * self.p.height

    def idx(self, j: int) -> int:
        """Rubrikenindex ``j``, bei umgekehrter Rubrikenachse von hinten gezählt."""
        return self.n - 1 - j if self.k_umkehr else j


def _stapeln(s: _Stand) -> None:
    """Die Werte je Reihe und für gestapelte Reihen die Unter- und Oberkante je Rubrik."""
    n = s.n
    s.werte = [s.reihe(i) for i in range(len(s.namen))]
    stapel = {}
    for i, sp in enumerate(s.spez):                                                 # gestapelte Reihen: je (Art, Achse) ein Stapel
        if sp[1]:
            stapel.setdefault((sp[0], sp[2]), []).append(i)
    s.unten, s.oben = {}, {}
    for _schl, glieder in stapel.items():
        lauf = [0.0] * n
        for i in glieder:
            summen = [sum(s.werte[k][j] for k in glieder) or 1.0 for j in range(n)]
            w = [s.werte[i][j] / summen[j] for j in range(n)] if s.prozent else s.werte[i]
            s.unten[i] = list(lauf)
            lauf = [lauf[j] + w[j] for j in range(n)]
            s.oben[i] = list(lauf)
    for i, _sp in enumerate(s.spez):
        if i not in s.oben:
            s.oben[i] = list(s.werte[i])
            s.unten[i] = [0.0] * n


def _skalen_setzen(s: _Stand) -> None:
    """Skalen der Primär- und Sekundärachse, die Marken der Wertachse und die Breiten der Beschriftungen."""
    z = s.z
    s.sek = any(sp[2] for sp in s.spez)
    prim_w = [x for i, sp in enumerate(s.spez) if not sp[2] for x in s.oben[i] + s.unten[i]] or [1.0]
    sek_w = [x for i, sp in enumerate(s.spez) if sp[2] for x in s.oben[i] + s.unten[i]] or [1.0]
    s.skalen = [achsenskala(s.wert, prim_w, s.prozent), achsenskala({}, sek_w, False)]
    s.stellen = int(s.wert.get("stellen") or 0)
    s.muster = s.wo.get("format")
    s.lo, s.hi, s.schritt = s.skalen[0]
    s.marken = [s.lo + i * s.schritt for i in range(max(1, int(round((s.hi - s.lo) / s.schritt))) + 1)]
    s.texte = [s.beschr(m, 0) for m in s.marken]
    s.kat_breit = max((z.breite(str(k)) for k in s.kat), default=10.0)
    s.wb = max((z.breite(t) for t in s.texte), default=10.0)
    sk = s.skalen[1]
    s.sek_b = max((z.breite(s.beschr(m, 1)) for m in [sk[0] + i * sk[2] for i in range(int(round((sk[1] - sk[0]) / sk[2])) + 1)]), default=0.0) + 10 if s.sek else 0.0


def _bereich_setzen(s: _Stand) -> bool:
    """Ränder für Achsen, Titel und Datentabelle und daraus der Zeichnungsbereich; ``False``, wenn er zu klein ist."""
    z, flaeche = s.z, s.flaeche
    s.ev = elemente_aufgeloest(s.el, s.waagrecht)                                   # jede Achse, jeder Achsentitel, jedes Gitter einzeln; Arten und Lagen
    s.achse_unten, s.achse_links = s.ev["achse_h"], s.ev["achse_v"]
    s.w_sichtbar, s.k_sichtbar = (s.achse_unten, s.achse_links) if s.waagrecht else (s.achse_links, s.achse_unten)      # Wertachse, Rubrikenachse
    s.titel_unten, s.titel_links = s.ev["achsentitel_h"], s.ev["achsentitel_v"]
    waagr_winkel = abs(DF.textwinkel(z.textformat("achse_horizontal")))
    s.links = (8.0 + ((s.kat_breit if s.k_labels else 0.0) if s.waagrecht else (s.wb if s.w_labels else 0.0)) + 6) if s.achse_links else 10.0
    if s.titel_links:
        s.links += 18
    s.unten_h = (8.0 + 14 + 4 + (16 if waagr_winkel > 20 else 0)) if s.achse_unten else 8.0
    if s.titel_unten:
        s.unten_h += 16
    s.tabelle = TABELLE_ZEILE * (len(s.namen) + 1) if s.el.get("datentabelle") and not s.waagrecht else 0.0
    p = s.p = Rect(flaeche.x + s.links, flaeche.y + 8, flaeche.width - s.links - 14 - s.sek_b, flaeche.height - s.unten_h - s.tabelle - 8)
    if p.width < 20 or p.height < 20:
        return False
    z.teil("zeichnungsbereich", p)
    zf = z.tf.get("zeichnungsbereich") or {}
    if any(zf.get(k) for k in ("fuell", "linie")) or DF.hat_effekte(zf):
        DF.teil_zeichnen(s.b, z.engine, p, {k: x for k, x in zf.items() if k in ("fuell", "linie") or k in DF.FX_SCHLUESSEL}, z.grund)
    s.gruppe = (p.height if s.waagrecht else p.width) / max(1, s.n)
    return True


def _gitter(s: _Stand) -> None:
    """Gitter (Haupt- und Nebenlinien) und die Beschriftung der Wertachse."""
    z = s.z
    gf = z.tf.get("gitter_haupt") or {}
    gstile = DF.linie_stile(gf.get("linie"), z.raster, 1.0) if z.raster_an else []
    wr, rr = ("v", "h") if s.waagrecht else ("h", "v")                              # Richtung der Linien an den Wertmarken / an den Rubrikgrenzen
    gitter_wert, gitter_rubrik = s.ev["gitter_" + wr], s.ev["gitter_" + rr]
    hilf_wert, hilf_rubrik = s.ev["gitter_hilf_" + wr], s.ev["gitter_hilf_" + rr]
    hilfsstil = Style(color=heller(z.raster, 0.5), width=0.75)
    _hilfsgitter_wert(s, hilf_wert, gitter_wert, hilfsstil)
    _gitter_rubrik(s, gitter_rubrik, hilf_rubrik, gstile, hilfsstil)
    gitter_rects = _wertmarken(s, gitter_wert, gstile)
    z.teil("gitter_haupt", s.p)
    z.teil("gitter_linien", gitter_rects)


def _hilfsgitter_wert(s: _Stand, hilf_wert, gitter_wert, hilfsstil: Style) -> None:
    """Nebenlinien zwischen den Marken der Wertachse."""
    b, p, lo, hi = s.b, s.p, s.lo, s.hi
    neben = s.wo.get("neben")
    neben_schritt = float(neben) if neben and float(neben) > 0 else (s.schritt / HILFSGITTER_TEILE if hilf_wert else 0.0)
    if (hilf_wert or (gitter_wert and neben)) and s.z.raster_an and neben_schritt > 0 and (hi - lo) / neben_schritt < 200:
        m = lo + neben_schritt
        while m < hi - 1e-9:
            a = s.pos(m)
            if s.waagrecht:
                b.draw_line(Point(p.x + a * p.width, p.y), Point(p.x + a * p.width, p.bottom), hilfsstil)
            else:
                b.draw_line(Point(p.x, p.bottom - a * p.height), Point(p.right, p.bottom - a * p.height), hilfsstil)
            m += neben_schritt


def _gitter_rubrik(s: _Stand, gitter_rubrik, hilf_rubrik, gstile: list, hilfsstil: Style) -> None:
    """Linien an den Rubrikgrenzen (Hauptgitter) und in der Rubrikmitte (Hilfsgitter)."""
    b, p, n, gruppe = s.b, s.p, s.n, s.gruppe
    if s.z.raster_an and (gitter_rubrik or hilf_rubrik):
        abstaende = [(j * gruppe, gstile) for j in range(n + 1)] if gitter_rubrik else []
        abstaende += [((j + 0.5) * gruppe, [hilfsstil]) for j in range(n)] if hilf_rubrik else []
        for ab, stile in abstaende:
            for st in stile:
                if s.waagrecht:
                    b.draw_line(Point(p.x, p.bottom - ab), Point(p.right, p.bottom - ab), st)
                else:
                    b.draw_line(Point(p.x + ab, p.y), Point(p.x + ab, p.bottom), st)


def _wertmarken(s: _Stand, gitter_wert, gstile: list) -> list:
    """Hauptlinien und Beschriftung an den Marken der Wertachse; liefert die Trefferflächen der Gitterlinien."""
    z, b, p, flaeche = s.z, s.b, s.p, s.flaeche
    gitter_rects = []
    for m, t in zip(s.marken, s.texte):
        a = s.pos(m)
        if s.waagrecht:
            x = p.x + a * p.width
            if gitter_wert:
                for st in gstile:
                    b.draw_line(Point(x, p.y), Point(x, p.bottom), st)
            gitter_rects.append(Rect(x - 3, p.y, 6, p.height))
            if s.w_sichtbar and s.w_labels:
                z.tx(s.wk, t, Rect(x - 25, p.bottom + 4, 50, 14), "center", "top")
        else:
            y = p.bottom - a * p.height
            if gitter_wert:
                for st in gstile:
                    b.draw_line(Point(p.x, y), Point(p.right, y), st)
            gitter_rects.append(Rect(p.x, y - 3, p.width, 6))
            if s.w_sichtbar and s.w_labels:
                z.tx(s.wk, t, Rect(flaeche.x + (22 if s.titel_links else 4), y - 7, s.wb + 4, 14), "right")
    return gitter_rects


def _sekundaerachse(s: _Stand) -> None:
    """Sekundärachse mit Teilstrichen und Beschriftung zeichnen, sofern vorhanden."""
    z, b, p = s.z, s.b, s.p
    if s.sek:
        s0, s1, ss = s.skalen[1]
        for i in range(int(round((s1 - s0) / ss)) + 1):
            m = s0 + i * ss
            z.text_(s.beschr(m, 1), Rect(p.right + 4, s.y_von(m, 1) - 7, s.sek_b, 14), "left")
        b.draw_line(Point(p.right, p.y), Point(p.right, p.bottom), Style(color=z.achse, width=1))


def _rubrikenachse(s: _Stand) -> None:
    """Beschriftung der Rubrikenachse, die Flächen beider Achsen und die Achsentitel."""
    z, b, p, flaeche, gruppe = s.z, s.b, s.p, s.flaeche, s.gruppe
    for j, k in enumerate(s.kat):                                                  # Rubrikenachse
        mitte = (p.bottom - (s.idx(j) + 0.5) * gruppe) if s.waagrecht else (p.x + (s.idx(j) + 0.5) * gruppe)
        if not s.k_sichtbar or not s.k_labels:
            continue
        if s.waagrecht:
            z.tx(s.kk, str(k), Rect(flaeche.x + 4, mitte - 7, s.kat_breit + 4, 14), "right")
        else:
            z.tx(s.kk, str(k), Rect(mitte - gruppe / 2, p.bottom + 4, gruppe, 14), "center", "top")
    z.teil("achse_horizontal", Rect(p.x, p.bottom, p.width, s.unten_h))
    z.teil("achse_vertikal", Rect(p.x - s.links, p.y, s.links, p.height))
    if s.titel_unten:
        z.text_("Werte" if s.waagrecht else "Rubriken", Rect(p.x, p.bottom + s.unten_h - 16, p.width, 16), "center", "top")
    if s.titel_links:
        b.push_state(translate=Point(flaeche.x + 10, p.y + p.height / 2), rotate=-90)
        z.text_("Rubriken" if s.waagrecht else "Werte", Rect(-p.height / 2, -8, p.height, 16), "center")
        b.pop_state()


def _saeulenraster(s: _Stand) -> None:
    """Breite und Spalten der Säulen je Rubrik. Lücke: Angabe der ersten Reihe mit eigener Lücke, sonst des Diagramms."""
    v, spez = s.v, s.spez
    luecke_pro = next((float((s.rf(i).get("reihe") or {}).get("luecke")) for i in range(len(s.namen)) if (s.rf(i).get("reihe") or {}).get("luecke") is not None), None)
    luecke = float(luecke_pro if luecke_pro is not None else (v["luecke"] if v["luecke"] is not None else 150.0)) / 100.0
    saeulen = [i for i, sp in enumerate(spez) if sp[0] == "saeule"]
    s.gruppierte = [i for i in saeulen if not spez[i][1]]
    s.stapel_achsen = sorted({spez[i][2] for i in saeulen if spez[i][1]})
    s.spalten = (len(s.gruppierte) + len(s.stapel_achsen)) or 1
    s.breite = s.gruppe / (s.spalten + luecke)


def _reihen(s: _Stand) -> None:
    """Die Reihen zeichnen: Flächen und Säulen zuerst, dann Linien und Marken (wie in Office)."""
    reihenfolge = sorted(range(len(s.namen)), key=lambda i: {"flaeche": 0, "saeule": 1, "linie": 2}[s.spez[i][0]])
    s.gemerkt = {}
    for i in reihenfolge:
        art_i, gest, sk, punkte, linie, glatt, blase = s.spez[i]
        k = 1 if sk else 0
        fmt = s.rf(i)
        opt = fmt.get("reihe") or {}
        glatt = bool(opt["glatt"]) if "glatt" in opt else glatt
        punkte = bool(opt["punkte"]) if "punkte" in opt else punkte
        farbe = reihenfarbe(s.v, i, s.nr(i))
        s.gemerkt[i] = []
        if art_i == "saeule":
            _saeulen_reihe(s, i, k, gest, sk, fmt, farbe)
        else:
            _punkt_reihe(s, i, k, (art_i, gest, punkte, linie, glatt, blase), fmt, farbe)


def _saeulen_reihe(s: _Stand, i: int, k: int, gest: bool, sk: bool, fmt: dict, farbe: tuple) -> None:
    """Säulen oder Balken einer Reihe zeichnen, gruppiert oder gestapelt."""
    z, b, p, gruppe, breite = s.z, s.b, s.p, s.gruppe, s.breite
    spalte = s.gruppierte.index(i) if not gest else len(s.gruppierte) + s.stapel_achsen.index(sk)
    versatz = (gruppe - breite * s.spalten) / 2 + spalte * breite
    balken = []
    for j in range(s.n):
        a0, a1 = s.pos(min(s.unten[i][j], s.oben[i][j]), k), s.pos(max(s.unten[i][j], s.oben[i][j]), k)
        if not gest and s.lo > 0:
            a0 = 0.0
        if s.w_umkehr and k == 0:
            a0, a1 = min(a0, a1), max(a0, a1)
        jj = s.idx(j)
        if s.waagrecht:
            rect = Rect(p.x + a0 * p.width, p.bottom - jj * gruppe - versatz - breite, (a1 - a0) * p.width, breite)
        else:
            rect = Rect(p.x + jj * gruppe + versatz, p.bottom - a1 * p.height, breite, (a1 - a0) * p.height)
        if DF.hat_effekte(fmt):
            DF.effekte_hinter(b, rect, fmt, farbe)
        st = DF.fuell_style(fmt.get("fuell"), rect) if "fuell" in fmt else Style(color=farbe, width=0, filled=True)
        if st is not None:
            b.draw_rect(rect, st)
        if "linie" in fmt:
            DF.rahmen_zeichnen(b, rect, fmt["linie"])
        balken.append(rect)
        s.gemerkt[i].append((rect.x + rect.width / 2, rect.y, s.werte[i][j], rect) if not s.waagrecht else (rect.right, rect.y + rect.height / 2, s.werte[i][j], rect))
    z.teil(f"balken_{s.nr(i)}", balken)
    z.teil(f"reihe_{s.nr(i)}", Rect(p.x, min((r_.y for r_ in balken), default=p.y), p.width, p.height) if balken else p)
    if fmt.get("weich"):
        z.melden("Weiche Kanten an Diagrammreihen werden in dieser Ausgabe nicht dargestellt.")


def _punkt_reihe(s: _Stand, i: int, k: int, merkmale: tuple, fmt: dict, farbe: tuple) -> None:
    """Eine Reihe aus Punkten: Fläche, Linie, Blasen oder Marken."""
    art_i, gest, punkte, linie, glatt, blase = merkmale
    z, b, p = s.z, s.b, s.p
    pts = [(p.x + (s.idx(j) + 0.5) * s.gruppe, s.y_von(s.oben[i][j], k)) for j in range(s.n)]
    pts_sortiert = sorted(pts)
    s.gemerkt[i] = [(pts[j][0], pts[j][1], s.werte[i][j], None) for j in range(s.n)]
    lf = fmt.get("linie")
    lstil = DF.linie_stile(lf, farbe, 2.5)
    lfarbe = lstil[0].color if lstil else farbe
    lbreite = lstil[0].width if lstil else 2.5
    strich = (lf, lstil, lfarbe, lbreite)
    if art_i == "flaeche":
        _flaeche(s, i, k, gest, fmt, farbe, pts, pts_sortiert, strich)
    elif linie and len(pts) > 1:
        _linie(s, fmt, farbe, pts, pts_sortiert, glatt, blase, strich)
    if blase:
        maxw = max((abs(x) for x in s.werte[i]), default=1.0) or 1.0
        for (x, y), w in zip(pts, s.werte[i]):
            rr = 4 + 14 * math.sqrt(abs(w) / maxw)
            b.draw_ellipse(Point(x, y), rr, rr, Style(color=(farbe[0], farbe[1], farbe[2], 170), width=1, filled=True, outline=farbe))
    elif punkte or (not linie and art_i == "linie"):
        for x, y in pts:
            _marke(z, x, y, farbe)
    z.teil(f"reihe_{s.nr(i)}", Rect(p.x, min(q[1] for q in pts), p.width, max(1.0, max(q[1] for q in pts) - min(q[1] for q in pts))))


def _flaeche(s: _Stand, i: int, k: int, gest: bool, fmt: dict, farbe: tuple, pts: list, pts_sortiert: list, strich: tuple) -> None:
    """Flächendiagramm einer Reihe zeichnen, mit Randlinie."""
    lf, _lstil, lfarbe, lbreite = strich
    b, p, lo = s.b, s.p, s.lo
    ops = [("M", pts_sortiert[0][0], s.y_von(s.unten[i][0] if gest else max(lo, 0.0), k))] + [("L", q[0], q[1]) for q in pts_sortiert]
    ops += [("L", pts_sortiert[-1][0], s.y_von(s.unten[i][-1] if gest else max(lo, 0.0), k)), ("Z",)]
    bb = Rect(p.x, min(q[1] for q in pts), p.width, max(1.0, p.bottom - min(q[1] for q in pts)))
    fst = DF.fuell_style(fmt.get("fuell"), bb) if "fuell" in fmt else Style(color=(farbe[0], farbe[1], farbe[2], 190), width=0, filled=True)
    if fst is not None:
        b.draw_path(ops, fst, True, True)
    if len(pts) > 1:
        b.draw_path([("M", pts_sortiert[0][0], pts_sortiert[0][1])] + [("L", q[0], q[1]) for q in pts_sortiert[1:]], Style(color=lfarbe, width=1.5 if not lf else lbreite, join="round"), True, True)


def _linie(s: _Stand, fmt: dict, farbe: tuple, pts: list, pts_sortiert: list, glatt: bool, blase: bool, strich: tuple) -> None:
    """Linienzug einer Reihe zeichnen, gerade oder geglättet."""
    lf, lstil, lfarbe, lbreite = strich
    b = s.b
    ops = _glatt(pts_sortiert) if glatt else [("M", pts_sortiert[0][0], pts_sortiert[0][1])] + [("L", q[0], q[1]) for q in pts_sortiert[1:]]
    if DF.hat_effekte(fmt) and not blase:
        _linien_effekte(s, fmt, ops, pts)
    stile = lstil or [Style(color=farbe, width=2.5)]
    gesamt_b = float((lf or {}).get("breite", 0.75)) * DF.PX  # noqa: F841
    for st, _off in zip(stile, DF.versatz(lf)):
        b.draw_path(ops, dataclasses_ersetzen(st, cap="round" if st.cap == "flat" and not lf else st.cap, join="round" if not lf else st.join), True, True)
    if lf:                                                                  # Pfeile am Anfang und am Ende der Linie
        gr_a = lf.get("pfeil_groesse_anfang", lf.get("pfeil_groesse", 1.0))
        gr_e = lf.get("pfeil_groesse_ende", lf.get("pfeil_groesse", 1.0))
        if len(pts_sortiert) > 1:
            DF.pfeil_zeichnen(b, pts_sortiert[-1], pts_sortiert[-2], str(lf.get("pfeil_ende") or ""), gr_e, lfarbe, lbreite)
            DF.pfeil_zeichnen(b, pts_sortiert[0], pts_sortiert[1], str(lf.get("pfeil_anfang") or ""), gr_a, lfarbe, lbreite)


def _linien_effekte(s: _Stand, fmt: dict, ops: list, pts: list) -> None:
    """Schatten und Leuchten hinter einer Linienreihe; was diese Ausgabe nicht darstellt, wird gemeldet."""
    b, p = s.b, s.p
    bbox = Rect(p.x, min(q[1] for q in pts), p.width, max(1.0, max(q[1] for q in pts) - min(q[1] for q in pts)))  # noqa: F841
    if fmt.get("schatten") or fmt.get("leuchten"):
        sch = DF.effekt(fmt, "schatten")
        gl = DF.effekt(fmt, "leuchten")
        if sch:
            a_ = math.radians(float(sch.get("winkel", 45)))
            b.draw_shadow(ops, DF.mit_deckkraft(farbe_rgba(sch.get("farbe")), sch.get("transparenz", 60)), float(sch.get("weich", 4)) * DF.PX * 0.6,
                          math.cos(a_) * float(sch.get("abstand", 4)) * DF.PX, math.sin(a_) * float(sch.get("abstand", 4)) * DF.PX)
        if gl:
            b.draw_shadow(ops, DF.mit_deckkraft(farbe_rgba(gl.get("farbe")), gl.get("transparenz", 60)), float(gl.get("groesse", 8)) * DF.PX, 0.0, 0.0)
    if fmt.get("reflektion") or fmt.get("d3") or fmt.get("weich"):
        s.z.melden("Spiegelung, 3D-Format und weiche Kanten an Linienreihen werden in dieser Ausgabe nicht dargestellt.")


def _trendlinien(s: _Stand) -> None:
    """Trendlinien der Reihen zeichnen, sofern eingeschaltet."""
    p = s.p
    if s.el.get("trendlinie") and not s.waagrecht:
        for i in range(len(s.namen)):
            farbe = reihenfarbe(s.v, i, s.nr(i))
            k = 1 if s.spez[i][2] else 0
            verlauf = [(p.x + (stelle + 0.5) * s.gruppe, s.y_von(w, k)) for stelle, w in trend_punkte(s.ev["trend_art"], s.werte[i])]
            if len(verlauf) > 1:
                s.b.draw_path([("M", *verlauf[0])] + [("L", *q) for q in verlauf[1:]], Style(color=farbe, width=1.5, dash="dash", join="round"), True, True)


def _fehlerindikatoren(s: _Stand) -> None:
    """Fehlerindikatoren an den Datenpunkten zeichnen, sofern eingeschaltet."""
    b = s.b
    if s.el.get("fehlerindikatoren"):
        for i in range(len(s.namen)):
            for x, y, w, _rect in s.gemerkt.get(i, []):
                if s.waagrecht:
                    continue
                k = 1 if s.spez[i][2] else 0
                d_ = abs(s.y_von(w + fehler_spanne(s.ev["fehler_art"], s.werte[i], w), k) - s.y_von(w, k))
                st = Style(color=s.z.text, width=1.4)
                b.draw_line(Point(x, y - d_), Point(x, y + d_), st)
                b.draw_line(Point(x - 4, y - d_), Point(x + 4, y - d_), st)
                b.draw_line(Point(x - 4, y + d_), Point(x + 4, y + d_), st)


def _datenbeschriftungen(s: _Stand) -> None:
    """Datenbeschriftungen an den Datenpunkten zeichnen, sofern eingeschaltet."""
    z = s.z
    if s.v["labels"]:
        felder = []
        for i in range(len(s.namen)):
            for x, y, w, rect in s.gemerkt.get(i, []):
                feld, waagr, senkr = beschriftungsfeld(s.ev["labels_lage"], x, y, rect, s.waagrecht)
                felder.append(z.tx("datenbeschriftung", zahl_text(w, s.stellen), feld, waagr, senkr))
        if felder:
            z.teil("datenbeschriftung", Rect(min(f.x for f in felder), min(f.y for f in felder), max(f.right for f in felder) - min(f.x for f in felder), max(f.bottom for f in felder) - min(f.y for f in felder)))


def _achsenlinien(s: _Stand) -> None:
    """Achsenlinien (Format der Achsenteile)."""
    z, p = s.z, s.p
    for schl, (a_, b_) in ((s.wk, ((p.x, p.y), (p.x, p.bottom))), (s.kk, ((p.x, p.bottom), (p.right, p.bottom)))):
        stile = DF.linie_stile((z.tf.get(schl) or {}).get("linie"), z.achse, 1.0)
        for st in stile:
            s.b.draw_line(Point(*a_), Point(*b_), st)


def _datentabelle(s: _Stand) -> None:
    """Datentabelle unter der Rubrikenachse."""
    z, b, p, n, namen, ev = s.z, s.b, s.p, s.n, s.namen, s.ev
    if s.tabelle:
        ty = p.bottom + s.unten_h - 4
        namens_b = min(p.width * 0.3, max([z.breite(nm) for nm in namen] + [30.0]) + 26)
        sb = (p.width + s.links - namens_b - 8) / max(1, n)
        x0 = s.flaeche.x + 4
        for j, k in enumerate(s.kat):
            z.text_(str(k), Rect(x0 + namens_b + j * sb, ty, sb, TABELLE_ZEILE), "center")
        for i, nm in enumerate(namen):
            y = ty + (i + 1) * TABELLE_ZEILE
            b.draw_line(Point(x0, y), Point(x0 + namens_b + n * sb, y), Style(color=z.raster, width=1))
            if ev["datentabelle_symbole"]:                                         # Legendensymbol vor dem Reihennamen
                b.draw_rect(Rect(x0 + 4, y + 6, 8, 8), Style(color=reihenfarbe(s.v, i, s.nr(i)), width=0, filled=True))
            z.text_(nm, Rect(x0 + (17 if ev["datentabelle_symbole"] else 4), y, namens_b - 19, TABELLE_ZEILE), "left")
            for j in range(n):
                z.text_(zahl_text(s.werte[i][j]), Rect(x0 + namens_b + j * sb, y, sb, TABELLE_ZEILE), "center")


def kartesisch_zeichnen(z: Zeichenlauf, flaeche: Rect) -> None:
    """Diagramm mit Rubriken- und Wertachse (Säulen, Balken, Linien, Flächen, Punkte, Blasen) in die Fläche zeichnen."""
    s = _Stand(z, flaeche)
    _stapeln(s)
    _skalen_setzen(s)
    if not _bereich_setzen(s):
        return
    _gitter(s)
    _sekundaerachse(s)
    _rubrikenachse(s)
    _saeulenraster(s)
    _reihen(s)
    _trendlinien(s)
    _fehlerindikatoren(s)
    _datenbeschriftungen(s)
    _achsenlinien(s)
    _datentabelle(s)


def dataclasses_ersetzen(st: Style, **kw) -> Style:
    """Kopie des Stils mit geänderten Feldern."""
    import dataclasses
    return dataclasses.replace(st, **kw)
