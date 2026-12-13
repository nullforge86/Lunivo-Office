"""Fenster „Genko-Einstellung“ (Seitenlayout ▸ Seitengestaltung) wie in der Vorlage: Gitternetzlinien an oder aus, Formatvorlage, Rasterart und
Linienfarbe mit Vorschau daneben; darunter Papierformat und Ausrichtung der Seite und die Regeln zum Zeilenumbruch. Die Werte (Formatvorlagen,
Arten, Papierformate) kommen vom Aufrufer aus ``writer/werkzeugleisten/seitenlayout/werte.py``."""
from __future__ import annotations

from PySide6.QtCore import QSize
from PySide6.QtWidgets import QDialog, QLabel

from vcl.oberflaeche.widgets.bausteine.abstaende import BREITE_GENKO_DIALOG, GROESSE_GENKO_AUSRICHTUNG, GROESSE_GENKO_VORSCHAU
from vcl.oberflaeche.widgets.bausteine.felder import KachelFeld
from vcl.oberflaeche.widgets.bausteine.interaktion import haken_haken as haken
from vcl.oberflaeche.widgets.bausteine.rahmen import VorschauFlaeche, fussleiste
from vcl.oberflaeche.widgets.bausteine.schrift import text_label
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, PanelFaehig, reihe as _reihe, spalte as _spalte
from vcl.oberflaeche.widgets.menues.auswahl import FarbFeld
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld
from vcl.oberflaeche.widgets.menues.vorschaubilder import format_zeichner, genko_vorschau

AUSRICHTUNGEN = (("hoch", "&Hochformat"), ("quer", "&Querformat"))


def _beschriftet(text: str, feld) -> QLabel:
    """Beschriftung mit Kürzel, die zum Feld springt."""
    t = QLabel(text)
    t.setBuddy(feld)
    return t


class GenkoDialog(PanelFaehig, QDialog):
    """Dialog „Genko-Einstellung“; ``ergebnis()`` liefert Genko (oder ``None``), Papiermaße und Ausrichtung."""
    def __init__(self, parent, genko: dict | None, breite_mm: float, hoehe_mm: float, *, formate, standard, arten, farbe: str, papier: dict):
        """``formate``: (Zeilen, Zeichen) je Formatvorlage; ``standard``: die vorgewählte; ``arten``: (Schlüssel, Name) der Rasterarten;
        ``farbe``: Linienfarbe einer neuen Einstellung; ``papier``: Name → (Breite, Höhe) in Millimetern."""
        super().__init__(parent)
        self.setWindowTitle("Genko-Einstellung")
        self.setMinimumWidth(BREITE_GENKO_DIALOG)
        jetzt = genko or {}
        self._formate, self._papier, self._eigenes = list(formate), dict(papier), (min(breite_mm, hoehe_mm), max(breite_mm, hoehe_mm))
        v = _spalte("standard", self)

        self.an = haken("standard", "&Genko-Gitternetzlinien aktivieren", an=bool(genko), aktion=lambda _an: self._auffrischen())
        f = self.an.font(); f.setBold(True); self.an.setFont(f)
        v.addWidget(self.an)
        oben = self._oben = _reihe("inhalt")                         # Formular und Vorschau nebeneinander (in der Seitenleiste untereinander)
        g = FormularGitter()
        self.format = Auswahlfeld()
        for zeilen, zeichen in self._formate:
            self.format.addItem(f"{zeilen} x {zeichen} ({zeilen * zeichen} Wörter)")
        wahl = (int(jetzt.get("zeilen", 0)), int(jetzt.get("zeichen", 0)))
        self.format.setCurrentIndex(self._formate.index(wahl) if wahl in self._formate else self._formate.index(tuple(standard)))
        self.raster = Auswahlfeld()
        for schluessel, name in arten:
            self.raster.addItem(name, schluessel)
        self.raster.setCurrentIndex(max(0, self.raster.findData(jetzt.get("art", "raster"))))
        self.farbe = FarbFeld(jetzt.get("farbe", farbe) if genko else farbe, "Farbe der Gitternetzlinien", keine_text="Automatisch")
        for text, feld in (("&Formatvorlage", self.format), ("&Raster", self.raster), ("Farbe der &Gitternetzlinien", self.farbe)):
            g.zeile(_beschriftet(text, feld), feld)
        oben.addLayout(g)
        self.vorschau = VorschauFlaeche(lambda p, r: genko_vorschau(self._beschriftung(), self._quer(), self.raster.currentData(), self.farbe.farbe)(p, r),
                                        GROESSE_GENKO_VORSCHAU[1])
        self.vorschau.setMinimumWidth(GROESSE_GENKO_VORSCHAU[0])
        oben.addWidget(self.vorschau)
        v.addLayout(oben)

        v.addWidget(text_label("Seite", fett=True))
        s = FormularGitter(); s.einspaltig = True                       # Papierformat über die volle Breite, Ausrichtung darunter
        self.papierfeld = Auswahlfeld()
        for name in self._papier:
            self.papierfeld.addItem(name, name)
        name = next((n for n, (b, h) in self._papier.items() if abs(b - self._eigenes[0]) < 1 and abs(h - self._eigenes[1]) < 1), None)
        if name is None:                                            # ein anderes Papier der Seite bleibt wählbar und unverändert
            self.papierfeld.insertItem(0, f"{self._eigenes[0]:g} x {self._eigenes[1]:g} mm", "")
        self.papierfeld.setCurrentIndex(max(0, self.papierfeld.findData(name or "")))
        s.zeile(_beschriftet("&Papierformat", self.papierfeld), self.papierfeld)
        self.ausrichtung = KachelFeld(spalten=len(AUSRICHTUNGEN), groesse=QSize(*GROESSE_GENKO_AUSRICHTUNG))
        for schluessel, text in AUSRICHTUNGEN:
            self.ausrichtung.hinzu(schluessel, text.replace("&", ""), format_zeichner(schluessel == "quer")).setText(text)   # Name ohne, Beschriftung mit Kürzel
        self.ausrichtung.setze("quer" if breite_mm > hoehe_mm else "hoch")
        self.ausrichtung.gewaehlt.connect(lambda _k: self.vorschau.update())
        s.zeile(QLabel("Ausrichtung"), self.ausrichtung)
        v.addLayout(s)

        v.addWidget(text_label("Zeilenumbruch", fett=True))
        self.asiat = haken("standard", "&Asiatische Regeln zum Steuern von Anfangs- und Endzeichen verwenden", an=bool(jetzt.get("asiat", False)))
        self.haengend = haken("standard", "&Hängende Interpunktion zulassen", an=bool(jetzt.get("haengend", True)))
        v.addWidget(self.asiat)
        v.addWidget(self.haengend)
        fussleiste(self, v, ok_text="Bestätigen")
        for feld in (self.format, self.raster):
            feld.currentIndexChanged.connect(lambda _i: self.vorschau.update())
        self.farbe.farbeGeaendert.connect(lambda _f: self.vorschau.update())
        self._auffrischen()

    def kompakt_machen(self) -> None:
        """In der Seitenleiste (``ZusatzPanel``): Vorschau unter dem Formular und ohne Mindestbreite. So bekommt das Formular die ganze Breite der
        Leiste und stellt die Beschriftungen bei Bedarf über die Felder; nichts ragt über die Leiste hinaus."""
        self._oben.senkrecht_stellen()
        self.vorschau.setMinimumWidth(0)

    def _quer(self) -> bool:
        """Querformat gewählt."""
        return self.ausrichtung.aktuell() == "quer"

    def _beschriftung(self) -> str:
        """Die Formatvorlage kurz („20 x 20“) für die Vorschau."""
        zeilen, zeichen = self._formate[max(0, self.format.currentIndex())]
        return f"{zeilen} x {zeichen}"

    def _auffrischen(self) -> None:
        """Formatvorlage, Raster, Farbe und Vorschau gelten nur mit eingeschalteten Gitternetzlinien."""
        an = self.an.isChecked()
        for feld in (self.format, self.raster, self.farbe, self.vorschau):
            feld.setEnabled(an)

    def ergebnis(self) -> dict:
        """``genko`` (Wörterbuch der Seiteneinrichtung oder ``None``), ``breite_mm`` und ``hoehe_mm`` nach Papierformat und Ausrichtung."""
        b, h = self._papier.get(self.papierfeld.currentData() or "", self._eigenes)
        b, h = min(b, h), max(b, h)
        if self._quer():
            b, h = h, b
        genko = None
        if self.an.isChecked():
            zeilen, zeichen = self._formate[max(0, self.format.currentIndex())]
            genko = {"zeilen": zeilen, "zeichen": zeichen, "art": self.raster.currentData(), "farbe": self.farbe.farbe,
                     "asiat": self.asiat.isChecked(), "haengend": self.haengend.isChecked()}
        return {"genko": genko, "breite_mm": float(b), "hoehe_mm": float(h)}
