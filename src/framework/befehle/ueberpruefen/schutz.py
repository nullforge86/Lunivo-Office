"""Dokumentschutz (Überprüfen ▸ Bearbeitung einschränken): Zustand abfragen, Schutz starten und beenden, Formatvorlagen beschränken.

Der Schutz gehört zum Dokument (er wird mit ihm gespeichert) und wird im Kern durchgesetzt. Die Befehle geben bei Erfolg ``""`` zurück, sonst
die Meldung für den Benutzer."""
from __future__ import annotations

from core.bearbeitung.protokoll import BearbeitungsFehler
from framework.ereignisse import melder
from framework.schnittstellen.datentypen import Art, Ereignis, Schutzzustand
from framework.sitzungen import ANZEIGE, sitzung as _steuerung

SCHUTZ_HINWEIS = "Das Dokument ist geschützt (Überprüfen ▸ Bearbeitung einschränken)."
FEHLT = "Es ist kein Dokument geöffnet."


def ist_geschuetzt(schutz: str | None, *arten: str) -> bool:
    """Steht ein Dokumentschutz einer dieser Arten?"""
    return schutz is not None and schutz in arten


def zustand(kennung: int) -> Schutzzustand:
    """Schutzzustand des Dokuments."""
    satz = _steuerung._sitzungen.get(kennung)
    if satz is None:
        return Schutzzustand()
    s = satz.sitzung
    schutz = s.schutz
    frei = set(s.freie_absaetze())
    bereiche, vorher = 0, False
    for absatz in s.dokument.absaetze():
        jetzt = absatz.id in frei
        bereiche += jetzt and not vorher
        vorher = jetzt
    return Schutzzustand(schutz.art, schutz.formate, tuple(schutz.vorlagen), bool(schutz.kennwort), bereiche, s.auswahl.kopf.absatz_id in frei)


def _tun(kennung: int, tat) -> str:
    """Schutzänderung ausführen; liefert die Fehlermeldung oder leer."""
    satz = _steuerung._sitzungen.get(kennung)
    if satz is None:
        return FEHLT
    try:
        tat(satz.sitzung)
    except BearbeitungsFehler as e:
        return str(e)
    melder.melden(Ereignis(Art.GEAENDERT, "dokument_geaendert", {"kennung": kennung}))
    melder.melden(Ereignis(Art.GEAENDERT, ANZEIGE, {"kennung": kennung}))
    return ""


def starten(kennung: int, art: str, kennwort: str = "", formate: bool = False, vorlagen: tuple[str, ...] = ()) -> str:
    """Dokumentschutz starten."""
    return _tun(kennung, lambda s: s.schutz_starten(art, kennwort, formate, tuple(vorlagen)))


def beenden(kennung: int, kennwort: str = "") -> str:
    """Dokumentschutz mit Kennwort beenden."""
    return _tun(kennung, lambda s: s.schutz_beenden(kennwort))


def formate_beschraenken(kennung: int, an: bool, vorlagen: tuple[str, ...] = ()) -> str:
    """Formatierung auf erlaubte Vorlagen beschränken oder freigeben."""
    return _tun(kennung, lambda s: s.formatschutz_setzen(an, tuple(vorlagen)))


def bereich_freigeben(kennung: int, an: bool) -> str:
    """Die Absätze der Auswahl als bearbeitbar kennzeichnen (oder die Kennzeichnung aufheben)."""
    return _tun(kennung, lambda s: s.bereiche_freigeben(an))


def freigaben_entfernen(kennung: int) -> str:
    """Alle Freigaben für bearbeitbare Bereiche entfernen."""
    return _tun(kennung, lambda s: s.freigaben_entfernen())
