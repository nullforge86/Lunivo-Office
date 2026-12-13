"""Die Aktionen des Fensters „Inhaltsverzeichnis“, unter den Namen, die die Knöpfe in ``inhaltsverzeichnis.json`` nennen."""
from __future__ import annotations

from collections.abc import Callable
from functools import partial

from vcl.oberflaeche.widgets.dialoge.verweise.inhaltsverzeichnis_optionen_dialog import InhaltsverzeichnisOptionenDialog


def aktionen(d) -> dict[str, Callable]:
    """Zuordnung der Knöpfe zu ihren Aktionen."""
    return {"optionen": partial(_optionen, d)}


def _optionen(d) -> None:
    """Fenster „Optionen für Inhaltsverzeichnis“ (in der Seitenleiste als Seite über diesem); vergibt es höhere Ebenen, wachsen „Ebenen anzeigen“
    mit."""
    ebenen = d.teile["ebenen"]
    o = InhaltsverzeichnisOptionenDialog(d, {**d.quellen, "ebenen": int(ebenen.value())}, d.vorlagen, int(ebenen.maximum()))
    if o.exec():
        r = o.ergebnis()
        d.quellen.update({s: r[s] for s in d.daten["quellen"]})
        ebenen.setValue(r["ebenen"])
