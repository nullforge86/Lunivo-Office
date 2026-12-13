"""Fenster „Unterschrift“ nach der Vorlage: Reiter Eingabe (Namen tippen), Bild (Bilddatei wählen) und Zeichnen (mit Maus, Finger oder Stift),
darunter „Unterschrift auf diesem Rechner speichern“ (statt der Cloud der Vorlage) und Einfügen/Abbrechen. Hier wird nur zusammengesetzt: Daten
(``unterschrift.json``), Aktionen, Teile und Reiter (``unterschrift_aufbau``), Ereignisse und Zustand.

    d = UnterschriftDialog(parent, ordner)       # if d.exec(): d.ergebnis() → GespeicherteUnterschrift, d.speichern() → bool

Das Fenster ändert das Dokument nicht selbst: Gezeichnetes und Getipptes macht der Kern zur freien Form, ein Bild kommt als PNG zurück."""
from __future__ import annotations

from PySide6.QtGui import QImage
from PySide6.QtWidgets import QDialog

from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig, spalte
from vcl.oberflaeche.widgets.dialoge.einfuegen.unterschrift_aktionen import aktionen
from vcl.oberflaeche.widgets.dialoge.einfuegen.unterschrift_aufbau import reiter, teile, unten
from vcl.oberflaeche.widgets.dialoge.einfuegen.unterschrift_ereignisse import unterschrift_verbinden
from vcl.oberflaeche.widgets.dialoge.einfuegen.unterschrift_zustaende import eingabe_nachziehen, ergebnis, fuellen, vorschau_zeichner
from writer.funktionen.objekte import GespeicherteUnterschrift


class UnterschriftDialog(PanelFaehig, QDialog):
    """Unterschrift zeichnen, tippen oder als Bild wählen."""
    def __init__(self, parent=None, ordner: str = ""):
        """``ordner``: wo das Fenster zum Wählen eines Bildes beginnt."""
        super().__init__(parent)
        self.daten = lade("unterschrift")["fenster"]
        self.setWindowTitle(_t(self.daten["titel"]))
        self.ordner = ordner
        self.bild: QImage | None = None                               # das gewählte Bild (Reiter „Bild“) in seiner Größe im Dokument
        self.bild_fertig: QImage | None = None                        # so, wie es eingefügt wird (weißer Hintergrund ggf. entfernt)
        self.bild_masse = (0.0, 0.0)                                  # seine Größe im Dokument
        self.eingabe: GespeicherteUnterschrift | None = None         # der getippte Name als Form (Reiter „Eingabe“)
        v = spalte("standard", self)
        self.teile = teile(self.daten, aktionen(self), vorschau_zeichner(self))
        self.reiter = reiter(self.daten, self.teile)
        v.addWidget(self.reiter, 1)
        v.addLayout(unten(self.daten, self.teile))
        self.ok = fussleiste(self, v, ok_text=_t(self.daten["bestaetigen"]))
        fuellen(self)
        unterschrift_verbinden(self)
        eingabe_nachziehen(self)

    def ergebnis(self) -> GespeicherteUnterschrift | None:
        """Die Unterschrift des gewählten Reiters; ``None``, wenn dort nichts ist."""
        return ergebnis(self)

    def speichern(self) -> bool:
        """Soll die Unterschrift auf diesem Rechner gespeichert werden?"""
        return self.teile["speichern"].isChecked()
