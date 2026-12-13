"""Die Ereignisse des Fensters „Unterschrift“: Änderungen der Felder ziehen den Zustand nach (``unterschrift_zustaende``)."""
from __future__ import annotations

from vcl.oberflaeche.widgets.dialoge.einfuegen.unterschrift_zustaende import bild_nachziehen, eingabe_nachziehen, freigeben, stift_nachziehen


def unterschrift_verbinden(d) -> None:
    """Name, Schrift und Farbe erneuern den Schriftzug; Farbe und Stärke den Stift; „Weißen Hintergrund entfernen“ das Bild;
    Zeichnung und Reiterwechsel die Freigabe."""
    t = d.teile
    t["name"].textChanged.connect(lambda _x: eingabe_nachziehen(d))
    t["schrift"].currentFontChanged.connect(lambda _f: eingabe_nachziehen(d))
    t["farbe_eingabe"].farbeGeaendert.connect(lambda _f: eingabe_nachziehen(d))
    t["farbe_zeichnen"].farbeGeaendert.connect(lambda _f: stift_nachziehen(d))
    t["staerke"].currentIndexChanged.connect(lambda _i: stift_nachziehen(d))
    t["hintergrund"].toggled.connect(lambda _an: bild_nachziehen(d))
    t["flaeche"].geaendert.connect(lambda: freigeben(d))
    d.reiter.currentChanged.connect(lambda _i: freigeben(d))
