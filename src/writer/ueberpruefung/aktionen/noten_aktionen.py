"""Aktionen der Noten-Knöpfe: Fuß- und Endnote einfügen, durchgehen, Notenfeld öffnen. Die Befehle liegen im Farmwork."""
from __future__ import annotations


class NotenAktionen:
    """Bedienaktionen für Fuß- und Endnoten."""
    def _note(self, art, titel):
        """Neue Note: das Zeichen kommt in den Text, unten öffnet sich das Notenfeld mit dem Cursor darin."""
        fw = self._noten()
        if fw is not None:
            self.w.noten_feld.oeffnen(art, fw.neu(art))

    def fussnote(self, k=None):
        """Bedienaktion »fussnote«."""
        self._note("f", "Fußnote einfügen")

    def endnote(self, k=None):
        """Bedienaktion »endnote«."""
        self._note("e", "Endnote einfügen")

    def noteWeiter(self, k=None):
        """Bedienaktion »note Weiter«."""
        fw = self._noten()
        if fw is not None:
            fw.springen(1)

    def noteZurueck(self, k=None):
        """Bedienaktion »note Zurueck«."""
        fw = self._noten()
        if fw is not None:
            fw.springen(-1)

    def notenZeigen(self, k=None):
        """Bedienaktion »noten Zeigen«."""
        self.w.zeige_navigation("noten")

    def note_bearbeiten(self, art, nid):
        """Note im Notenfeld zum Bearbeiten öffnen."""
        if self.ed:
            self.w.noten_feld.oeffnen(art, nid)
