"""Stichwörter (Indexeinträge) im Text markieren: an der Markierung, an allen gleichen Stellen, als einfacher Begriff oder automatisch nach
einer Konkordanzdatei (Suchtext und Eintrag je Tabellenzeile oder je Absatz)."""
from __future__ import annotations

from core.dokument import Absatz, Auswahl
from core.referenzen.querverweise.indexeintrag import aus_text

TRENNER_KONKORDANZ = "\t"                    # außerhalb von Tabellen: „Suchtext⇥Eintrag“ in einem Absatz


def _zellentext(zelle) -> str:
    """Text einer Tabellenzelle (ihre Absätze mit Leerzeichen verbunden)."""
    return " ".join(b.text().strip() for b in zelle.bloecke if isinstance(b, Absatz)).strip()


def konkordanz(dok) -> list[tuple[str, str]]:
    """(Suchtext, Indexeintrag) aus einer Konkordanzdatei: je Tabellenzeile die erste und die zweite Spalte, außerhalb von Tabellen je
    Absatz „Suchtext⇥Eintrag“. Fehlt der Eintrag, gilt der Suchtext selbst; der Eintrag darf „Haupt:Unter“ sein."""
    paare: list[tuple[str, str]] = []
    in_tabellen: set[int] = set()
    for t in dok.tabellen():
        for zeile in t.zellen:
            texte = [_zellentext(z) for z in zeile if z.verdeckt_von is None]
            in_tabellen.update(b.id for z in zeile for b in z.bloecke if isinstance(b, Absatz))
            if texte and texte[0]:
                paare.append((texte[0], texte[1] if len(texte) > 1 and texte[1] else texte[0]))
    for a in dok.absaetze():
        if a.id in in_tabellen:
            continue
        such, _t, eintrag = a.text().partition(TRENNER_KONKORDANZ)
        if such.strip():
            paare.append((such.strip(), eintrag.strip() or such.strip()))
    return paare


def index_automatisch(k, paare) -> int:
    """Jede Fundstelle der Suchtexte (ganzes Wort, Groß-/Kleinschreibung beachtet) außerhalb von Verzeichnissen mit ihrem Eintrag markieren,
    alles als ein Schritt; → Zahl der markierten Stellen."""
    s = k.sitzung
    stellen = []
    for such, eintrag in paare:
        e = aus_text(eintrag)
        if not e.haupt:
            continue
        stellen += [(e, st) for st in s.suche(such, gross_klein=True, ganzes_wort=True) if s._absatz(st.anker.absatz_id).format.get("toc") is None]
    if not stellen:
        return 0

    def f(sitz):
        """Die Einträge an allen Fundstellen als einen Schritt eintragen."""
        with sitz.gruppe("Automatisch markieren"):
            for e, st in stellen:
                sitz.index_eintragen(e.text(), e.schalter(), st)
    k.aendern(f)
    return len(stellen)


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
