"""Die Aktionen der Übersetzungsansicht, unter den Namen, die Knöpfe und Menü in den Daten nennen."""
from __future__ import annotations

from collections.abc import Callable
from functools import partial

from writer.funktionen.ki import uebersetzungssteuerung as s

from .anschluss import (einstellungen_oeffnen, kann_uebersetzen, kopieren, markierter_text, markierung_ersetzen, merken, uebersetzen)
from .zustaende import fertig, meldung, schrift_setzen


def aktionen(a, zurueck: Callable[[], None]) -> dict[str, Callable]:
    """Zuordnung der Knöpfe zu ihren Aktionen."""
    return {
        "zurueck": zurueck,
        "tauschen": partial(_tauschen, a),
        "uebersetzen": partial(_uebersetzen, a),
        "kopieren": lambda: kopieren(a.teile["ergebnis"].toPlainText()),
        "ersetzen": partial(_ersetzen, a),
        "beim_markieren": partial(_beim_markieren, a),
        "schrift": partial(schrift_setzen, a),
        "eintrag": partial(_eintrag_zeigen, a),
        "verlauf_loeschen": partial(_verlauf_loeschen, a),
        "einstellungen": lambda: einstellungen_oeffnen(a.fenster),
    }


def _tauschen(a) -> None:
    """Quell- und Zielsprache tauschen."""
    quelle, ziel = a.teile["quelle"], a.teile["ziel"]
    neu = s.tauschen(quelle.currentData(), ziel.currentData())
    if neu is None:
        return
    uebersetzung = a.teile["ergebnis"].toPlainText()
    quelle.setCurrentIndex(quelle.findData(neu[0]))
    ziel.setCurrentIndex(ziel.findData(neu[1]))
    if uebersetzung:                            # die Übersetzung wird zur neuen Eingabe
        a.teile["eingabe"].setPlainText(uebersetzung)
        a.teile["ergebnis"].clear()


def _uebersetzen(a) -> None:
    """Text übersetzen."""
    text, quelle, ziel = a.teile["eingabe"].toPlainText(), a.teile["quelle"].currentData(), a.teile["ziel"].currentData()
    a.teile["ergebnis"].clear()
    meldung(a)
    a.eigen = kann_uebersetzen(a.fenster, text)
    if not a.eigen:
        meldung(a, "uebersetzung.leer")
        return
    uebersetzen(a.fenster, text, ziel, quelle, lambda ergebnis: fertig(a, s.Eintrag(quelle, ziel, text, ergebnis)))
    a.eigen = not a.teile["los"].isEnabled()    # nicht gestartet (kein Modell, abgelehnt): spätere Läufe gehören nicht uns


def _ersetzen(a) -> None:
    """Markierung durch die Übersetzung ersetzen."""
    if not markierter_text(a.fenster):
        meldung(a, "uebersetzung.ohne_markierung")
        return
    meldung(a)
    markierung_ersetzen(a.fenster, a.teile["ziel"].currentData(), a.teile["quelle"].currentData())


def _beim_markieren(a, an: bool) -> None:
    """Übersetzen beim Markieren schalten."""
    a.beim_markieren = an
    merken(a.fenster, "beim_markieren", an)


def _eintrag_zeigen(a, eintrag) -> None:
    """Verlaufseintrag anzeigen."""
    for name, wert in (("quelle", eintrag.quelle), ("ziel", eintrag.ziel)):
        a.teile[name].setCurrentIndex(max(0, a.teile[name].findData(wert)))
    a.teile["eingabe"].setPlainText(eintrag.text)
    a.teile["ergebnis"].setPlainText(eintrag.uebersetzung)
    meldung(a)


def _verlauf_loeschen(a) -> None:
    """Verlauf leeren."""
    a.verlauf = ()
