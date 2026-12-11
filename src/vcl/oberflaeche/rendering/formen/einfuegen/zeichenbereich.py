"""Einen leeren Zeichenbereich einfügen (Einfügen ▸ Formen ▸ Neuer Zeichenbereich); gezeichnet wird er vom Kern aus seinen Daten."""
from __future__ import annotations

from vcl.oberflaeche.widgets.objektwerkzeuge.freiobjekte import einfuegen_aus_frei_objekt


def zeichenbereich_einfuegen(ed):
    """Einen leeren Zeichenbereich als freies Objekt einfügen (Größe: ``STANDARD_MASS["zeichenbereich"]``, höchstens die Inhaltsbreite). → Id."""
    return einfuegen_aus_frei_objekt(ed, "zeichenbereich", {"kinder": []})
