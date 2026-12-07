"""Das Symbol eines Menüeintrags im Reiter „Einfügen“ (eine Größe für alle Klappen)."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.symbole import symbolbild


class EinfuegenSymbolbild:
    """Befehle „Symbolbild“ des Reiters „Einfügen“."""
    @staticmethod
    def _sym(name):
        """Menüsymbol."""
        return symbolbild(name, 18)
