"""Anwendungsstart: QApplication einrichten, Einstellungen und Theme laden, Hauptfenster zeigen, sauber beenden."""
from __future__ import annotations

from PySide6.QtCore import QEvent, QLibraryInfo, QSize, QTranslator
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication

import system.plattform as protokoll
from writer import hauptfenster as _dienste
from writer.anbindung import weich, thema
from writer.anbindung import letztes_dokument_oeffnen
from vcl.oberflaeche.fenster.fenster.programmfenster import MainWindow
from vcl.oberflaeche.widgets.bausteine.rahmen import apply_theme, weich_setzen
from system.pfade import programmsymbol_datei
from vcl.oberflaeche.fenster.fenster.einstellungen_uebernahme import einmalig_uebernehmen
from vcl.oberflaeche.widgets.bausteine.zustaende import NamenFilter


def programm_symbol(anwendung: str = "writer") -> QIcon:
    """Programmsymbol einer Lunivo-Anwendung („writer“, „pdf“, „praesentation“) in allen vorhandenen Größen."""
    import os
    ic = QIcon()
    for px in (16, 24, 32, 48, 128, 256):
        datei = programmsymbol_datei(anwendung, px)
        if os.path.exists(datei):
            ic.addFile(datei, QSize(px, px))
    return ic


class LunivoApplication:
    """Qt-Anwendung von Lunivo Office."""
    def __init__(self, argv: list[str]):
        """Baut LunivoApplication auf."""
        self.argv = argv
        self.app = QApplication(argv)
        self.app.setApplicationName(_dienste.programmname())
        self.app.setOrganizationName(_dienste.organisation())
        self.dashboard = "--dashboard" in argv                             # Start über skripte/dashboard-starten.sh
        self.app.setDesktopFileName("lunivo-dashboard" if self.dashboard else "lunivo-writer")
        protokoll.einrichten()
        self.app.setWindowIcon(programm_symbol("dashboard" if self.dashboard else "writer"))   # Fenster, Leiste und Alt+Tab zeigen Lunivos Symbol
        self._uebersetzer = []                                           # Standardknöpfe und Menüs von Qt auf Deutsch („Abbrechen“ statt „Cancel“)
        for name in ("qtbase_de", "qt_de"):
            t = QTranslator()
            if t.load(name, QLibraryInfo.path(QLibraryInfo.TranslationsPath)):
                self.app.installTranslator(t); self._uebersetzer.append(t)
        self.settings = _dienste.einstellungen()
        einmalig_uebernehmen(self.settings)                               # einmalig: frühere QSettings-Werte ins JSON übernehmen
        weich_setzen(weich(self.settings))
        apply_theme(self.app, thema(self.settings))
        NamenFilter.einhaengen(self.app)                                  # Symbolknöpfe ohne Namen bekommen ihren Tooltip als Namen
        self.fenster = MainWindow(self.settings)

    def start(self) -> int:
        """Hauptfenster zeigen und die Anwendung starten."""
        win = self.fenster
        win.show()
        dateien = [a for a in self.argv[1:] if not a.startswith("-")]
        for f in dateien:
            win.open_path(f)
        if not dateien:
            win.offer_recovery()
        if not dateien and not self.dashboard and win.tabs.count() == 0 and letztes_dokument_oeffnen(self.settings):
            import os
            letztes = next((p for p in self.settings.recent() if os.path.exists(p)), None)     # zuletzt geschriebenes Dokument
            if letztes:
                win.open_path(letztes)
        if win.tabs.count() == 0:                    # keine Startseite: das Programm beginnt mit einem leeren Blatt
            win.new_document()
        if self.dashboard and not dateien:
            win.backstage_oeffnen("start")           # die Startseite (Dashboard)
        rc = self.app.exec()
        self._abbauen()
        return rc

    def _abbauen(self) -> None:
        """Fenster vor dem Interpreter-Ende abbauen: PySide räumt sonst in falscher Reihenfolge ab (Heap-Fehler beim Beenden)."""
        self.fenster.deleteLater()
        self.app.sendPostedEvents(None, QEvent.DeferredDelete)
        self.app.processEvents()
        self.fenster = None
