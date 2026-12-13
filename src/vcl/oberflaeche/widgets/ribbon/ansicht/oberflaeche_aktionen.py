"""Aktionen zur Benutzeroberfläche in der Ansicht: Vorlagen, Register und Schnellzugriff anpassen, Symbole tauschen, zurücksetzen.
Einstellungen und der Vorlagenordner kommen vom Farmwork."""
from __future__ import annotations

from PySide6.QtCore import QTimer, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QMessageBox

from writer.anbindung import oberflaeche_zuruecksetzen
from writer.anbindung import vorlagen_ordner
from vcl.oberflaeche.widgets.dialoge.optionen import RegisterAnpassenDialog, SchnellzugriffDialog
from vcl.oberflaeche.widgets.dialoge.optionen_seiten import lade_json
from vcl.oberflaeche.widgets.ribbon.band import RegisterBand
from vcl.oberflaeche.widgets.dialoge.bild import SymbolTauschenDialog


class OberflaecheAktionen:
    """Bedienaktionen des Reiters „Ansicht“."""
    def vorlagenWaehlen(self, k=None):
        """Bedienaktion »vorlagen Waehlen«."""
        self.w.neu_aus_vorlage()

    def vorlagenOrdner(self, k=None):
        """Bedienaktion »vorlagen Ordner«."""
        QDesktopServices.openUrl(QUrl.fromLocalFile(vorlagen_ordner(self.w.settings)))

    def registerAnpassen(self, k=None):
        """Bedienaktion »register Anpassen«."""
        if RegisterAnpassenDialog(self.w, self.w.settings, self.w.band.daten).exec():
            self.w.neu_bauen_band()

    def schnellzugriffAnpassen(self, k=None):
        """Bedienaktion »schnellzugriff Anpassen«."""
        akt = lade_json(self.w.settings, "ui/schnellzugriff", None)
        if akt is None:
            akt = [a for _s, _n, a in RegisterBand.SCHNELL]
        if SchnellzugriffDialog(self.w, self.w.settings, RegisterBand.SCHNELL_ALLE, akt).exec():
            self.w.neu_bauen_band()

    def symbolTauschen(self, k=None, name=None):
        """Symbol austauschen (Ansicht ▸ Oberfläche, Optionen — und Rechtsklick auf einen Knopf, dann mit dessen Symbol)."""
        d = SymbolTauschenDialog(self.w, self.w.settings, name)
        d.exec()
        if d.geaendert:
            QTimer.singleShot(0, self.w.neu_bauen_band)             # nicht mitten im Klick auf den Knopf, der gerade neu gebaut wird

    def vorlagenZurueck(self, k=None):
        """Bedienaktion »vorlagen Zurueck«."""
        if QMessageBox.question(self.w, "Vorlagen zurücksetzen",
                                "Register, Schnellzugriff und ausgetauschte Symbole auf die Vorgabe zurücksetzen?") != QMessageBox.Yes:
            return
        oberflaeche_zuruecksetzen(self.w.settings)
        self.w._symbole_anwenden()
        self.w.neu_bauen_band()
