"""Literaturquellen und Zitierweise des Dokuments am Editor."""
from __future__ import annotations

from writer.funktionen import bearbeiten as _bearbeiten


class QuellenTeil:
    @property
    def quellen(self) -> list:
        """Die Literaturquellen des Dokuments (Kopie; ändern über ``quelle_hinzufuegen`` und ``quelle_entfernen``)."""
        return [dict(q) for q in _bearbeiten.dok_quellen(self.kennung)]

    @property
    def zitierweise(self) -> str:
        return str(_bearbeiten.dok_eigenschaft(self.kennung, "zitierweise") or "APA")

    @zitierweise.setter
    def zitierweise(self, name: str) -> None:
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_eigenschaft_setzen(self.kennung, "zitierweise", name))

    def quelle_hinzufuegen(self, q: dict) -> None:
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_quelle_setzen(self.kennung, q))

    def quelle_entfernen(self, tag: str) -> None:
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_quelle_loeschen(self.kennung, tag))
