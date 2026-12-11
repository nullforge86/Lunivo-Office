"""Text eines freien Objekts (Textfeld, Form) im Kern: ein kleines Dokument in der Größe des Feldes (Innenabstand = Seitenrand), gesetzt von der
Layout-Engine und gezeichnet wie der Fließtext — mit allen Angaben der Texttools (Läufe, Vorlage, Kontur, Schatten, Spiegelung, Leuchten, Liste, Einzug,
Zeilenabstand, Ausrichtung, Textrichtung). Dazu Schreibmarke, Markierung, Treffertest und Zeilenwechsel für das Schreiben im Objekt.

Stellen zählen im Gesamttext der Läufe (Absätze durch ``\\n`` getrennt); Koordinaten gelten im Feld des Objekts (oben links = 0, 0)."""
from __future__ import annotations

import math

from core.dokument import Absatz, Lauf, neues_dokument
from core.dokument.abschnitte import PageSettings
from core.geometrie import Point, Rect
from core.objekte.anordnung import ImageObject
from core.objekte.formen import formtext_daten
from core.objekte.textfelder.modell import gedreht, innen, zeichen_dict
from core.objekte.wordart import WORDART_VORLAGEN
from core.textsatz import TextLayoutEngine
from core.layout.drucklayout.ausgabe import RenderTarget, WordartText, anzeige_laeufe, listenmarken, zeilen_laeufe, zeichne_listenmarke, zeichne_zeile
from core.layout.drucklayout.marke import CURSOR_BREITE
from core.layout.drucklayout.satzlauf import LayoutEngine

PX_MM = 25.4 / 96.0                                                 # Bildpunkte (96 dpi) → Millimeter
EFFEKTE = ("schatten", "reflektion", "leuchten")                     # Texteffekte des ganzen Objekts: jedes Zeichen trägt sie (wie im Fließtext)
HOCH = 100000.0                                                      # Höhe des Satzes: der Text läuft über das Feld, statt auf eine zweite Seite zu fallen


class ObjektText:
    """Der gesetzte Text eines Objekts. ``d``: Angaben des Textes (Schlüssel der Texttools), ``laeufe``: die gezeigten Läufe, ``b`` × ``h``: das Feld,
    ``standard_farbe``: Textfarbe ohne eigene Angabe, ``mittig``: senkrecht in der Mitte (Text einer Form), ``farbe_ueber``: alle Zeichen in dieser Farbe."""

    def __init__(self, d: dict, laeufe: list, b: float, h: float, standard_farbe: str, mittig: bool = False, engine: TextLayoutEngine | None = None,
                 farbe_ueber: str | None = None):
        """Den Text setzen."""
        self.richtung = "senkrecht_rl" if d.get("richtung") == "vertikal" else d.get("richtung")
        self.feld_b, self.feld_h = b, h
        if gedreht(self.richtung):                                     # gedreht: waagerecht gesetzt in den getauschten Maßen, beim Zeichnen gedreht
            b, h = h, b
        vorlage = WORDART_VORLAGEN[int(d["vorlage"])] if d.get("vorlage") is not None else None
        self.farbe = d.get("fuell") if d.get("fuell") else (vorlage[1] if vorlage and "fuell" not in d else d.get("farbe", standard_farbe))
        li, ob, re_, un = innen(d)
        self.innen_oben = ob
        breit = max(10.0, b - li - re_)
        seite = PageSettings(width_mm=(li + breit + min(4.0, breit * 0.01) + re_) * PX_MM, height_mm=HOCH * PX_MM,
                             margin_left_mm=li * PX_MM, margin_right_mm=re_ * PX_MM, margin_top_mm=ob * PX_MM, margin_bottom_mm=un * PX_MM)
        self.dok = neues_dokument(seite)                                # kleine Toleranz in der Breite: Schriftmaße weichen um Bruchteile ab
        af: dict = {"ausrichtung": "block" if d.get("ausr") in ("block", "verteilt") else d.get("ausr") if d.get("ausr") in ("mitte", "rechts") else "links"}
        if d.get("einzug"):
            af["einzug_links"] = 24.0 * int(d["einzug"])
        if d.get("zeilenabstand"):
            af.update({"zeilenabstand_art": "vielfach", "zeilenabstand": float(d["zeilenabstand"]) * 100})
        effekt = {k: v for k, v in (d.get("effekt") or {}).items() if k in EFFEKTE and v}

        def zeichen(lauf: dict) -> dict:
            """Zeichenformat eines Laufs im Dokumentenmodell, mit den Effekten des Objekts."""
            z = zeichen_dict(d, lauf, vorlage, farbe_ueber, self.farbe)
            if effekt:
                z["effekt"] = {**effekt, **(z.get("effekt") or {})}
            return z
        zeilen = zeilen_laeufe(laeufe) or [[]]
        self.marken = listenmarken(d.get("liste"), len(zeilen))
        self.ids: list[int] = []
        self.laengen: list[int] = []
        bloecke = []
        for marke, zl in zip(self.marken, zeilen):
            inhalte = [Lauf(marke, zeichen({}))] if marke else []
            inhalte += [Lauf(r["t"], zeichen(r)) for r in zl]
            a = Absatz(self.dok.neue_id(), inhalte, dict(af))
            bloecke.append(a)
            self.ids.append(a.id)
            self.laengen.append(sum(len(r["t"]) for r in zl))
        self.dok.abschnitte[0].bloecke = bloecke
        self.layout = LayoutEngine(engine)
        self.erg = self.layout.berechnen(self.dok)
        self.versatz = 0.0
        if mittig:                                                       # in die Mitte rücken; passt der Text nicht, bleibt er oben
            plaetze = self._plaetze()
            if plaetze:
                oben = plaetze[0].rect.y
                self.versatz = max(0.0, (h - (self.text_hoehe() - oben)) / 2 - oben)

    # ---- Satz ---------------------------------------------------------------------------------------------------------------------------------
    def _plaetze(self) -> list:
        """Die Zeilen auf dem Feld (erste Seite des kleinen Dokuments)."""
        return [p for p in self.erg.seiten[0].plaetze if p.art == "zeile" and not p.kopie]

    def text_hoehe(self) -> float:
        """Obere Kante des Feldes bis zur Unterkante der letzten Zeile (ohne Versatz)."""
        return max([p.rect.bottom for p in self._plaetze()] + [self.innen_oben])

    def zeichnen(self, b: RenderTarget, rect: Rect) -> None:
        """Den Text in das Feld ``rect`` zeichnen (Zeilen und Listenmarken wie im Fließtext), gedreht nach der Textrichtung."""
        b.push_state(translate=self._ursprung(rect), rotate=self._grad())
        for p in self._plaetze():
            ort = self.erg.absaetze[p.block_id]
            zeichne_zeile(b, ort.satz, p.zeile, Rect(p.rect.x, p.rect.y + self.versatz, p.rect.width, p.rect.height))
            if p.zeile == 0 and ort.marke:
                zeichne_listenmarke(b, self.layout.engine, ort.satz, ort.marke, ort.marke_x, p.rect)
        b.pop_state()

    def _grad(self) -> float:
        """Drehung des Textes: senkrecht im Uhrzeigersinn, ``dreh270`` dagegen."""
        return 0.0 if not gedreht(self.richtung) else 270.0 if self.richtung == "dreh270" else 90.0

    def _ursprung(self, rect: Rect) -> Point:
        """Wo die obere linke Ecke des (waagerecht) gesetzten Textes im gedrehten Feld liegt."""
        grad = self._grad()
        if grad == 90.0:
            return Point(rect.x + rect.width, rect.y)
        if grad == 270.0:
            return Point(rect.x, rect.y + rect.height)
        return Point(rect.x, rect.y)

    def _ins_feld(self, x: float, y: float) -> Point:
        """Punkt des Satzes → Punkt im Feld (Drehung)."""
        grad = self._grad()
        if grad == 90.0:
            return Point(self.feld_b - y, x)
        if grad == 270.0:
            return Point(y, self.feld_h - x)
        return Point(x, y)

    def _in_satz(self, x: float, y: float) -> Point:
        """Punkt im Feld → Punkt des Satzes (Drehung zurück)."""
        grad = self._grad()
        if grad == 90.0:
            return Point(y, self.feld_b - x)
        if grad == 270.0:
            return Point(self.feld_h - y, x)
        return Point(x, y)

    def _feldrechteck(self, x: float, y: float, w: float, h: float) -> Rect:
        """Rechteck des Satzes → Rechteck im Feld (bei Drehung mit getauschten Seiten)."""
        a, e = self._ins_feld(x, y), self._ins_feld(x + w, y + h)
        return Rect(min(a.x, e.x), min(a.y, e.y), abs(e.x - a.x), abs(e.y - a.y))

    # ---- Stellen --------------------------------------------------------------------------------------------------------------------------------
    def laenge(self) -> int:
        """Zeichen des Gesamttextes (Absatzwechsel zählen als ein Zeichen)."""
        return sum(self.laengen) + max(0, len(self.laengen) - 1)

    def _ort(self, pos: int) -> tuple[int, int, int]:
        """Stelle im Gesamttext → (Absatz im Feld, Id des Absatzes, Stelle im Absatz samt Listenmarke)."""
        pos = max(0, min(pos, self.laenge()))
        for i, n in enumerate(self.laengen):
            if pos <= n or i == len(self.laengen) - 1:
                return i, self.ids[i], len(self.marken[i]) + min(pos, n)
            pos -= n + 1
        return 0, self.ids[0], len(self.marken[0])

    def _stelle(self, absatz_id: int, index: int) -> int:
        """Stelle im Absatz → Stelle im Gesamttext (die Listenmarke selbst ist keine Stelle)."""
        i = self.ids.index(absatz_id)
        return sum(self.laengen[:i]) + i + max(0, min(index - len(self.marken[i]), self.laengen[i]))

    def _zeile(self, pos: int):
        """(Satz des Absatzes, Zeile, Rechteck der Zeile auf dem Feld, Stelle im Absatz) für eine Stelle; ``None``, wenn die Zeile nicht auf dem Feld steht."""
        _i, aid, index = self._ort(pos)
        ort = self.erg.absaetze.get(aid)
        if ort is None:
            return None
        zi = ort.satz.zeile_von(index)
        for seite, z, r in ort.zeilen:
            if seite == 0 and z == zi:
                return ort.satz, zi, r, index
        return None

    def marke(self, pos: int) -> Rect | None:
        """Rechteck der Schreibmarke vor der Stelle ``pos`` (im Feld)."""
        z = self._zeile(pos)
        if z is None:
            return None
        satz, zi, r, index = z
        return self._feldrechteck(r.x + satz.cursor_x(index, zi), r.y + self.versatz, CURSOR_BREITE, r.height)

    def auswahl(self, von: int, bis: int) -> list[Rect]:
        """Die Rechtecke der Markierung von ``von`` bis ``bis`` (im Feld)."""
        von, bis = min(von, bis), max(von, bis)
        aus: list[Rect] = []
        start = 0
        for i, aid in enumerate(self.ids):
            a, e = max(von, start), min(bis, start + self.laengen[i])
            if a <= e and (a < e or bis > start + self.laengen[i] >= von):
                ort = self.erg.absaetze.get(aid)
                m = len(self.marken[i])
                for seite, zi, r in (ort.zeilen if ort is not None else []):
                    zeile = ort.satz.zeilen[zi]
                    za, ze = max(a - start + m, zeile.box.start), min(e - start + m, zeile.ende)
                    if seite != 0 or za > ze:
                        continue
                    for x1, x2 in ort.satz.auswahl_x(za, ze, zi):
                        breite = max(x2 - x1, r.height / 4 if bis > start + self.laengen[i] and ze == zeile.ende else 0.0)
                        aus.append(self._feldrechteck(r.x + x1, r.y + self.versatz, breite, r.height))
            start += self.laengen[i] + 1
        return [r for r in aus if r.width > 0 or r.height > 0]

    def treffer(self, x: float, y: float) -> int:
        """Die Stelle am Punkt (im Feld): die nächste Zeile, darin das nächste Zeichen."""
        p = self._in_satz(x, y)
        t = self.erg.treffer(0, Point(p.x, p.y - self.versatz))
        return 0 if t is None else self._stelle(*t)

    def nachbarzeile(self, pos: int, schritt: int) -> int:
        """Die Stelle eine Zeile höher (``schritt`` -1) oder tiefer (1), so nah wie möglich unter der Schreibmarke."""
        z = self._zeile(pos)
        if z is None:
            return pos
        satz, zi, r, _index = z
        x = r.x + satz.cursor_x(_index, zi)
        ziel = r.y + self.versatz + r.height / 2 + schritt * r.height
        p = self._ins_feld(x, ziel)
        neu = self.treffer(p.x, p.y)
        if neu == pos or (schritt < 0 and neu > pos) or (schritt > 0 and neu < pos):
            return 0 if schritt < 0 else self.laenge()                 # erste oder letzte Zeile: an den Anfang oder das Ende
        return neu

    def zeilenrand(self, pos: int, ende: bool) -> int:
        """Anfang oder Ende der Zeile, in der die Stelle steht."""
        z = self._zeile(pos)
        if z is None:
            return pos
        satz, zi, _r, index = z
        zeile = satz.zeilen[zi]
        ziel = zeile.ende if ende else zeile.box.start
        if ende and ziel > zeile.box.start and satz.text[ziel - 1:ziel] in (" ", "\n", " ") and zi < len(satz.zeilen) - 1:
            ziel -= 1                                                    # vor dem Leerzeichen, an dem die Zeile umbricht
        return pos + (ziel - index)


def objekttext_satz(art: str, d: dict, b: float, h: float, engine: TextLayoutEngine | None = None) -> ObjektText | WordartText:
    """Der gesetzte Text eines Objekts der Art ``art`` mit den Angaben ``d`` im Feld ``b`` × ``h`` — so, wie ihn ``zeichne_objekt`` zeichnet: Textfeld
    oben, Form in der Mitte (ihre Füllung gehört nicht zum Text), WordArt wie ihr Bild."""
    if art == "wordart":
        return WordartText(d, engine, b, h, CURSOR_BREITE)
    if art == "form":
        return ObjektText(formtext_daten(d), anzeige_laeufe(d), b, h, "", mittig=True, engine=engine)
    return ObjektText(d, anzeige_laeufe(d), b, h, "", engine=engine)


class ObjektTextLage:
    """Der Text eines frei positionierten Objekts auf der Seite: sein Satz (``objekttext_satz``) mit Lage, Drehung und Spiegelung des Objekts.
    ``daten``: die Angabe des Objekts (der Text steht in ``daten["daten"]``), ``rect``: sein Rechteck auf der Seite. Punkte und Rechtecke in
    Seitenkoordinaten, Stellen im Gesamttext der Läufe."""

    def __init__(self, art: str, daten: dict, breite: float, hoehe: float, rect: Rect, engine: TextLayoutEngine | None = None):
        """Den Text setzen und die Lage des Objekts festhalten."""
        d = daten.get("daten") if isinstance(daten.get("daten"), dict) else {}
        self.satz = objekttext_satz(art, d, rect.width, rect.height, engine)
        self.rect = rect
        t = ImageObject.aus_angabe({**{k: v for k, v in daten.items() if k != "daten"}, "b": breite, "h": hoehe}, None).transform
        self.grad, self.spiegel_h, self.spiegel_v = float(t.rotation or 0.0), bool(t.flip_h), bool(t.flip_v)

    def _seite(self, x: float, y: float) -> Point:
        """Punkt im Objekt → Punkt auf der Seite (erst gespiegelt, dann um die Mitte gedreht)."""
        cx, cy = self.rect.width / 2, self.rect.height / 2
        dx, dy = (cx - x if self.spiegel_h else x - cx), (cy - y if self.spiegel_v else y - cy)
        a = math.radians(self.grad)
        return Point(self.rect.x + cx + dx * math.cos(a) - dy * math.sin(a), self.rect.y + cy + dx * math.sin(a) + dy * math.cos(a))

    def _objekt(self, x: float, y: float) -> Point:
        """Punkt auf der Seite → Punkt im Objekt."""
        cx, cy = self.rect.width / 2, self.rect.height / 2
        dx, dy = x - self.rect.x - cx, y - self.rect.y - cy
        a = math.radians(-self.grad)
        rx, ry = dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a)
        return Point(cx - rx if self.spiegel_h else cx + rx, cy - ry if self.spiegel_v else cy + ry)

    def _rechteck(self, r: Rect) -> Rect:
        """Rechteck im Objekt → umschließendes Rechteck auf der Seite."""
        ecken = [self._seite(x, y) for x, y in ((r.x, r.y), (r.right, r.y), (r.x, r.bottom), (r.right, r.bottom))]
        x0, y0 = min(p.x for p in ecken), min(p.y for p in ecken)
        return Rect(x0, y0, max(p.x for p in ecken) - x0, max(p.y for p in ecken) - y0)

    def enthaelt(self, x: float, y: float) -> bool:
        """Liegt der Punkt der Seite im Objekt?"""
        p = self._objekt(x, y)
        return 0.0 <= p.x <= self.rect.width and 0.0 <= p.y <= self.rect.height

    def laenge(self) -> int:
        """Zeichen des Gesamttextes."""
        return self.satz.laenge()

    def marke(self, pos: int) -> Rect | None:
        """Rechteck der Schreibmarke vor der Stelle ``pos`` auf der Seite: dieselbe Marke, um die Drehung des Objekts versetzt (quer ab 45°)."""
        r = self.satz.marke(pos)
        if r is None:
            return None
        m = self._seite(r.x + r.width / 2, r.y + r.height / 2)
        w, h = (r.height, r.width) if abs(math.sin(math.radians(self.grad))) > math.sqrt(0.5) else (r.width, r.height)
        return Rect(m.x - w / 2, m.y - h / 2, w, h)

    def auswahl(self, von: int, bis: int) -> list[Rect]:
        """Die Rechtecke der Markierung auf der Seite."""
        return [self._rechteck(r) for r in self.satz.auswahl(von, bis)]

    def treffer(self, x: float, y: float) -> int:
        """Die Stelle am Punkt der Seite."""
        p = self._objekt(x, y)
        return self.satz.treffer(p.x, p.y)

    def nachbarzeile(self, pos: int, schritt: int) -> int:
        """Die Stelle eine Zeile höher (-1) oder tiefer (1)."""
        return self.satz.nachbarzeile(pos, schritt)

    def zeilenrand(self, pos: int, ende: bool) -> int:
        """Anfang oder Ende der Zeile, in der die Stelle steht."""
        return self.satz.zeilenrand(pos, ende)
