"""Formatvorlagen anwenden (Start ▸ Formatvorlagen, Tastenkürzel, Gliederungsebene): Die Vorlage kommt aus dem Katalog ins Dokument und wird
auf die Auswahl angewandt – über den Änderungsrahmen."""
from __future__ import annotations

from core.formatierung.absatz import tabs_als_text as _als_text, tabs_aus_text as _aus_text
from collections.abc import Mapping
from types import MappingProxyType

from core.dokument import Auswahl, Position
from core.formatvorlagen.absatz import vorlage_abgleichen, vorlage_anwenden, werte_aus_auswahl
from core.suche.textsuche import gehe_zu_stellen
from framework.befehle.ausfuehrung import ausfuehren, lesen


def formatvorlage_anwenden(kennung: int, name: str) -> bool:
    """→ ``False``, wenn es die Vorlage nicht gibt oder das Dokument schreibgeschützt ist."""
    return bool(ausfuehren(kennung, lambda s: vorlage_anwenden(s, name)))


def formatvorlage_abgleichen(kennung: int, name: str) -> bool:
    """Nach dem Ändern einer Vorlage im Katalog übernimmt das Dokument die neue Definition. → ``True``, wenn sich etwas geändert hat."""
    return bool(ausfuehren(kennung, lambda s: vorlage_abgleichen(s, name)))


def _absaetze_mit(dok, name: str) -> list:
    """Alle Absätze mit der Vorlage ``name``; „Standard“ gilt auch für Absätze ohne Vorlage und für „Fließtext“."""
    gleich = ("", "Standard", "Fließtext") if name in ("Standard", "Fließtext") else (name,)
    return [a for a in dok.absaetze() if (a.format.get("vorlage") or "") in gleich]


def vorlage_stellen(kennung: int, name: str) -> tuple[tuple[int, int], ...]:
    """(von, bis) im Rohtext für jeden Absatz mit der Vorlage ``name``."""
    def suchen(s):
        """Stellen aller Absätze mit der Vorlage."""
        stellen = gehe_zu_stellen(s.dokument)
        return tuple((stellen[a.id], stellen[a.id] + a.laenge) for a in _absaetze_mit(s.dokument, name))
    return lesen(kennung, suchen) or ()


def vorlage_formate_entfernen(kennung: int, name: str) -> int:
    """Nimmt allen Absätzen mit der Vorlage ``name`` die Vorlage und die direkte Formatierung (ein Rückgängig-Schritt). → Zahl der Absätze."""
    def tun(s):
        """Formate der Vorlage von den Absätzen entfernen."""
        ziele = _absaetze_mit(s.dokument, name)
        if not ziele:
            return 0
        ids = [a.id for a in ziele]
        with s.gruppe("Formate entfernen"):
            s.vorlage_anwenden("", absatz_ids=ids)
            for absatz_id in ids:
                a = s.dokument.finde(absatz_id)[3]
                if a.laenge:
                    s.zeichenformat_anwenden({}, Auswahl(Position(a.id, 0), Position(a.id, a.laenge)), ersetzen=True)
        return len(ids)
    return ausfuehren(kennung, tun) or 0


Tabstopp = tuple[float, str, str]              # Millimeter, Ausrichtung, Füllzeichen


def tabs_als_text(stopps: tuple[Tabstopp, ...]) -> str:
    """Tabstopps in der Textform des Katalogs (``30.0:rechts:punkt;80.0:mitte:``)."""
    return _als_text(stopps)


def tabs_aus_text(text: str | None) -> tuple[Tabstopp, ...]:
    """Tabstopps aus gespeichertem Text."""
    return tuple(_aus_text(text))


Katalogwert = str | float | int | bool


def formatvorlage_aus_auswahl(kennung: int) -> Mapping[str, Katalogwert]:
    """Die Felder einer Katalogvorlage aus dem Absatz an der Schreibmarke (Vorgabe für „Neue Formatvorlage“; ohne Liste). Leer ohne Dokument."""
    werte = lesen(kennung, werte_aus_auswahl)
    return MappingProxyType(dict(werte or {}))
