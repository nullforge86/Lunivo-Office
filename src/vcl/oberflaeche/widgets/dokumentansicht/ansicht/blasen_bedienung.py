"""Sprechblasen im Seitenrand (Kommentare, verfolgte Änderungen) auf der Zeichenfläche: Lage, Zeichnen und Bedienung.

Die Mischklasse ``BlasenBedienung`` gehört zur Zeichenfläche (``dokument_ansicht.py``). Die Blasen stehen rechts oder links neben jedem Blatt auf einem eigenen
Streifen, so nah wie möglich an der Stelle, auf die sie sich beziehen; Klick wählt die Textstelle, das Zeichen „☰“ öffnet das Menü des Kommentars,
Doppelklick bearbeitet ihn. Die Einstellungen kommen aus ``vcl/oberflaeche/rendering/formen/seite/sprechblasen.py`` (``konfig_lesen``)."""
from __future__ import annotations

from PySide6.QtCore import QRectF, Qt

from writer.funktionen import ansicht as AN
from writer.funktionen import bearbeiten as ST
from writer.werte import mm_zu_px as mm_to_px
import vcl.oberflaeche.rendering.formen.seite as SB
from writer.kommentarwerkzeuge import BlasenEinstellung, blasen_schrift, sammeln, aktiv, stapeln, breite_mm, messen, katalog, blasen_px


class BlasenBedienung:
    """Zeichnen und Anklicken der Sprechblasen am Seitenrand."""
    def _blasen_init(self) -> None:
        """Zustand der Sprechblasen anlegen."""
        self.blasen_konfig: BlasenEinstellung | None = None        # ``sprechblasen.konfig_lesen``; ``None``: keine Blasen
        self.blasen_schrift = "mittel"
        self.blasen_hook = None                       # Rückruf(Art, Kommentar-Id, globale Stelle): ``menue`` oder ``bearbeiten``
        self._blasen_treffer: list = []

    def blasen_breite(self) -> float:
        """Breite des Blasenrands."""
        return mm_to_px(breite_mm(self.blasen_konfig)) if self.blasen_konfig else 0.0

    def blasen_aktiv(self) -> bool:
        """Wahr, wenn Blasen angezeigt werden."""
        return bool(self.blasen_konfig) and aktiv(self.blasen_konfig)

    def blasen_vorhanden(self) -> bool:
        """Sind Sprechblasen eingeschaltet und gibt es im Dokument mindestens eine? Nur dann braucht die Ansicht Platz neben dem Blatt."""
        return self.blasen_aktiv() and bool(sammeln(self.kennung, self.blasen_konfig.verwenden))

    def _blasen_schrift(self):
        """Schrift der Blasen beim Zoom."""
        return blasen_schrift(max(7, int(blasen_px(self.blasen_schrift) * self.zoom)))

    def blasen_layout(self) -> list:
        """[(Blase, Rechteck in der Ansicht, y der Textstelle, x des Textendes)] aller Blasen, je Blatt gestapelt. ``y`` ist die Mitte der Zeile, ``x`` das Ende der
        kommentierten Stelle: dort beginnt die Linie zur Blase, so ist der Bezug zum Text sichtbar."""
        if not self.blasen_aktiv():
            return []
        erg = self.ergebnis()
        k = self.kennung
        rechts = self.blasen_konfig.rand == "Rechts"
        breite = self.blasen_breite() * self.zoom
        luecke = mm_to_px(katalog().luecke_mm) * self.zoom
        font = self._blasen_schrift()
        je_seite: dict[int, list] = {}
        for bl in sammeln(self.kennung, self.blasen_konfig.verwenden):
            pos = ST.stelle_von(k, bl.von)
            stelle = erg.cursor(pos.absatz_id, pos.versatz)
            if stelle is None:
                continue
            seite, p = stelle
            ende = AN.cursor_rechteck(k, ST.stelle_von(k, bl.bis))
            if ende is not None and ende[0] == seite:                                  # Ende der Stelle auf demselben Blatt: Linie beginnt dort (bei Blasen links am Anfang), sonst am Anfang
                x_text, y_mitte = (ende[1].x + ende[1].width if rechts else p.x), ende[1].y + ende[1].height / 2
            else:
                x_text, y_mitte = p.x, p.y
            blatt = self.blatt(seite)
            je_seite.setdefault(seite, []).append((bl, blatt.top() + p.y * self.zoom, blatt.left() + x_text * self.zoom, blatt.top() + y_mitte * self.zoom))
        aus = []
        for seite, liste in je_seite.items():
            blatt = self.blatt(seite)
            hoehen = [messen(bl, breite, font) for bl, _y, _x, _m in liste]
            ys = stapeln([y for _b, y, _x, _m in liste], hoehen, blatt.bottom())
            x = blatt.right() + luecke if rechts else blatt.left() - luecke - breite
            for (bl, _ytop, xtext, ymitte), y, h in zip(liste, ys, hoehen):
                aus.append((bl, QRectF(x, y, breite, h), ymitte, xtext))
        return aus

    def blasen_zeichnen(self, p) -> None:
        """Sprechblasen zeichnen."""
        self._blasen_treffer = []
        rechts = bool(self.blasen_konfig) and self.blasen_konfig.rand == "Rechts"
        font = self._blasen_schrift()
        for bl, r, y_text, x_text in self.blasen_layout():
            if self.blasen_konfig.linien:
                SB.verbindung(p, bl, x_text, y_text, r, rechts)                        # vom Ende der kommentierten Stelle quer über den Rand zur Blase
            SB.sprechblase_zeichnen(p, bl, r, font)
            self._blasen_treffer.append((r, bl))

    def _blatt_kante(self, r: QRectF, rechts: bool) -> float:
        """Kante neben dem Blatt."""
        luecke = mm_to_px(katalog().luecke_mm) * self.zoom
        return r.left() - luecke if rechts else r.right() + luecke

    def blase_bei(self, pos):
        """Blase an der Position."""
        for r, bl in self._blasen_treffer:
            if r.contains(pos):
                return r, bl
        return None

    def blasen_maus_druecken(self, ev) -> bool:
        """Mausklick auf eine Blase behandeln."""
        treffer = self.blase_bei(ev.position())
        if treffer is None:
            return False
        r, bl = treffer
        if bl.kid is not None and SB.menue_rect(r).contains(ev.position()) and self.blasen_hook is not None:
            self.blasen_hook("menue", bl.kid, ev.globalPosition().toPoint())
        else:
            ST.auswahl_setzen(self.kennung, ST.stelle_von(self.kennung, bl.von), ST.stelle_von(self.kennung, bl.bis))
            self.nach_bewegung()
        return True

    def blasen_doppelklick(self, ev) -> bool:
        """Doppelklick auf eine Blase behandeln."""
        treffer = self.blase_bei(ev.position())
        if treffer is None or treffer[1].kid is None or self.blasen_hook is None:
            return False
        self.blasen_hook("bearbeiten", treffer[1].kid, ev.globalPosition().toPoint())
        return True
