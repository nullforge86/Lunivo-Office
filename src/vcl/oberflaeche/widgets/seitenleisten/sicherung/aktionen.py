"""Die Aktionen der Seite „Sicherungsverwaltung“: Sicherungsordner öffnen, frühere Fassungen öffnen und löschen."""
from __future__ import annotations

import os

from PySide6.QtCore import QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QMessageBox

from writer.funktionen.sicherung import sicherungsaktionen, sicherungswerte as w


def fassungen_loeschen(fenster, kopien: tuple[str, ...], frage: str) -> bool:
    """Nach Rückfrage löschen. → Wurde bestätigt?"""
    if not kopien or QMessageBox.question(fenster, w.FRAGE_TITEL, frage) != QMessageBox.Yes:
        return False
    offen = sicherungsaktionen.loeschen(kopien)
    if offen:
        QMessageBox.warning(fenster, w.FRAGE_TITEL, w.NICHT_GELOESCHT.format(offen))
    return True


def ordner_oeffnen() -> None:
    """Der Ordner mit den Sicherungskopien (derselbe wie in den Optionen)."""
    ordner = sicherungsaktionen.ordner()
    os.makedirs(ordner, exist_ok=True)
    QDesktopServices.openUrl(QUrl.fromLocalFile(ordner))


def fassung_oeffnen(fenster, pfad: str) -> None:
    """Gesicherte Fassung öffnen."""
    if pfad:
        fenster.open_path(pfad)
