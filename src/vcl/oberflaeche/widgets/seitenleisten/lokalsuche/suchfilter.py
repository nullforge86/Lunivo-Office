"""Die Filter der Suche „In Dateien“: Suchordner, Aktualisierungszeit (Start → Ende, je ein Kalender) und Dateityp, samt „Zurücksetzen“."""
from __future__ import annotations

import os

from PySide6.QtCore import QDate
from PySide6.QtWidgets import QCalendarWidget, QLabel, QWidget

from vcl.oberflaeche.widgets.bausteine.interaktion import DropdownTaste, knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, reihe, spalte
from vcl.oberflaeche.widgets.dialoge.dokument import ordner_waehlen
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from writer.funktionen.lokalsuche import suchaktionen, suchwerte as w


class DatumsTaste(DropdownTaste):
    """Zeigt „Startzeit“/„Endzeit“, bis im Kalender der Klappe ein Tag gewählt wird."""

    def __init__(self, leer: str):
        """Baut DatumsTaste auf."""
        super().__init__(leer)
        self.setAccessibleName(leer)
        self.leer = leer
        self.datum: QDate | None = None
        menue = MenueListe(self)
        self.kalender = QCalendarWidget()
        self.kalender.setVerticalHeaderFormat(QCalendarWidget.NoVerticalHeader)
        self.kalender.setAccessibleName(leer)
        self.kalender.clicked.connect(lambda tag: (self.setzen(tag), menue.close()))
        menue.widget(self.kalender)
        self.menue_setzen(menue)

    def setzen(self, tag: QDate | None) -> None:
        """Datum setzen."""
        self.datum = tag
        self.setText(self.leer if tag is None else tag.toString("dd.MM.yyyy"))

    def wert(self):
        """Gewähltes Datum."""
        return None if self.datum is None else self.datum.toPython()


class SuchFilterFeld(QWidget):
    """Filter der Dateisuche: Typ, Zeitraum und Ordner."""
    def __init__(self):
        """Baut SuchFilterFeld auf."""
        super().__init__()
        v = spalte("standard", self)
        g = FormularGitter()
        g.einspaltig = True
        self.ordner = ""
        self.ordner_taste = knopf("standard", w.ORDNER_WAEHLEN, name=w.SUCHORDNER, aktion=self._ordner_waehlen)
        g.zeile(w.SUCHORDNER, self.ordner_taste)
        g.zeile(w.ZEIT, self._zeit_bauen())
        g.zeile(w.TYPEN, self._typen_bauen())
        v.addLayout(g)

    def _zeit_bauen(self) -> QWidget:
        """Felder für den Zeitraum."""
        feld = QWidget(); z = reihe("eng", feld)
        self.von, self.bis = DatumsTaste(w.STARTZEIT), DatumsTaste(w.ENDZEIT)
        z.addWidget(self.von, 1); z.addWidget(QLabel(w.ZEIT_PFEIL)); z.addWidget(self.bis, 1)
        return feld

    def _typen_bauen(self) -> QWidget:
        """Auswahl der Dateitypen."""
        feld = QWidget(); z = reihe("standard", feld)
        self.typen_taste = DropdownTaste(w.ALLE_TYPEN)
        self.typen_taste.setAccessibleName(w.TYPEN)
        menue = MenueListe(self.typen_taste)
        self.typen = {name: menue.eintrag(name, haken=True) for name, _ in w.DATEITYPEN}
        for aktion in self.typen.values():
            aktion.toggled.connect(lambda _an: self._typen_zeigen())
        self.typen_taste.menue_setzen(menue)
        z.addWidget(self.typen_taste, 1)
        z.addWidget(knopf("standard", w.ZURUECKSETZEN, aktion=self.zuruecksetzen))
        return feld

    def _gewaehlte_typen(self) -> tuple[str, ...]:
        """Angehakte Dateitypen."""
        return tuple(n for n, a in self.typen.items() if a.isChecked())

    def _typen_zeigen(self) -> None:
        """Beschriftung der Typauswahl."""
        an = self._gewaehlte_typen()
        self.typen_taste.setText(w.ALLE_TYPEN if len(an) == len(self.typen) else ", ".join(an) or w.KEIN_TYP)

    def _ordner_waehlen(self) -> None:
        """Suchordner wählen."""
        pfad = ordner_waehlen(self.window(), w.SUCHORDNER, self.ordner or os.path.expanduser("~"))
        if pfad:
            self._ordner_setzen(os.path.abspath(pfad))

    def _ordner_setzen(self, pfad: str) -> None:
        """Suchordner setzen."""
        self.ordner = pfad
        self.ordner_taste.setText(os.path.basename(pfad) or pfad or w.ORDNER_WAEHLEN)
        self.ordner_taste.setToolTip(pfad)

    def wert(self) -> suchaktionen.Suchfilter:
        """Suchfilter aus den Feldern."""
        return suchaktionen.Suchfilter(self._gewaehlte_typen(), self.von.wert(), self.bis.wert())

    def zuruecksetzen(self) -> None:
        """Filter zurücksetzen."""
        self._ordner_setzen("")
        self.von.setzen(None)
        self.bis.setzen(None)
        for aktion in self.typen.values():
            aktion.setChecked(True)
