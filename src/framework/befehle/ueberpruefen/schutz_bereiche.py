"""Abfragen zum Dokumentschutz: die bearbeitbaren Bereiche (auflisten, anspringen) und die Absatzvorlagen, auf die sich die Formatierung
beschränken lässt."""
from __future__ import annotations

from core.dokument import Position
from core.dokument.schutz import IMMER_ERLAUBT
from core.formatvorlagen import eingebaute_vorlagen
from framework.befehle.ansicht import layout_flaechen
from framework.befehle.ausfuehrung import bewegen
from framework.schnittstellen.datentypen import FreierBereich, Schutzvorlage
from framework.sitzungen import sitzung as _steuerung

VORSCHAU_ZEICHEN = 60


def _gruppen(s) -> list[list]:
    """Zusammenhängende freigegebene Absätze in Dokumentreihenfolge."""
    frei, gruppen, vorher = set(s.freie_absaetze()), [], False
    for absatz in s.dokument.absaetze():
        jetzt = absatz.id in frei
        if jetzt:
            if not vorher:
                gruppen.append([])
            gruppen[-1].append(absatz)
        vorher = jetzt
    return gruppen


def freie_bereiche(kennung: int) -> tuple[FreierBereich, ...]:
    """Freie, bearbeitbare Bereiche des geschützten Dokuments."""
    satz = _steuerung._sitzungen.get(kennung)
    if satz is None:
        return ()
    aus = []
    for n, gruppe in enumerate(_gruppen(satz.sitzung)):
        text = " ".join(a.text().strip() for a in gruppe if a.text().strip())
        aus.append(FreierBereich(n, len(gruppe), text[:VORSCHAU_ZEICHEN] or "(leer)"))
    return tuple(aus)


def _waehlen(s, gruppe) -> int:
    """Bereich der Gruppe als Auswahl setzen."""
    s.setze_auswahl(Position(gruppe[0].id, 0), Position(gruppe[-1].id, gruppe[-1].laenge))
    return 1


def bereich_waehlen(kennung: int, nummer: int) -> bool:
    """Freien Bereich mit dieser Nummer wählen."""
    def tat(s):
        """Bereich in der Sitzung wählen."""
        gruppen = _gruppen(s)
        return _waehlen(s, gruppen[nummer]) if 0 <= nummer < len(gruppen) else 0
    return bool(bewegen(kennung, tat))


def naechster_bereich(kennung: int) -> bool:
    """Den nächsten bearbeitbaren Bereich hinter der Schreibmarke auswählen (nach dem letzten wieder den ersten)."""
    def tat(s):
        """Zum nächsten freien Bereich springen."""
        gruppen = _gruppen(s)
        if not gruppen:
            return 0
        reihenfolge = s.dokument.reihenfolge()
        hier = reihenfolge[s.auswahl.kopf.absatz_id]
        weiter = next((g for g in gruppen if reihenfolge[g[0].id] > hier), gruppen[0])
        return _waehlen(s, weiter)
    return bool(bewegen(kennung, tat))


def flaechen(kennung: int) -> tuple[tuple[int, tuple[float, float, float, float]], ...]:
    """(Seitenindex, Rechteck) je Zeile aller bearbeitbaren Bereiche – zum Hervorheben in der Ansicht."""
    satz = _steuerung._sitzungen.get(kennung)
    if satz is None:
        return ()
    aus: list = []
    for g in _gruppen(satz.sitzung):
        aus.extend(layout_flaechen(kennung, (g[0].id, 0), (g[-1].id, g[-1].laenge)))
    return tuple(aus)


def vorlagen(kennung: int) -> tuple[Schutzvorlage, ...]:
    """Alle Absatzvorlagen des Dokuments, nach Namen sortiert."""
    satz = _steuerung._sitzungen.get(kennung)
    if satz is None:
        return ()
    dokument = satz.sitzung.dokument
    eingebaut = set(eingebaute_vorlagen())
    verwendet = {a.format.get("vorlage", "") for a in dokument.absaetze()}
    return tuple(Schutzvorlage(name, name in eingebaut, name in verwendet, name not in IMMER_ERLAUBT)
                 for name, v in sorted(dokument.vorlagen.items(), key=lambda p: p[0].lower()) if v.art == "absatz")
