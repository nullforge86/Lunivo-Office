"""Schriftauswahl: aus ``vcl.oberflaeche.widgets.menues.dropdown.auswahlfeld`` herausgelöst."""
from __future__ import annotations
from typing import Callable
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QComboBox, QFontComboBox
from vcl.oberflaeche.widgets.bausteine.abstaende import QWIDGETSIZE_MAX
from vcl.oberflaeche.widgets.bausteine.abstaende import DROPDOWN_HOEHE, DROPDOWN_MIN_ZEICHEN, DROPDOWN_SCHRIFT_POPUP_BREITE
from vcl.oberflaeche.widgets.menues.dropdown.auswahlfeld_hilfen import MAX_ZEILEN, klappliste_runden, oeffnendes_loslassen_sperren, popup_begrenzen
from vcl.oberflaeche.widgets.menues.dropdown.feldlaenge import _Feldlaenge
from vcl.oberflaeche.widgets.menues.dropdown.schriftklappe import Schriftklappe

Schriftquellen = Callable[[], tuple[tuple[str, ...], tuple[str, ...]]]


class Schriftauswahl(_Feldlaenge, QFontComboBox):
    """Schriftart-Auswahl; behält die Schriftvorschau der Einträge."""

    def __init__(
        self,
        parent=None,
        *,
        min_zeichen: int = DROPDOWN_MIN_ZEICHEN,
        popup_min: int = DROPDOWN_SCHRIFT_POPUP_BREITE,
    ):
        """Baut Schriftauswahl auf."""
        super().__init__(parent)

        self._popup_min = popup_min
        self._quellen: Schriftquellen | None = None
        self._kompakt = False
        self._klappe: Schriftklappe | None = None
        self._gewaehlt = ""
        self.setSizeAdjustPolicy(
            QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon
        )
        self.setMinimumContentsLength(min_zeichen)
        self.setMaxVisibleItems(MAX_ZEILEN)
        self.setMinimumHeight(DROPDOWN_HOEHE)
        klappliste_runden(self)                               # Klappliste mit runden Ecken wie die Menüs

    def klappe_anbinden(self, quellen: Schriftquellen, *, kompakt: bool = False) -> None:
        """Statt der einfachen Liste die Schriftklappe wie in der Vorlage zeigen (Letzte, Design, Alle Schriftarten).
        ``quellen()`` liefert beim Öffnen die zuletzt verwendeten Schriften und die Designschriften des Dokuments (Überschriften, Textkörper).
        ``kompakt``: die schmale Klappe der Minileiste."""
        self._quellen = quellen
        self._kompakt = kompakt

    def schrift(self) -> str:
        """Die zuletzt in der Klappe gewählte Schrift, auch eine, die die Liste nicht führt (eine nicht installierte Designschrift)."""
        return self._gewaehlt or self.currentText()

    def showPopup(self) -> None:
        """Schriftklappe oder Schriftliste in passender Breite öffnen."""
        if self._quellen is not None:
            self._klappe_zeigen()
            return

        view = self.view()
        pop = view.window() if view is not None else None
        if pop is not None:
            pop.setMinimumWidth(0)
            pop.setMaximumWidth(QWIDGETSIZE_MAX)
            view.setMinimumWidth(0)
            view.setMaximumWidth(QWIDGETSIZE_MAX)

        super().showPopup()

        # QFontComboBox behält seine eigene Positionierung.
        # Angepasst wird ausschließlich die Breite des Popup-Fensters.
        popup_begrenzen(self, self._popup_min)
        oeffnendes_loslassen_sperren(self)

    def hidePopup(self) -> None:
        """Klappe bzw. Liste schließen."""
        k, self._klappe = self._klappe, None
        if k is not None:
            k.close()
            k.deleteLater()
        super().hidePopup()

    def _klappe_zeigen(self) -> None:
        """Die Schriftklappe unter dem Feld aufklappen."""
        letzte, design = self._quellen()
        k = self._klappe = Schriftklappe(self, tuple(letzte), tuple(design), tuple(self.itemText(i) for i in range(self.count())), kompakt=self._kompakt)
        k.ueberfahren.connect(self._ueberfahren)
        k.gewaehlt.connect(self._waehlen)
        k.aboutToHide.connect(lambda: self._klappe is k and self.hidePopup())
        k.zeigen_unter(self)

    def _ueberfahren(self, familie: str) -> None:
        """Überfahrene Schrift wie in der einfachen Liste melden (``highlighted``, für die Live-Vorschau)."""
        i = self.findText(familie, Qt.MatchFlag.MatchFixedString)
        if i >= 0:
            self.highlighted.emit(i)

    def _waehlen(self, familie: str) -> None:
        """Gewählte Schrift übernehmen und wie in der einfachen Liste melden (``activated``; ohne Listeneintrag mit -1, dann gilt ``schrift()``)."""
        self._gewaehlt = familie
        i = self.findText(familie, Qt.MatchFlag.MatchFixedString)
        if i >= 0:
            self.setCurrentIndex(i)
        elif self.isEditable():
            self.setEditText(familie)
        self.activated.emit(i)
        self.textActivated.emit(familie)
