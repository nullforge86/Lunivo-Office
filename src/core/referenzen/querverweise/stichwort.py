"""Stichwörter (Indexeinträge) im Text markieren: an der Markierung, an allen gleichen Stellen oder als einfacher Begriff."""
from __future__ import annotations

from core.dokument import Auswahl


def index_eintragen(k, e, alle: bool = False) -> int:
    """Indexeintrag ``e`` (``stichwoerter.indexeintrag.Eintrag``) an die Markierung setzen (ohne Markierung: das Wort an der
    Schreibmarke); ``alle`` markiert jede Stelle im Dokument mit demselben Text. Gibt die Zahl der markierten Stellen zurück."""
    s = k.sitzung
    if not e.haupt:
        return 0
    start, ende = s._bereich_oder_wort(None)
    stellen = [Auswahl(start, ende)]
    if alle:
        such = s.text(Auswahl(start, ende))
        stellen = s.suche(such, gross_klein=True) or stellen
    zaehler = [0]

    def f(sitz):
        """Indexeinträge an den Stellen als einen Schritt eintragen."""
        with sitz.gruppe("Indexeintrag"):
            for st in stellen:
                sitz.index_eintragen(e.text(), e.schalter(), st)
                zaehler[0] += 1
    k.aendern(f)
    return zaehler[0]


def index_markieren(k, term: str) -> bool:
    """Wort als Indexeintrag markieren; wahr, wenn es gelang."""
    s = k.sitzung
    try:
        start, ende = s._bereich_oder_wort(None)
    except Exception:
        return False
    return k.aendern(lambda sitz: sitz.index_eintragen(term or sitz.text(Auswahl(start, ende)), "", Auswahl(start, ende)))
