"""Literaturquellen und Zitierweise des Dokuments am Editor."""
from __future__ import annotations

from writer.funktionen import bearbeiten as _bearbeiten


class QuellenTeil:
    """Literaturquellen im Editor."""
    @property
    def quellen(self) -> list:
        """Die Literaturquellen des Dokuments (Kopie; ändern über ``quelle_hinzufuegen`` und ``quelle_entfernen``)."""
        return [dict(q) for q in _bearbeiten.dok_quellen(self.kennung)]

    @property
    def zitierweise(self) -> str:
        """Eingestellte Zitierweise."""
        return str(_bearbeiten.dok_eigenschaft(self.kennung, "zitierweise") or "APA")

    @zitierweise.setter
    def zitierweise(self, name: str) -> None:
        """Zitierweise setzen."""
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_eigenschaft_setzen(self.kennung, "zitierweise", name))

    def quelle_hinzufuegen(self, q: dict) -> None:
        """Quelle speichern."""
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_quelle_setzen(self.kennung, q))

    def quelle_entfernen(self, tag: str) -> None:
        """Quelle löschen."""
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_quelle_loeschen(self.kennung, tag))
