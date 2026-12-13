"""Verzeichnisvorschau: das weiße Blatt, auf dem ein Fenster fertig gesetzte Verzeichniszeilen zeigt — Einzug je Ebene, Seitenzahl rechtsbündig
mit Füllzeichen davor, auf Spalten verteilt. Die Zeilen setzt der Programmkern; der Baustein zeichnet sie nur. Größe, Schrift, Abstände und Farbe
kommen aus den zentralen Maßen und Farben.

    v = VerzeichnisVorschau()
    v.zeigen(((1, "Atmosphäre", ""), (2, "Erde", "4")), spalten=1, fuellzeichen=".")"""
from __future__ import annotations

from collections.abc import Iterable
from math import ceil

from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QColor, QFontMetricsF, QPainter

from vcl.oberflaeche.widgets.bausteine.abstaende import (ABSTAND_KLEIN, ABSTAND_VORSCHAU_VERZEICHNIS, EINZUG_VORSCHAU_VERZEICHNIS,
    HOEHE_VORSCHAU_VERZEICHNIS, SCHRIFT_VORSCHAU_VERZEICHNIS)
from vcl.oberflaeche.widgets.bausteine.farben import Farbe

from .dialog_rahmen import VorschauFlaeche


class VerzeichnisVorschau(VorschauFlaeche):
    """Vorschaublatt für Verzeichniszeilen ``(Ebene, Text, Seite)``."""

    def __init__(self):
        """Baut VerzeichnisVorschau auf."""
        super().__init__(self._male, HOEHE_VORSCHAU_VERZEICHNIS)
        self._zeilen: tuple[tuple[int, str, str], ...] = ()
        self._spalten = 1
        self._fuell = ""

    def zeigen(self, zeilen: Iterable[tuple[int, str, str]], spalten: int = 1, fuellzeichen: str = "") -> None:
        """Neue Zeilen zeigen; ``fuellzeichen`` steht vor rechtsbündigen Seitenzahlen."""
        self._zeilen, self._spalten, self._fuell = tuple(zeilen), max(1, int(spalten)), fuellzeichen
        self.update()

    def _male(self, p: QPainter, r) -> None:
        """Die Zeilen in Spalten malen; rechtsbündige Seitenzahlen mit Füllzeichen davor."""
        if not self._zeilen:
            return
        f = p.font(); f.setPixelSize(SCHRIFT_VORSCHAU_VERZEICHNIS); p.setFont(f)
        fm = QFontMetricsF(f)
        p.setPen(QColor(Farbe.TINTE_DUNKEL))
        breite = (r.width() - ABSTAND_VORSCHAU_VERZEICHNIS * (self._spalten - 1)) / self._spalten
        je_spalte = ceil(len(self._zeilen) / self._spalten)
        hoehe = fm.height()
        for i, (ebene, text, seite) in enumerate(self._zeilen):
            sp, nr = divmod(i, je_spalte)
            links = r.left() + sp * (breite + ABSTAND_VORSCHAU_VERZEICHNIS)
            x = links + EINZUG_VORSCHAU_VERZEICHNIS * (ebene - 1)
            y = r.top() + nr * (hoehe + ABSTAND_VORSCHAU_VERZEICHNIS)
            if y + hoehe > r.bottom():
                continue
            rechts = links + breite
            seite_breite = fm.horizontalAdvance(seite) + ABSTAND_KLEIN if seite else 0
            gekuerzt = fm.elidedText(text, Qt.ElideRight, max(0, rechts - seite_breite - x))
            p.drawText(QRectF(x, y, max(0, rechts - x), hoehe), Qt.AlignLeft | Qt.AlignVCenter, gekuerzt)
            if not seite:
                continue
            p.drawText(QRectF(links, y, breite, hoehe), Qt.AlignRight | Qt.AlignVCenter, seite)
            if self._fuell:
                von, bis = x + fm.horizontalAdvance(gekuerzt) + ABSTAND_KLEIN, rechts - seite_breite
                anzahl = max(0, int((bis - von) // fm.horizontalAdvance(self._fuell)))
                p.drawText(QRectF(von, y, max(0, bis - von), hoehe), Qt.AlignLeft | Qt.AlignVCenter, self._fuell * anzahl)
