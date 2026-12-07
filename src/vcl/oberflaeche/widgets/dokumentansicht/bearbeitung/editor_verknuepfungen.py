"""Verknüpfungen und Formularfelder am Editor: Verknüpfung setzen, einer Verknüpfung folgen, Klick auf ein Formularfeld."""
from __future__ import annotations

from writer.funktionen import bearbeiten as _bearbeiten
from vcl.oberflaeche.rendering import textfelder as formular


class VerknuepfungenTeil:
    """Hyperlinks und Verweise im Editor."""
    def verknuepfung_einfuegen(self, href: str, text: str | None = None, tipp: str = "") -> None:
        """Verknüpfung auf die Auswahl; ohne Auswahl und mit ``text`` wird der Text eingefügt, sonst gilt sie für das Wort an der Schreibmarke."""
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_link_setzen(self.kennung, href, text, tipp))

    def verknuepfung_folgen(self, ziel: str) -> None:
        """Strg+Klick auf eine Verknüpfung: ``#Name`` springt zur Textmarke, sonst öffnet das System die Adresse."""
        if ziel.startswith("#"):
            if _bearbeiten.textmarke_anspringen(self.kennung, ziel[1:]):
                self.ansicht.nach_bewegung()
            return
        from PySide6.QtCore import QUrl
        from PySide6.QtGui import QDesktopServices
        QDesktopServices.openUrl(QUrl(ziel if "://" in ziel or ziel.startswith("mailto:") else "https://" + ziel))

    def _formular_klick(self, pos: int) -> bool:
        """Klick auf ein Formularfeld (Kontrollkästchen, Auswahl, Datum, Text, Schaltfläche)."""
        return formular.klick(self, pos, self.fenster)
