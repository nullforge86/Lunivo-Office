"""Aktionen und Zustände der Änderungs-Knöpfe (Schreibhilfe ▸ Änderungen): verfolgen, Markup, durchgehen, annehmen, ablehnen. Die Befehle liegen im Farmwork."""
from __future__ import annotations


class AenderungsAktionen:
    """Bedienaktionen der Änderungsverfolgung."""
    def verfolgen(self, k=None):
        """Bedienaktion »verfolgen«."""
        fw = self._aenderungen()
        if fw is not None:
            fw.verfolgen_umschalten(self._schutz_wert())

    def an_verfolgen(self):
        """Schaltzustand von »verfolgen«: Wahr, wenn eingeschaltet."""
        fw = self._aenderungen()
        return bool(fw is not None and fw.verfolgt())

    def markupUmschalten(self, k=None):
        """Bedienaktion »markup Umschalten«."""
        fw = self._aenderungen()
        if fw is not None:
            fw.markup_umschalten()

    def an_markupUmschalten(self):
        """Schaltzustand von »markup Umschalten«: Wahr, wenn eingeschaltet."""
        fw = self._aenderungen()
        return bool(fw is not None and fw.markup_an())

    def ueberarbeitungsbereich(self, k=None):
        """Bedienaktion »ueberarbeitungsbereich«."""
        self.w.zeige_navigation("aenderungen")

    def aenderungAnnehmen(self, k=None):
        """Bedienaktion »aenderung Annehmen«."""
        self._aend_am_cursor(True)

    def aenderungAblehnen(self, k=None):
        """Bedienaktion »aenderung Ablehnen«."""
        self._aend_am_cursor(False)

    def _aend_am_cursor(self, annehmen):
        """Änderung an der Schreibmarke annehmen oder ablehnen."""
        fw = self._aenderungen()
        if fw is not None:
            fw.am_zeiger_entscheiden(annehmen, self._schutz_wert())

    def aenderungWeiter(self, k=None):
        """Bedienaktion »aenderung Weiter«."""
        fw = self._aenderungen()
        if fw is not None:
            fw.springen(1)

    def aenderungZurueck(self, k=None):
        """Bedienaktion »aenderung Zurueck«."""
        fw = self._aenderungen()
        if fw is not None:
            fw.springen(-1)

    def aenderungenUebernehmen(self, k=None):
        """Bedienaktion »aenderungen Uebernehmen«."""
        fw = self._aenderungen()
        if fw is not None:
            fw.alle_entscheiden(True, self._schutz_wert())

    def aenderungenVerwerfen(self, k=None):
        """Bedienaktion »aenderungen Verwerfen«."""
        fw = self._aenderungen()
        if fw is not None:
            fw.alle_entscheiden(False, self._schutz_wert())
