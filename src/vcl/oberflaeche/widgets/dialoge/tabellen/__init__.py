"""Tür des Pakets ``vcl.oberflaeche.widgets.dialoge.tabellen``: Tabelle einfügen und die Fenster der Tabellentools. Aufrufer außerhalb des Pakets
importieren nur von hier."""
from __future__ import annotations

from .multidiagonal_dialog import MultidiagonaleDialog
from .positionierung_dialog import TabellenpositionDialog
from .table_dialog import TableDialog
from .tabelle_sortieren_dialog import TabelleSortierenDialog
from .tabellen_eigenschaften_dialog import TabellenEigenschaftenDialog
from .tabellen_formel_dialog import TabellenFormelDialog
from .tabellenoptionen_dialog import TabellenoptionenDialog
from .zellen_teilen_dialog import ZellenTeilenDialog
from .zellenoptionen_dialog import ZellenoptionenDialog

__all__ = ["MultidiagonaleDialog", "TabelleSortierenDialog", "TabellenEigenschaftenDialog", "TabellenFormelDialog", "TabellenoptionenDialog",
           "TabellenpositionDialog", "TableDialog", "ZellenTeilenDialog", "ZellenoptionenDialog"]
