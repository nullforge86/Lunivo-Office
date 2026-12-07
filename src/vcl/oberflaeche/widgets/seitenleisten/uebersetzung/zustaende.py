"""Der Zustand der Übersetzungsansicht: gemerkte Wahl herstellen, Felder nachziehen, Hinweise zeigen."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.abstaende import SCHRIFT_UEBERSETZUNG
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from writer.funktionen.ki import uebersetzungssteuerung as s

from .anschluss import gemerkt, gemerkt_an, markierter_text, merken, zielsprache, zielsprache_setzen


def anfangen(a) -> None:
    """Anfangszustand herstellen."""
    quelle = a.teile["quelle"]
    quelle.setCurrentIndex(max(0, quelle.findData(gemerkt(a.fenster, "quelle", a.daten["auswahlfelder"]["quelle"]["voran"]["wert"]))))
    ziel_nachziehen(a)
    quelle_gewaehlt(a)
    schrift_setzen(a, gemerkt(a.fenster, "schrift", a.daten["schrift_vorgabe"]))
    a.beim_markieren = gemerkt_an(a.fenster, "beim_markieren")


def oeffnen(a) -> None:
    """Sprache und Markierung übernehmen."""
    ziel_nachziehen(a)
    markierung_uebernehmen(a)
    a.teile["eingabe"].setFocus()


def markierung_uebernehmen(a) -> None:
    """Eine neue Markierung im Dokument wandert in die Eingabe; Getipptes bleibt, solange nichts Neues markiert wird."""
    text = markierter_text(a.fenster)
    if not text or text == a.uebernommen:
        return
    selbst = s.beim_markieren(a.beim_markieren, text, a.uebernommen, a.daten["grenzen"]["zeichen_beim_markieren"]) and a.teile["los"].isEnabled()
    a.uebernommen = text
    a.teile["eingabe"].setPlainText(text)
    if selbst:
        a.aktionen["uebersetzen"]()


def ziel_nachziehen(a) -> None:
    """Zielsprache angleichen."""
    ziel = a.teile["ziel"]
    i = ziel.findData(zielsprache(a.fenster))
    if i >= 0 and i != ziel.currentIndex():
        ziel.blockSignals(True)
        ziel.setCurrentIndex(i)
        ziel.blockSignals(False)


def quelle_gewaehlt(a) -> None:
    """Quellsprache merken."""
    quelle = a.teile["quelle"].currentData()
    merken(a.fenster, "quelle", quelle)
    kann = s.tauschen(quelle, a.teile["ziel"].currentData()) is not None
    a.teile["tausch"].setEnabled(kann)
    a.teile["tausch"].setToolTip(_t(a.daten["knoepfe"]["tausch"]["text"] if kann else "uebersetzung.tauschen_nicht"))


def ziel_gewaehlt(a) -> None:
    """Zielsprache setzen."""
    zielsprache_setzen(a.fenster, a.teile["ziel"].currentData())


def schrift_setzen(a, wert: str) -> None:
    """Schriftgröße setzen."""
    a.schrift = wert if wert in SCHRIFT_UEBERSETZUNG else a.daten["schrift_vorgabe"]
    merken(a.fenster, "schrift", a.schrift)
    for name in a.daten["textfelder"]:
        feld = a.teile[name]
        schrift = feld.font()
        schrift.setPointSize(SCHRIFT_UEBERSETZUNG[a.schrift])
        feld.setFont(schrift)


def meldung(a, stichwort: str = "") -> None:
    """Meldung anzeigen."""
    a.teile["stand"].setText(_t(stichwort) if stichwort else "")


def laeuft(a, an: bool) -> None:
    """Zustand während der Übersetzung."""
    a.teile["los"].setEnabled(not an)
    if not a.eigen:
        return
    if an:
        meldung(a, "uebersetzung.laeuft")
    else:                                   # die Antwort kommt nach diesem Signal und räumt den Hinweis weg; bleibt sie aus, bleibt er stehen
        a.eigen = False
        meldung(a, "uebersetzung.ohne_ergebnis")


def fertig(a, eintrag) -> None:
    """Ergebnis anzeigen."""
    a.teile["ergebnis"].setPlainText(eintrag.uebersetzung)
    meldung(a)
    a.verlauf = s.merken(a.verlauf, eintrag, a.daten["grenzen"]["verlauf"])
