"""Zustände der Kommentar- und Änderungsknöpfe (Einfügen ▸ Kommentare, Schreibhilfe ▸ Änderungen): ob ein Knopf geht (``kann_…``) oder gedrückt ist (``an_…``), gelesen vom Farmwork und vom Dokumentschutz."""
from __future__ import annotations


class UeberpruefenZustaende:
    """Zustände der Kommentar- und Änderungsknöpfe."""
    def _hat_kommentare(self) -> bool:
        """Wahr, wenn das Dokument Kommentare hat."""
        fw = self._markup()
        return bool(fw is not None and fw.hat_kommentare())

    def _hat_aenderungen(self) -> bool:
        """Wahr, wenn das Dokument Änderungen enthält."""
        fw = self._markup()
        return bool(fw is not None and fw.hat_aenderungen())

    def _schutz(self) -> str | None:
        """Art des Dokumentschutzes; ``None`` ohne Schutz."""
        return self._schutz_wert()

    def _darf_aendern(self) -> bool:
        """Annehmen und Ablehnen: nicht, solange ein Dokumentschutz steht."""
        return self._schutz() is None

    kann_kommentarWeg = kann_kommentarWeiter = kann_kommentarZurueck = _hat_kommentare
    kann_aenderungAnnehmen = kann_aenderungAblehnen = _darf_aendern

    def an_bearbeitungEinschraenken(self) -> bool:
        """Schaltzustand von »bearbeitung Einschraenken«: Wahr, wenn eingeschaltet."""
        return self._schutz() is not None
