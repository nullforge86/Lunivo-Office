"""Die Verbindung eines Diagramms zu seiner Tabelle im Tabellenprogramm des Rechners: beobachtet die Arbeitsdatei und meldet jedes Speichern.

Tabellenprogramme speichern oft, indem sie die Datei ersetzen; deshalb wird auch ihr Ordner beobachtet und die Datei nach jeder Änderung neu
angemeldet. Gemeldet wird erst, wenn die Datei eine kurze Zeit ruht (``DIAGRAMMTABELLE_RUHE_MS``) und sich ihr Stand wirklich geändert hat.
Die Verbindung weiß nur, welcher Editor und welches Objekt gemeint sind; gelesen und übernommen wird über das Framework."""
from __future__ import annotations

import os
from collections.abc import Callable

from PySide6.QtCore import QFileSystemWatcher, QObject, QTimer

from vcl.oberflaeche.widgets.bausteine.abstaende import DIAGRAMMTABELLE_RUHE_MS


class Tabellenverbindung(QObject):
    """Beobachtet die Datendatei und übernimmt Änderungen ins Diagramm."""
    def __init__(self, eltern: QObject, editor, objekt_id: int, pfad: str, gespeichert: Callable[["Tabellenverbindung"], None]):
        """``gespeichert(verbindung)`` läuft nach jedem Speichern der Tabelle im Tabellenprogramm."""
        super().__init__(eltern)
        self.editor, self.objekt_id, self.pfad = editor, objekt_id, pfad
        self._gespeichert = gespeichert
        self._stand = self._dateistand()
        self._waechter = QFileSystemWatcher([pfad, os.path.dirname(pfad)], self)
        self._ruhe = QTimer(self)
        self._ruhe.setSingleShot(True)
        self._ruhe.setInterval(DIAGRAMMTABELLE_RUHE_MS)
        self._ruhe.timeout.connect(self._pruefen)
        self._waechter.fileChanged.connect(self._geaendert)
        self._waechter.directoryChanged.connect(self._geaendert)

    def _dateistand(self) -> tuple[int, int] | None:
        """Änderungszeit und Größe der Datei."""
        try:
            s = os.stat(self.pfad)
        except OSError:
            return None
        return s.st_mtime_ns, s.st_size

    def _geaendert(self, _pfad: str = "") -> None:
        """Auf Dateiänderung reagieren."""
        if self.pfad not in self._waechter.files() and os.path.exists(self.pfad):       # ersetzt statt überschrieben: wieder anmelden
            self._waechter.addPath(self.pfad)
        self._ruhe.start()

    def _pruefen(self) -> None:
        """Geänderte Daten übernehmen."""
        stand = self._dateistand()
        if stand is None or stand == self._stand:
            return
        self._stand = stand
        self._gespeichert(self)

    def beenden(self) -> None:
        """Die Beobachtung einstellen (das Diagramm oder sein Dokument gibt es nicht mehr, oder das Programm endet)."""
        self._ruhe.stop()
        self._waechter.removePaths(self._waechter.files() + self._waechter.directories())
        self.deleteLater()
