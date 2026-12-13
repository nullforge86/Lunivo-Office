"""Fenster „Optionen für Inhaltsverzeichnis“ (Knopf „Optionen…“ im Fenster „Inhaltsverzeichnis“): Inhaltsverzeichnis bilden aus Formatvorlagen
(je Vorlage die Inhaltsverzeichnisebene, ✓ vor den aufgenommenen), Gliederungsebenen und Verzeichniseintragsfeldern; „Zurücksetzen“ stellt die
Vorgabe her. Hier wird nur zusammengesetzt: Daten (``inhaltsverzeichnis.json``), Aktionen, Teile und Raster (``beschriftung_aufbau``), Knopfzeile,
Ereignisse und Zustand.

    d = InhaltsverzeichnisOptionenDialog(parent, {"ebenen": 3, "aus_vorlagen": True, …}, (("Überschrift 1", 1), …), hoechste=9)
    if d.exec(): d.ergebnis()   # aus_vorlagen, aus_gliederung, aus_feldern, vorlagen (leer = Vorgabe, sonst JSON Name → Ebene), ebenen

Das Fenster ändert das Dokument nicht; das Fenster „Inhaltsverzeichnis“ übernimmt das Ergebnis."""
from __future__ import annotations

from collections.abc import Sequence

from PySide6.QtWidgets import QDialog

from vcl.oberflaeche.widgets.bausteine.rahmen import knopfzeile
from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig, spalte
from vcl.oberflaeche.widgets.dialoge.verweise.beschriftung_aufbau import formular, teile
from vcl.oberflaeche.widgets.dialoge.verweise.inhaltsverzeichnis_optionen_aktionen import aktionen
from vcl.oberflaeche.widgets.dialoge.verweise.inhaltsverzeichnis_optionen_ereignisse import verbinden
from vcl.oberflaeche.widgets.dialoge.verweise.inhaltsverzeichnis_optionen_zustaende import ergebnis, freigeben, fuellen


class InhaltsverzeichnisOptionenDialog(PanelFaehig, QDialog):
    """Inhaltsverzeichnis bilden aus: Formatvorlagen mit Ebene, Gliederungsebenen, Verzeichniseintragsfelder."""

    def __init__(self, parent=None, opt: dict | None = None, vorlagen: Sequence[tuple[str, int]] = (), hoechste: int = 1):
        """``vorlagen``: (Name, eigene Gliederungsebene) der Absatzvorlagen; ``hoechste``: größte Ebene, die ein Feld annimmt."""
        super().__init__(parent)
        self.daten = lade("inhaltsverzeichnis")["optionen"]
        self.setWindowTitle(_t(self.daten["titel"]))
        self.vorlagen = tuple(vorlagen)
        v = spalte("standard", self)
        self.teile = teile(self.daten, aktionen(self))
        v.addLayout(formular(self.daten["aufbau"], self.teile), 1)
        v.addWidget(knopfzeile(self))
        fuellen(self, opt or {}, hoechste)
        verbinden(self)
        freigeben(self)

    def ergebnis(self) -> dict:
        """Die Quellen des Verzeichnisses; ``ebenen`` wächst bis zur höchsten vergebenen Ebene."""
        return ergebnis(self)
