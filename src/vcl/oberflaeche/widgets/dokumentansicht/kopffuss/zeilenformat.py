"""Ausrichtung und Zeichenformat der Zeile beim Bearbeiten von Kopf- und Fußzeile auf dem Blatt: nimmt die Änderungen der Start-Werkzeuge an
(Schrift, Größe, Fett, Kursiv, Unterstrichen, Durchgestrichen, Farbe, Hervorheben, Hoch/Tief) und schreibt sie in die Seiteneinrichtung; das Blatt
zeigt die Zeile so, wie der Kern sie setzt.

Welche Eigenschaft der Werkzeuge welcher Eigenschaft der Zeile entspricht, steht in ``writer`` (``blattformat``)."""
from __future__ import annotations

from writer.funktionen.kopffuss import blattformat
from vcl.oberflaeche.widgets.bausteine.abstaende import KOPFFUSS_SCHRIFT_PT


class ZeilenformatTeil:
    """Baustein des ``KopfFussBearbeiter``: Ausrichtung und Schrift der Zeile."""

    def ausrichtung_setzen(self, ausrichtung: str) -> None:
        """Ausrichtung ändern."""
        feldname = self._feldname()
        self.aendern(lambda seite: setattr(seite, feldname, getattr(seite, feldname).kopie(align=ausrichtung)))

    # ---- Start-Werkzeuge ---------------------------------------------------------------------------------------------------------------------
    def _format_setzen(self, fmt: dict) -> None:
        """Das Zeichenformat der aktiven Zeile ersetzen (ein Schritt für Rückgängig)."""
        feldname = self._feldname()

        def setze(seite) -> None:
            """Format in die Seite schreiben."""
            zeile = getattr(seite, feldname).kopie()
            zeile.fmt, zeile.runs = dict(fmt), []               # das Format gilt für die ganze Zeile
            setattr(seite, feldname, zeile)
        self.aendern(setze)

    def format_anwenden(self, aenderung: dict) -> None:
        """Eine Änderung der Start-Werkzeuge (Namen des Zeichenformats im Text) auf die aktive Zeile anwenden."""
        if self.aktiv:
            self._format_setzen(blattformat.aendern(self.hf().fmt, aenderung))

    def format_loeschen(self) -> None:
        """„Formatierung löschen“: Schrift, Größe, F/K/U, Farbe der aktiven Zeile zurück auf die Vorgabe (die Seitenzahl-Felder bleiben)."""
        if self.aktiv and self.hf().fmt:
            self._format_setzen({})

    def format_lesen(self) -> dict:
        """Das Zeichenformat der aktiven Zeile mit den Namen der Start-Werkzeuge (für deren Schalterstellung)."""
        zeichen = blattformat.als_zeichenformat(self.hf().fmt, KOPFFUSS_SCHRIFT_PT)
        zeichen.setdefault("schrift", self.ed.standardschrift()[0])     # ohne eigene Schrift gilt die Standardschrift des Dokuments
        return zeichen
