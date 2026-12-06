"""Tür des Pakets ``writer.funktionen.schutz``: Aufrufer außerhalb des Pakets importieren ``schutztexte`` und ``schutzsteuerung`` von hier."""
from writer.funktionen.schutz import texte as schutztexte
from writer.funktionen.schutz import zustand as schutzsteuerung

__all__ = ["schutzsteuerung", "schutztexte"]
