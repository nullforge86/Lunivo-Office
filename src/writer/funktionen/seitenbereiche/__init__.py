"""Tür des Pakets ``writer.funktionen.seitenbereiche``: Aufrufer außerhalb importieren ``bereichskatalog`` und ``bereichszuordnung``
von hier."""
from writer.funktionen.seitenbereiche import katalog as bereichskatalog
from writer.funktionen.seitenbereiche import zuordnung as bereichszuordnung

__all__ = ["bereichskatalog", "bereichszuordnung"]
