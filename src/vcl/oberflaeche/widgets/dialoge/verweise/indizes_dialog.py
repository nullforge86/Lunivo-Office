"""Fenster „Indizes“ nach der Vorlage: Index mit Typ (Einzug, Fortlaufend), Spalten, Sprache, Seitenzahlen rechtsbündig, Füllzeichen und
Seitenansicht; „Eintrag festlegen…“, „Automatisch markieren…“, „Abbrechen“, „OK“. Hier wird nur zusammengesetzt: Daten (``indizes.json``),
Aktionen, Teile und Raster (``beschriftung_aufbau``), Seitenansicht (Baustein ``VerzeichnisVorschau``), Knopfzeile, Ereignisse und Zustand.

    d = IndizesDialog(parent, optionen={…}, vorschau=fw.index_vorschau)
    d.automatisch()                      bei „Automatisch markieren…“ (das Fenster bleibt offen)
    if d.exec(): d.ergebnis()            # {"typ", "spalten", "sprache", "rechts", "fuell"}
    elif d.eintrag_festlegen: …          # „Eintrag festlegen…“: der Aufrufer öffnet „Indexeintrag festlegen“

Das Fenster ändert das Dokument nicht. ``vorschau(beispiele, einstellungen)`` liefert die Zeilen der Seitenansicht so, wie der Kern sie setzt."""
from __future__ import annotations

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QDialog

from vcl.oberflaeche.widgets.bausteine.rahmen import VerzeichnisVorschau, knopfzeile
from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig, spalte
from vcl.oberflaeche.widgets.dialoge.verweise.beschriftung_aufbau import formular, teile
from vcl.oberflaeche.widgets.dialoge.verweise.indizes_aktionen import aktionen
from vcl.oberflaeche.widgets.dialoge.verweise.indizes_ereignisse import indizes_verbinden
from vcl.oberflaeche.widgets.dialoge.verweise.indizes_zustaende import auffrischen, einstellungen, fuellen


class IndizesDialog(PanelFaehig, QDialog):
    """Einstellungen des Stichwortverzeichnisses mit Seitenansicht. Meldet ``automatisch``; ``eintrag_festlegen`` nach „Eintrag festlegen…“."""

    automatisch = Signal()

    def __init__(self, parent=None, optionen: dict | None = None, vorschau=None):
        """Baut IndizesDialog auf."""
        super().__init__(parent)
        self.daten = lade("indizes")["indizes"]
        self.setWindowTitle(_t(self.daten["titel"]))
        self.vorschau_zeilen = vorschau or (lambda *_wahl: ())
        self.eintrag_festlegen = False
        v = spalte("standard", self)
        self.teile = teile(self.daten, aktionen(self))
        self.teile["vorschau"] = VerzeichnisVorschau()
        v.addLayout(formular(self.daten["aufbau"], self.teile)); v.addStretch(1)
        v.addWidget(knopfzeile(self))
        fuellen(self, optionen or {})
        indizes_verbinden(self)
        auffrischen(self)

    def ergebnis(self) -> dict:
        """Einstellungen des Stichwortverzeichnisses."""
        return einstellungen(self)
