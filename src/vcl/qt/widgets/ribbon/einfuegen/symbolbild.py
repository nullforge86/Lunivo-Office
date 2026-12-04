"""Das Symbol eines Menüeintrags im Reiter „Einfügen“ (eine Größe für alle Klappen)."""
from __future__ import annotations

from vcl.qt.widgets.bausteine.symbole.bauteile import symbolbild


class EinfuegenSymbolbild:
    @staticmethod
    def _sym(name):
        return symbolbild(name, 18)
