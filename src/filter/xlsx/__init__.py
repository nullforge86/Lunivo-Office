"""Filter XLSX: ein einfaches Tabellenblatt schreiben und lesen (Austausch kleiner Datentabellen mit einem Tabellenprogramm).

Tür des Pakets: Aufrufer außerhalb importieren die hier genannten Namen von hier."""
from __future__ import annotations

from .tabellenblatt import XlsxFehler, tabelle_lesen, tabelle_schreiben

__all__ = ["XlsxFehler", "tabelle_lesen", "tabelle_schreiben"]
