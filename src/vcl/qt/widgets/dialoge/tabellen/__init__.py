"""Tür des Pakets ``vcl.qt.widgets.dialoge.tabellen``: Tabelle einfügen und Tabelleneigenschaften. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .tabellen_eigenschaften_dialog import TabellenEigenschaftenDialog
from .multidiagonal_dialog import MultidiagonaleDialog
from .table_dialog import TableDialog

__all__ = ["MultidiagonaleDialog", "TabellenEigenschaftenDialog", "TableDialog"]
