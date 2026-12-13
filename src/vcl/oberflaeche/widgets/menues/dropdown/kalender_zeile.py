"""Kalender-Zeile für Menüs (Datumsfeld, „Datum und Uhrzeit“): oben ◀ Monat Jahr ▶, darunter die Wochentage und die Tage des Monatsblatts.

Welche Tage ein Monat zeigt und wie sie gekennzeichnet sind (Nachbarmonat, Wochenende, heute, gewählt), liefert ``blatt(jahr, monat, wochen)`` aus der
Steuerschicht (``writer.funktionen.objekte.kalender_blatt``); die Zeile zeigt es nur an. Gebaut aus ``MenueListe.kalender``, im Aufbau wie
``ZahlZeile``; Tage als ``knopf("kalendertag")``, ihr Aussehen über die Rolle ``kalendertag`` im Thema, Namen der Monate und Wochentage aus der Sprache."""
from __future__ import annotations

from collections.abc import Callable

from PySide6.QtCore import QDate, QLocale, Qt, Signal
from PySide6.QtWidgets import QLabel, QWidget

from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_ENG, DROPDOWN_KALENDER_WOCHEN
from vcl.oberflaeche.widgets.bausteine.farben import eigenschaft, rolle
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf, werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import kachel_gitter, reihe as _reihe, spalte as _spalte


class KalenderZeile(QWidget):
    """Menüzeile mit Kalender; ein Klick auf einen Tag meldet ``gewaehlt(jahr, monat, tag)``, die Pfeile blättern um einen Monat."""
    gewaehlt = Signal(int, int, int)

    def __init__(self, blatt: Callable, jahr: int, monat: int, sprache: str = "", parent=None):
        """Baut die Zeile für den Monat ``monat`` im Jahr ``jahr``; ``sprache`` (z. B. „en_US“) bestimmt die Namen, sonst die der Anwendung."""
        super().__init__(parent)
        self._blatt_von, self._ort = blatt, QLocale(sprache) if sprache else QLocale()
        self._blatt = blatt(jahr, monat, DROPDOWN_KALENDER_WOCHEN)
        v = _spalte("popup", self)
        kopf = _reihe("eng")
        self._titel = rolle(QLabel(), "fett")
        self._titel.setAlignment(Qt.AlignCenter)
        kopf.addWidget(werkzeugknopf("symbol", symbol="chevron-left", tooltip=_t("kalender.vorher"), name=_t("kalender.vorher"),
                                     aktion=lambda: self.zeigen(*self._blatt.vorher)))
        kopf.addWidget(self._titel, 1)
        kopf.addWidget(werkzeugknopf("symbol", symbol="chevron-right", tooltip=_t("kalender.nachher"), name=_t("kalender.nachher"),
                                     aktion=lambda: self.zeigen(*self._blatt.nachher)))
        v.addLayout(kopf)
        wochentage = [rolle(QLabel(self._ort.dayName(n, QLocale.ShortFormat)), "abschnittsbeschriftung") for n in self._blatt.wochentage]
        for w in wochentage:
            w.setAlignment(Qt.AlignCenter)
        self._tage = [knopf("kalendertag", rolle="kalendertag", aktion=lambda i=i: self._klick(i)) for i in range(len(self._blatt.tage))]
        tafel = QWidget()
        kachel_gitter(wochentage + self._tage, len(wochentage), eltern=tafel, abstand=ABSTAND_ENG)
        v.addWidget(tafel)
        self.zeigen(jahr, monat)

    def zeigen(self, jahr: int, monat: int) -> None:
        """Den Monat ``monat`` im Jahr ``jahr`` zeigen."""
        self._blatt = self._blatt_von(jahr, monat, DROPDOWN_KALENDER_WOCHEN)
        self._titel.setText(f"{self._ort.standaloneMonthName(monat)} {jahr}")
        for k, t in zip(self._tage, self._blatt.tage):
            k.setText(str(t.tag))
            k.setAccessibleName(self._ort.toString(QDate(t.jahr, t.monat, t.tag), QLocale.LongFormat))
            eigenschaft(k, fremd=t.fremd, wochenende=t.wochenende, heute=t.heute, gewaehlt=t.gewaehlt)

    def _klick(self, i: int) -> None:
        """Tag ``i`` des Blatts gewählt."""
        t = self._blatt.tage[i]
        self.gewaehlt.emit(t.jahr, t.monat, t.tag)
