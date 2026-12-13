"""Fenster „Inhaltsverzeichnis“: Füllzeichen, Ebenen anzeigen, Seitenzahlen anzeigen/rechtsbündig, Hyperlinks verwenden, „Optionen…“ (Fenster
„Optionen für Inhaltsverzeichnis“) und die Seitenansicht. Hier wird nur zusammengesetzt: Daten (``inhaltsverzeichnis.json``), Aktionen, Teile und
Raster (``beschriftung_aufbau``), Seitenansicht (Baustein ``VerzeichnisVorschau``), Knopfzeile, Ereignisse und Zustand.

    d = InhaltsverzeichnisDialog(parent, {"fuell": "punkt", "ebenen": 3, …}, (("Überschrift 1", 1), …), vorschau=fw.toc_vorschau)
    if d.exec(): d.ergebnis()            # die Einstellungen als dict

Das Fenster ändert das Dokument nicht; der Aufrufer setzt das Ergebnis um. ``vorschau(beispiele, einstellungen)`` liefert die Zeilen der
Seitenansicht so, wie der Kern sie setzt."""
from __future__ import annotations

from PySide6.QtWidgets import QDialog

from vcl.oberflaeche.widgets.bausteine.rahmen import VerzeichnisVorschau, knopfzeile
from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig, spalte
from vcl.oberflaeche.widgets.dialoge.verweise.beschriftung_aufbau import formular, teile
from vcl.oberflaeche.widgets.dialoge.verweise.inhaltsverzeichnis_aktionen import aktionen
from vcl.oberflaeche.widgets.dialoge.verweise.inhaltsverzeichnis_ereignisse import verbinden
from vcl.oberflaeche.widgets.dialoge.verweise.inhaltsverzeichnis_zustaende import auffrischen, ergebnis, fuellen


class InhaltsverzeichnisDialog(PanelFaehig, QDialog):
    """Einstellungen des Inhaltsverzeichnisses mit Seitenansicht; ``vorlagen``: (Name, Gliederungsebene) der Absatzvorlagen für „Optionen…“."""

    def __init__(self, parent=None, opt: dict | None = None, vorlagen=(), vorschau=None):
        """Baut InhaltsverzeichnisDialog auf."""
        super().__init__(parent)
        self.daten = lade("inhaltsverzeichnis")["inhaltsverzeichnis"]
        self.setWindowTitle(_t(self.daten["titel"]))
        self.vorlagen = tuple(vorlagen)
        self.vorschau_zeilen = vorschau or (lambda *_wahl: ())
        v = spalte("standard", self)
        self.teile = teile(self.daten, aktionen(self))
        self.teile["vorschau"] = VerzeichnisVorschau()
        v.addLayout(formular(self.daten["aufbau"], self.teile)); v.addStretch(1)
        v.addWidget(knopfzeile(self))
        fuellen(self, opt or {})
        verbinden(self)
        auffrischen(self)

    def ergebnis(self) -> dict:
        """Einstellungen des Verzeichnisses."""
        return ergebnis(self)
