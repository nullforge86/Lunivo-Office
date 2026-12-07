"""Fuß- und Endnoten im Editor: die Noten des Dokuments, ihre Stellen im Text, anlegen und anspringen.

``NotenTeil`` ist ein Teil von ``KernEditor`` (``kern_editor.py``)."""
from __future__ import annotations

from writer.funktionen import bearbeiten as _bearbeiten


class NotenTeil:
    """Fuß- und Endnoten im Editor."""
    @property
    def noten(self) -> dict:
        """Noten des Dokuments."""
        return _bearbeiten.dok_noten(self.kennung)

    def noten_stellen(self) -> list:
        """Positionen der Notenzeichen."""
        k = self.kennung
        aus = []
        for b in _bearbeiten.dok_notenbereiche(self.kennung):
            art, _, nid = self._format_bei(b.anker)["note"].partition(":")
            aus.append({"von": _bearbeiten.stelle_im_text(k, b.anker), "bis": _bearbeiten.stelle_im_text(k, b.kopf), "art": art, "id": int(nid)})
        return aus

    def note_neu(self, art: str, text: str) -> int:
        """Note einfügen."""
        ergebnis = []

        def f() -> bool:
            """Änderung ausführen und Kennung merken."""
            nid = _bearbeiten.aenderung_note_einfuegen(self.kennung, text, art)
            if nid is not None:
                ergebnis.append(nid)
            return nid is not None
        self.ansicht._befehl(f)
        self.zusatzGeaendert.emit()
        return ergebnis[0] if ergebnis else 0

    def note_springen(self, delta: int, art: str | None = None):
        """Zur nächsten Note springen."""
        return self._springe([n for n in self.noten_stellen() if art is None or n["art"] == art], delta)

    def note_loeschen(self, art: str, note_id: int) -> None:
        """Note löschen."""
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_note_loeschen(self.kennung, art, note_id))

    def note_text_setzen(self, art: str, note_id: int, text: str) -> None:
        """Ändert den Text einer Fuß- oder Endnote (tippt das Feld „Noten“, ein Rückgängig-Schritt je Pause)."""
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_note_aendern(self.kennung, art, note_id, text))
        self.zusatzGeaendert.emit()
