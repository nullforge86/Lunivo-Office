"""Tür des Pakets ``writer.funktionen.xml_struktur``: Aufrufer außerhalb importieren ``schemabibliothek`` und ``schemadokument`` von hier."""
from __future__ import annotations

from writer.funktionen.xml_struktur import bibliothek as schemabibliothek
from writer.funktionen.xml_struktur import dokument as schemadokument

__all__ = ["schemabibliothek", "schemadokument"]
