"""Menüs aus Daten: Die Zeilen (Art, Textstichwort, Symbol, Aktion, Zustand) stehen in ``ressourcen/daten/*.json``, was eine Aktion tut und
welchen Zustand sie zeigt, meldet die Funktion über den ``MenueAnschluss``. Aussehen und Bau liegen allein hier und in ``MenueListe``.

Zeilenarten: ``trenner``, ``titel`` (grauer Abschnittstitel), ``eintrag``, ``schalter``, ``haken`` (Eintrag mit Haken, der umschaltet),
``wahl`` (Haken beim gewählten Wert), ``untermenue``, ``liste`` (Zeilen aus dem Zustand; mit ``zustand`` Haken bei den gewählten Werten),
``zahl`` (Eintrag mit Zahlfeld; der Zustand meldet Wert, kleinsten, größten und übersprungenen Wert),
``kalender`` (Monatsblatt; der Zustand meldet Jahr, Monat und Sprache, ``blatt`` nennt die Abfrage des Blatts, ``bleibt``: ein Tag schließt nicht)."""
from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass, field

from vcl.oberflaeche.widgets.bausteine.abstaende import ICON_NORMAL
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
import vcl.oberflaeche.widgets.bausteine.symbole as symbole

from .menue_liste import MenueListe


@dataclass(frozen=True)
class MenueAnschluss:
    """``aktionen``: Name → Funktion (Schalter, Wahl und Liste übergeben den Wert). ``zustaende``: Name → Abfrage des Werts.
    ``listen``: Name → Abfrage der Zeilen als Folge von (Beschriftung, Wert)."""
    aktionen: Mapping[str, Callable]
    zustaende: Mapping[str, Callable] = field(default_factory=dict)
    listen: Mapping[str, Callable] = field(default_factory=dict)


def menue_aus_daten(menue: MenueListe, zeilen: list, anschluss: MenueAnschluss) -> None:
    """Menü aus einer Datenbeschreibung aufbauen."""
    for zeile in zeilen:
        _BAUER[zeile["art"]](menue, zeile, anschluss)


def _bild(zeile: dict):
    """Symbol der Zeile."""
    return symbole.symbolbild(zeile["symbol"], ICON_NORMAL) if zeile.get("symbol") else None


def _aktiv(zeile: dict, anschluss: MenueAnschluss) -> bool:
    """Wahr, wenn die Zeile wählbar ist."""
    return bool(anschluss.zustaende[zeile["aktiv"]]()) if "aktiv" in zeile else True


def _trenner(menue, zeile, anschluss) -> None:
    """Trennlinie einfügen."""
    menue.trenner()


def _titel(menue, zeile, anschluss) -> None:
    """Grauen Abschnittstitel einfügen."""
    menue.titel(_t(zeile["text"]))


def _hinweis(zeile: dict) -> str:
    """Hinweistext der Zeile (auch an grauen Zeilen sichtbar)."""
    return _t(zeile["hinweis"]) if zeile.get("hinweis") else ""


def _eintrag(menue, zeile, anschluss) -> None:
    """Gewöhnlichen Eintrag einfügen; ohne ``aktion`` eine Zeile, die nur mit ``aktiv`` und ``hinweis`` erklärt, wann sie geht."""
    menue.eintrag(_t(zeile["text"]), anschluss.aktionen[zeile["aktion"]] if "aktion" in zeile else None, symbol=_bild(zeile),
                  aktiv=_aktiv(zeile, anschluss), tip=_hinweis(zeile))


def _schalter(menue, zeile, anschluss) -> None:
    """Schalter einfügen."""
    z = menue.schalter(_t(zeile["text"]), bool(anschluss.zustaende[zeile["zustand"]]()), anschluss.aktionen[zeile["aktion"]], symbol=_bild(zeile))
    if zeile.get("hinweis"):
        z.setToolTip(_t(zeile["hinweis"]))


def _haken(menue, zeile, anschluss) -> None:
    """Eintrag mit Haken; der Klick schaltet um, die Aktion bekommt den neuen Zustand."""
    an = bool(anschluss.zustaende[zeile["zustand"]]())
    menue.eintrag(_t(zeile["text"]), lambda: anschluss.aktionen[zeile["aktion"]](not an), symbol=_bild(zeile), haken=an)


def _wahl(menue, zeile, anschluss) -> None:
    """Eintrag mit festem Wert einfügen (Haken beim gewählten Wert); ohne ``aktion`` zeigt er nur den Stand."""
    wert = zeile["wert"]
    menue.eintrag(_t(zeile["text"]), (lambda: anschluss.aktionen[zeile["aktion"]](wert)) if "aktion" in zeile else None, symbol=_bild(zeile),
                  haken=anschluss.zustaende[zeile["zustand"]]() == wert, aktiv=_aktiv(zeile, anschluss), tip=_hinweis(zeile))


def _zahl(menue, zeile, anschluss) -> None:
    """Eintrag mit Zahlfeld einfügen; ``muster``: Textstichwort der Beschriftung des Werts mit ``{0}``."""
    wert, von, bis, ohne = anschluss.zustaende[zeile["zustand"]]()
    menue.zahl(_t(zeile["text"]), wert, von, bis, anschluss.aktionen[zeile["aktion"]], symbol=_bild(zeile),
               muster=_t(zeile["muster"]) if zeile.get("muster") else "{0}", ohne=ohne, aktiv=_aktiv(zeile, anschluss))


def _kalender(menue, zeile, anschluss) -> None:
    """Kalender einfügen; ein Klick auf einen Tag ruft die Aktion mit Jahr, Monat und Tag."""
    jahr, monat, sprache = anschluss.zustaende[zeile["zustand"]]()
    menue.kalender(anschluss.zustaende[zeile["blatt"]], jahr, monat, anschluss.aktionen[zeile["aktion"]], sprache=sprache,
                   schliessen=not zeile.get("bleibt", False))


def _untermenue(menue, zeile, anschluss) -> None:
    """Untermenü einfügen."""
    menue_aus_daten(menue.untermenue(_t(zeile["text"]), _bild(zeile), _aktiv(zeile, anschluss)), zeile["unter"], anschluss)


def _liste(menue, zeile, anschluss) -> None:
    """Einträge aus einer Liste einfügen."""
    eintraege = anschluss.listen[zeile["liste"]]()
    gewaehlt = anschluss.zustaende[zeile["zustand"]]() if "zustand" in zeile else None
    for beschriftung, wert in eintraege:
        menue.eintrag(beschriftung, lambda w=wert: anschluss.aktionen[zeile["aktion"]](w), haken=None if gewaehlt is None else wert in gewaehlt)
    if not eintraege:
        menue.eintrag(_t(zeile["leer"]), aktiv=False)


_BAUER = {"trenner": _trenner, "titel": _titel, "eintrag": _eintrag, "schalter": _schalter, "haken": _haken, "wahl": _wahl, "untermenue": _untermenue,
          "liste": _liste, "zahl": _zahl, "kalender": _kalender}
