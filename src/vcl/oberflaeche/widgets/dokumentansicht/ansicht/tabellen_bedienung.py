"""Tabellen auf dem Blatt bedienen: Griffe an der Tabelle, Spalten- und Zeilenränder ziehen, Tabelle zeichnen (Stift) und Linien löschen (Radiergummi).

Die Mischklasse ``TabellenBedienung`` gehört zur Zeichenfläche (``dokument_ansicht.py``). Lage und Maße der Zellen kommen aus dem Layoutergebnis (Plätze der Art
``zelle``). Die Zeichenfläche ändert das Dokument nie selbst: Sie ruft die Rückrufe auf, die der Editor mit Operationen der Bearbeitungssitzung belegt.

* Verschiebegriff oben links: Klick wählt die ganze Tabelle (Minileiste), Ziehen versetzt sie frei auf dem Blatt (der Text läuft darum herum), „+“ rechts und unten hängt eine Spalte bzw. Zeile an, der Aufziehgriff unten rechts
  ändert die Größe der ganzen Tabelle.
* Ränder zwischen Spalten und Zeilen lassen sich mit der Maus ziehen.
* Stift: ein Klick oder Zug über Zellenlinien bemalt sie mit dem gewählten Rahmenstift; ein abseits der Linien aufgezogenes Rechteck wird zur Tabelle.
  Radiergummi: ein Klick auf eine Zellenlinie verbindet die beiden Zellen daneben. Die Griffe der Tabelle bleiben dabei sichtbar.
"""
from __future__ import annotations

from PySide6.QtCore import QRectF, QPointF, Qt
from PySide6.QtGui import QColor, QCursor, QFont, QPainter, QPen

from PySide6.QtWidgets import QApplication

from writer.funktionen import bearbeiten as ST
from writer.tabellenwerkzeuge import ganze_tabelle_gewaehlt, tabelle_gewaehlt_zustaende, tabellen_zustand
from vcl.oberflaeche.widgets.bausteine.farben import Farbe, GRIFF_FLAECHE, KNOPF_SYMBOLFARBE, TABELLE_AKZENT, TABELLE_AKZENT_FLAECHE, TABELLE_GRIFF_RAND
from vcl.oberflaeche.widgets.bausteine.abstaende import ICON_NORMAL, RADIUS_ZEICHNUNG, STIFT_AUSWAHL, STIFT_BILDCHEN
import vcl.oberflaeche.widgets.bausteine.symbole as symbole

GRIFF = 14.0                    # Seitenlänge der Griffe (Bildpunkte der Ansicht)
RAND_TREFFER = 4.0              # Abstand zu einem Zellenrand, bis zu dem er getroffen wird
ZELLE_B, ZELLE_H = 56.0, 20.0   # Zellengröße beim Zeichnen mit dem Stift (Bildpunkte bei 100 %)
BLAU = QColor(*TABELLE_AKZENT)
GRIFF_SYMBOLE = {"move": "move", "spalte_plus": "plus", "zeile_plus": "plus", "aufziehen": "move-diagonal-2"}      # Griff → Symbol (Lucide-Katalog)


class TabellenBedienung:
    """Mausbedienung der Tabellen: Griffe, Linien ziehen und Auswahl."""
    def _tabelle_init(self) -> None:
        """Zustand der Tabellenbedienung anlegen."""
        self.tabelle_aktiv = lambda: None            # Rückruf: Id der Tabelle an der Schreibmarke (sonst ``None``)
        self.tabelle_aendern = None                  # Rückruf(Art, Tabellen-Id, Wert) nach dem Ziehen oder Klicken
        self.tabelle_waehlen = None                  # Rückruf(Tabellen-Id) beim Klick auf den Verschiebegriff
        self.tabelle_zeichnen = None                 # Rückruf(Stelle, Zeilen, Spalten, Breite bei 100 %) beim Loslassen des Stifts
        self.tabelle_linie_loeschen = None           # Rückruf(Tabellen-Id, (Zeile, Spalte), (Zeile, Spalte)) beim Klick des Radiergummis
        self.tabelle_linie_malen = None              # Rückruf(Tabellen-Id, (Zeile, Spalte), Kante) beim Klick des Stifts auf eine Linie
        self.tabelle_gezeichnet = None               # Rückruf(), nachdem der Stift eine Tabelle gezeichnet hat
        self.tabellen_modus_gemeldet = None          # Rückruf(), wenn Stift oder Radiergummi an- oder ausgeht
        self.tabellen_modus = None                  # None | "stift" | "radierer"
        self._tab_zug = None
        self._tab_per_griff = None                   # Id der Tabelle, die zuletzt über den Verschiebegriff gewählt wurde (bis zum nächsten Mausklick)

    def tabelle_taste_loeschen(self, rueckwaerts: bool) -> bool:
        """Rücktaste bei ganz gewählter Tabelle und Entf nach der Wahl über den Verschiebegriff löschen die Tabelle als Ganzes; sonst ``False`` (Entf leert
        dann wie gewohnt nur die Zellen)."""
        if self.nur_lesen or self.tabelle_aendern is None or tabellen_zustand(self.kennung) not in tabelle_gewaehlt_zustaende():
            return False
        zellen = ST.dok_zellen_im_bereich(self.kennung)
        per_griff = zellen is not None and zellen[0] == self._tab_per_griff          # über den Griff gewählt: auch eine Tabelle mit nur einer Zelle
        if zellen is None or not (per_griff or (rueckwaerts and ganze_tabelle_gewaehlt(self.kennung))):
            return False
        self._tab_per_griff = None
        self.tabelle_aendern("loeschen", zellen[0], None)
        return True

    # ---- Geometrie -------------------------------------------------------------------------------------------------------------------
    def _zellplaetze(self, tid: int) -> list:
        """[(Seite, Platz)] der Zellen der Tabelle (ohne wiederholte Kopfzeilen)."""
        return [(s.index, p) for s in self.ergebnis().seiten for p in s.plaetze if p.art == "zelle" and p.block_id == tid and not p.kopie]

    def _tabellen_rahmen(self, tid: int):
        """(Seite, Rechteck der Tabelle in Seitenkoordinaten) auf der ersten Seite, auf der sie steht; sonst ``None``."""
        zellen = self._zellplaetze(tid)
        if not zellen:
            return None
        seite = zellen[0][0]
        r = [p.rect for s, p in zellen if s == seite]
        x1, y1 = min(c.x for c in r), min(c.y for c in r)
        x2, y2 = max(c.right for c in r), max(c.bottom for c in r)
        return seite, QRectF(x1, y1, x2 - x1, y2 - y1)

    def _v(self, seite: int, x: float, y: float) -> QPointF:
        """Seitenpunkt in Ansichtskoordinaten."""
        b = self.blatt(seite)
        return QPointF(b.left() + x * self.zoom, b.top() + y * self.zoom)

    def _ansicht_rect(self, seite: int, r: QRectF) -> QRectF:
        """Seitenrechteck in Ansichtskoordinaten."""
        return QRectF(self._v(seite, r.x(), r.y()), self._v(seite, r.x() + r.width(), r.y() + r.height()))

    def tabellen_griffe(self) -> dict:
        """{Name: QRectF} der Griffe der Tabelle an der Schreibmarke in Koordinaten der Ansicht; leer ohne Tabelle."""
        tid = None if self.nur_lesen else self.tabelle_aktiv()
        rahmen = self._tabellen_rahmen(tid) if tid is not None else None
        if rahmen is None:
            return {}
        seite, r = rahmen
        a = self._ansicht_rect(seite, r)
        g = GRIFF
        return {"move": QRectF(a.left() - g - 4, a.top() - g - 4, g, g),
                "spalte_plus": QRectF(a.right() + 4, a.center().y() - g / 2, g, g),
                "zeile_plus": QRectF(a.center().x() - g / 2, a.bottom() + 4, g, g),
                "aufziehen": QRectF(a.right() + 4, a.bottom() + 4, g, g)}

    @staticmethod
    def _spanne(zelle, breit: bool) -> int:
        """Spalten- oder Zeilenspanne der Zelle."""
        return zelle.spaltenspanne if breit else zelle.zeilenspanne

    def _rand_bei(self, pos):
        """(Art, Tabelle, Index) des Zellenrands unter dem Punkt der Ansicht; Art ``spalte`` oder ``zeile``; ``Index``: letzte Spalte links bzw. letzte Zeile
        oberhalb des Rands. Sonst ``None``."""
        tid = None if self.nur_lesen else self.tabelle_aktiv()
        if tid is None:
            return None
        zeilen, spalten, spannen = ST.tabellenmasse(self.kennung, tid)
        for seite, p in self._zellplaetze(tid):
            if p.zeile < 0 or p.spalte < 0:
                continue
            zeilenspanne, spaltenspanne = spannen[(p.zeile, p.spalte)]
            a, b = self._v(seite, p.rect.right, p.rect.y), self._v(seite, p.rect.right, p.rect.bottom)
            if abs(pos.x() - a.x()) <= RAND_TREFFER and a.y() <= pos.y() <= b.y() and p.spalte + spaltenspanne < spalten:
                return "spalte", tid, p.spalte + spaltenspanne - 1
            a, b = self._v(seite, p.rect.x, p.rect.bottom), self._v(seite, p.rect.right, p.rect.bottom)
            if abs(pos.y() - a.y()) <= RAND_TREFFER and a.x() <= pos.x() <= b.x() and p.zeile + zeilenspanne < zeilen:
                return "zeile", tid, p.zeile + zeilenspanne - 1
        return None

    # ---- Zeichnen --------------------------------------------------------------------------------------------------------------------
    def tabellen_zeichnen(self, p: QPainter) -> None:
        """Griffe der Tabelle, die Vorschau beim Ziehen und die Stift-Vorschau (in Koordinaten der Ansicht)."""
        p.save()
        p.setRenderHint(QPainter.Antialiasing)
        if tabellen_zustand(self.kennung) in tabelle_gewaehlt_zustaende():            # als Ganzes gewählte Zellen: die ganze Zellfläche getönt (auch leere Zellen)
            zellen = ST.dok_zellen_im_bereich(self.kennung)
            if zellen is not None:
                gewaehlt = set(zellen[1])
                for seite, platz in self._zellplaetze(zellen[0]):
                    if (platz.zeile, platz.spalte) in gewaehlt:
                        r = platz.rect
                        p.fillRect(self._ansicht_rect(seite, QRectF(r.x, r.y, r.width, r.height)), QColor(*TABELLE_AKZENT_FLAECHE))
        for name, rc in self.tabellen_griffe().items():
            p.setPen(QPen(QColor(*TABELLE_GRIFF_RAND), 1))
            p.setBrush(QColor(*GRIFF_FLAECHE))
            p.drawRoundedRect(rc, RADIUS_ZEICHNUNG, RADIUS_ZEICHNUNG)
            symbole.in_rechteck(p, GRIFF_SYMBOLE[name], rc, KNOPF_SYMBOLFARBE, rand=2)      # Lucide statt Schriftzeichen ✥/+
        z = self._tab_zug
        if z is not None and z.get("vorschau") is not None:
            p.setPen(QPen(BLAU, STIFT_BILDCHEN, Qt.DashLine))
            p.setBrush(QColor(*TABELLE_AKZENT_FLAECHE))
            p.drawRect(z["vorschau"])
            if z["art"] == "stift":
                p.setPen(BLAU)
                p.drawText(z["vorschau"].adjusted(4, 2, 0, 0), Qt.AlignTop | Qt.AlignLeft, f"{z['zeilen']} × {z['spalten']}")
        elif z is not None and z["art"] in ("spalte", "zeile"):
            p.setPen(QPen(BLAU, STIFT_AUSWAHL, Qt.DashLine))
            if z["art"] == "spalte":
                p.drawLine(QPointF(z["start"].x() + z["delta"] * self.zoom, 0), QPointF(z["start"].x() + z["delta"] * self.zoom, self.height()))
            else:
                p.drawLine(QPointF(0, z["start"].y() + z["delta"] * self.zoom), QPointF(self.width(), z["start"].y() + z["delta"] * self.zoom))
        p.restore()

    # ---- Maus ------------------------------------------------------------------------------------------------------------------------
    def tabellen_maus_druecken(self, ev) -> bool:
        """Mausdruck an der Tabelle behandeln."""
        pos = ev.position()
        self._tab_per_griff = None
        if not self.nur_lesen and self._griff_druecken(pos):            # die Griffe gehen auch mit Stift oder Radiergummi in der Hand
            return True
        if self.tabellen_modus == "stift":
            if self.tabelle_linie_malen is not None and self._linie_bei(pos, aussen=True) is not None:
                self._tab_zug = {"art": "malen", "letzte": None, "vorschau": None}
                self._malen(pos)
                return True
            stelle = self.stelle(pos)
            if stelle is not None:
                self._tab_zug = {"art": "stift", "start": pos, "stelle": stelle, "vorschau": QRectF(pos, pos), "zeilen": 1, "spalten": 1}
            return True
        if self.tabellen_modus == "radierer":
            self._radieren(pos)
            return True
        if self.nur_lesen:
            return False
        rand = self._rand_bei(pos)
        if rand is not None:
            self._tab_zug = {"art": rand[0], "start": pos, "tid": rand[1], "index": rand[2], "vorschau": None, "delta": 0.0}
            return True
        return False

    def _malen(self, pos) -> None:
        """Die Linie unter dem Punkt bemalen, jede nur einmal, solange der Stift auf ihr bleibt."""
        linie = self._linie_bei(pos, aussen=True)
        if linie is not None and linie[:3] != self._tab_zug["letzte"]:
            self._tab_zug["letzte"] = linie[:3]
            self.tabelle_linie_malen(*linie[:3])

    def _griff_druecken(self, pos) -> bool:
        """Verschiebegriff, „+“ oder Aufziehgriff unter dem Punkt bedienen; ``False``, wenn dort keiner ist."""
        for name, rc in self.tabellen_griffe().items():
            if not rc.contains(pos):
                continue
            tid = self.tabelle_aktiv()
            if name == "move":                               # Klick wählt die Tabelle, Ziehen versetzt sie frei (entschieden beim Loslassen)
                seite, r = self._tabellen_rahmen(tid)
                self._tab_zug = {"art": "versetzen", "start": pos, "tid": tid, "seite": seite, "rect0": r, "vorschau": None}
            elif name in ("spalte_plus", "zeile_plus") and self.tabelle_aendern is not None:
                self.tabelle_aendern(name, tid, None)
            elif name == "aufziehen":
                seite, r = self._tabellen_rahmen(tid)
                self._tab_zug = {"art": "aufziehen", "start": pos, "tid": tid, "seite": seite, "rect0": r, "vorschau": self._ansicht_rect(seite, r), "faktor": (1.0, 1.0)}
            return True
        return False

    def tabellen_maus_bewegen(self, ev) -> bool:
        """Ziehen verfolgen."""
        z, pos = self._tab_zug, ev.position()
        if z is None:
            for name, rc in self.tabellen_griffe().items():
                if rc.contains(pos):
                    self.setCursor(Qt.SizeFDiagCursor if name == "aufziehen" else Qt.PointingHandCursor)
                    return True
            if self.tabellen_modus == "stift":
                self.setCursor(self._stiftzeiger())
                return True
            if self.tabellen_modus == "radierer":
                self.setCursor(Qt.PointingHandCursor)
                return True
            if self.nur_lesen:
                return False
            rand = self._rand_bei(pos)
            if rand is not None:
                self.setCursor(Qt.SplitHCursor if rand[0] == "spalte" else Qt.SplitVCursor)
                return True
            return False
        if z["art"] == "malen":
            self._malen(pos)
        elif z["art"] == "stift":
            r = QRectF(z["start"], pos).normalized()
            z["vorschau"] = r
            z["spalten"], z["zeilen"] = max(1, round(r.width() / self.zoom / ZELLE_B)), max(1, round(r.height() / self.zoom / ZELLE_H))
        elif z["art"] == "aufziehen":
            r0 = z["rect0"]
            fb = max(0.1, (r0.width() + (pos.x() - z["start"].x()) / self.zoom) / max(1.0, r0.width()))
            fh = max(0.1, (r0.height() + (pos.y() - z["start"].y()) / self.zoom) / max(1.0, r0.height()))
            z["faktor"] = (fb, fh)
            z["vorschau"] = self._ansicht_rect(z["seite"], QRectF(r0.x(), r0.y(), r0.width() * fb, r0.height() * fh))
        elif z["art"] == "versetzen":
            weg = pos - z["start"]
            if z["vorschau"] is not None or weg.manhattanLength() > QApplication.startDragDistance():      # erst ab der Ziehschwelle des Systems: ein Klick mit leichtem Zittern wählt nur
                self.setCursor(Qt.SizeAllCursor)
                z["vorschau"] = self._ansicht_rect(z["seite"], z["rect0"]).translated(weg)
        else:
            z["delta"] = ((pos.x() - z["start"].x()) if z["art"] == "spalte" else (pos.y() - z["start"].y())) / self.zoom
        self.update()
        return True

    def tabellen_maus_loslassen(self, ev) -> bool:
        """Ziehen abschließen."""
        z, self._tab_zug = self._tab_zug, None
        if z is None:
            return False
        if z["art"] == "malen":
            pass                                                  # der Stift bleibt in der Hand
        elif z["art"] == "stift":
            if self.tabelle_zeichnen is not None and z["vorschau"].width() > 6 and z["vorschau"].height() > 6:
                self.tabelle_zeichnen(z["stelle"], z["zeilen"], z["spalten"], z["vorschau"].width() / self.zoom)
                if self.tabelle_gezeichnet is not None:
                    self.tabelle_gezeichnet()
                self.tabellen_modus_setzen(None)                  # ein bloßer Klick daneben legt den Stift nicht weg
        elif z["art"] == "versetzen":
            if z["vorschau"] is None:
                if self.tabelle_waehlen is not None:
                    self.tabelle_waehlen(z["tid"])
                    self._tab_per_griff = z["tid"]
            elif self.tabelle_aendern is not None:                 # neue obere linke Ecke auf dem Blatt unter der Vorschau; Anker: der Absatz an dieser Stelle
                ecke = z["vorschau"].topLeft()
                seite = self._naechstes_blatt(ecke)
                blatt = self.blatt(seite)
                stelle = self.stelle(ecke)
                self.tabelle_aendern("versetzen", z["tid"], (seite, (ecke.x() - blatt.left()) / self.zoom, (ecke.y() - blatt.top()) / self.zoom,
                                                             stelle[0] if stelle is not None else None))
            self.unsetCursor()
        elif z["art"] == "aufziehen":
            if self.tabelle_aendern is not None and z["faktor"] != (1.0, 1.0):
                self.tabelle_aendern("skalieren", z["tid"], z["faktor"])
        elif self.tabelle_aendern is not None and abs(z["delta"]) > 0.5:
            self.tabelle_aendern(z["art"], z["tid"], (z["index"], z["delta"]))
        self.update()
        return True

    def tabellen_modus_setzen(self, modus: str | None) -> None:
        """``"stift"``, ``"radierer"`` oder ``None`` (aus)."""
        self.tabellen_modus = modus
        self._tab_zug = None
        if modus is None:
            self.unsetCursor()
        else:
            self.setCursor(self._stiftzeiger() if modus == "stift" else Qt.PointingHandCursor)
        self.update()
        if self.tabellen_modus_gemeldet is not None:
            self.tabellen_modus_gemeldet()

    @staticmethod
    def _stiftzeiger() -> QCursor:
        """Mauszeiger in Stiftform; die Spitze unten links ist der Treffpunkt."""
        bild = symbole.symbolbild("pencil", ICON_NORMAL, Farbe.SCHWARZ).pixmap(ICON_NORMAL, ICON_NORMAL)
        return QCursor(bild, 0, bild.height() - 1)

    def _radieren(self, pos) -> None:
        """Eine Zellenlinie unter dem Punkt löschen: die beiden Zellen daneben werden zu einer."""
        if self.tabelle_linie_loeschen is None:
            return
        linie = self._linie_bei(pos)
        if linie is None:
            return
        tid, (zeile, spalte), kante, (zeilenspanne, spaltenspanne) = linie
        nachbar = (zeile, spalte + spaltenspanne) if kante == "rechts" else (zeile + zeilenspanne, spalte)
        self.tabelle_linie_loeschen(tid, (zeile, spalte), nachbar)

    def _linie_bei(self, pos, aussen: bool = False):
        """(Tabellen-Id, (Zeile, Spalte), Kante, Spannen) der Zellenlinie unter dem Punkt, sonst ``None``. Innere Linien heißen ``rechts`` oder
        ``unten``; ``aussen``: auch der Rand der Tabelle zählt (dann auch ``links`` und ``oben``)."""
        masse: dict = {}                                                       # Tabellen-Id → (Zeilen, Spalten, Spannen), je Tabelle einmal geholt
        for s in self.ergebnis().seiten:
            for p in s.plaetze:
                if p.art != "zelle" or p.kopie or p.zeile < 0 or p.spalte < 0:
                    continue
                tid = p.block_id
                if tid not in masse:
                    masse[tid] = ST.tabellenmasse(self.kennung, tid)
                zeilen, spalten, spannen = masse[tid]
                zeilenspanne, spaltenspanne = spannen[(p.zeile, p.spalte)]
                stelle, spannen_hier = (p.zeile, p.spalte), (zeilenspanne, spaltenspanne)
                a, b = self._v(s.index, p.rect.right, p.rect.y), self._v(s.index, p.rect.right, p.rect.bottom)
                if abs(pos.x() - a.x()) <= RAND_TREFFER and a.y() <= pos.y() <= b.y() and (aussen or p.spalte + spaltenspanne < spalten):
                    return tid, stelle, "rechts", spannen_hier
                a, b = self._v(s.index, p.rect.x, p.rect.bottom), self._v(s.index, p.rect.right, p.rect.bottom)
                if abs(pos.y() - a.y()) <= RAND_TREFFER and a.x() <= pos.x() <= b.x() and (aussen or p.zeile + zeilenspanne < zeilen):
                    return tid, stelle, "unten", spannen_hier
                ecke = self._v(s.index, p.rect.x, p.rect.y)
                if aussen and p.spalte == 0 and abs(pos.x() - ecke.x()) <= RAND_TREFFER and ecke.y() <= pos.y() <= b.y():
                    return tid, stelle, "links", spannen_hier
                if aussen and p.zeile == 0 and abs(pos.y() - ecke.y()) <= RAND_TREFFER and ecke.x() <= pos.x() <= b.x():
                    return tid, stelle, "oben", spannen_hier
        return None
