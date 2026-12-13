"""Der Zustand des Fensters „Quelle“: Quellentypen aus dem Programmkern, Angaben der Quelle, Ergebnis."""
from __future__ import annotations

from writer.anbindung import quellentypen


def fuellen(d, q) -> None:
    """Typen aus dem Kern (ohne Quelle der erste), dann die Angaben der Quelle."""
    typen = list(quellentypen())
    d.teile["typ"].addItems(typen)
    d.teile["typ"].setCurrentText((q.typ if q else "") or typen[0])
    for k in d.daten["eingaben"]:
        d.teile[k].setText(getattr(q, k) if q else "")


def ergebnis(d) -> dict:
    """Angaben der Quelle."""
    e = {k: d.teile[k].text().strip() for k in d.daten["eingaben"]}
    e["typ"] = d.teile["typ"].currentText()
    return e
