"""Rechnet aus Vorlage, Optionen und Tabellengröße den Plan der Zellformate: Füllung, Linien, Fettdruck.

Zwei Arten von Vorlagen: die voreingestellten Stile (``stilkatalog``) mit Themenfarbe („Stil 2|#4874cb“) und die benannten Farbvorlagen
(``tabellenstil.VORLAGEN``). Der Plan beschreibt nur; angewendet wird er über die Bearbeitung."""
from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from core.formatierung.farben import Farbe
from core.tabellen.formatierung.diagonalen import EINE_DIAGONALE, angabe as diagonal_angabe
from core.tabellen.formatierung.stilkatalog import (DUENN, ERSTE_SPALTE, KOPF, LETZTE_SPALTE, LETZTE_ZEILE, STILE, STREIFEN, STREIFEN_SPALTEN,
    Tabellenstil)
from core.tabellen.formatierung.tabellenstil import VORLAGEN, zeilengrund

KEINE_LINIE = "keine"
HELL, MITTEL = 0.8, 0.4                                          # Anteil Weiß der hellen und der mittleren Tönung


@dataclass(frozen=True)
class Zellplan:
    """Geplantes Format einer Zelle: Lage, Formatwerte und ob Textformat (Fett, Schriftfarbe) gilt."""
    zeile: int
    spalte: int
    format: tuple                                                # ((Schlüssel, Wert oder None), …)
    textformat: bool                                             # ob Fettdruck und Schriftfarbe gesetzt werden
    fett: bool = False
    textfarbe: str | None = None


@dataclass(frozen=True)
class Stilplan:
    """Geplantes Format einer ganzen Tabelle: Tabellenwerte und Zellpläne."""
    tabelle: tuple                                               # ((Schlüssel, Wert oder None), …)
    zellen: tuple


def stilname(schluessel: str, farbe: str) -> str:
    """Name einer Tabellenvorlage aus Schlüssel und Farbe."""
    return f"{schluessel}|{farbe}"


def zerlege(vorlage: str) -> tuple[str, str]:
    """(Schlüssel, Themenfarbe) einer Vorlagenangabe; Farbvorlagen haben keine Themenfarbe."""
    schluessel, _, farbe = vorlage.partition("|")
    return schluessel, farbe


def stil(schluessel: str) -> Tabellenstil | None:
    """Tabellenstil mit diesem Schlüssel; ``None``, wenn es keinen gibt."""
    return next((s for s in STILE if s.schluessel == schluessel), None)


def bekannt(vorlage: str) -> bool:
    """Wahr, wenn die Vorlage eine Farbvorlage oder ein bekannter Stil ist."""
    return vorlage in VORLAGEN or stil(zerlege(vorlage)[0]) is not None


def toenung(farbe: str, weiss: float) -> str:
    """``farbe`` mit dem Anteil ``weiss`` gemischt."""
    rgb = (int(farbe[i:i + 2], 16) for i in (1, 3, 5))
    return "#" + "".join(f"{round(k + (255 - k) * weiss):02x}" for k in rgb)


def _tabellenwerte(vorlage: str, optionen: int, rahmen: bool, rahmenfarbe: str) -> tuple:
    """Formatwerte der Tabelle selbst: Vorlage, Optionen, Kopfzeilen und Rahmen."""
    return (("vorlage", vorlage), ("optionen", optionen or None), ("kopfzeilen", 1 if optionen & KOPF else None),
            ("rahmen_breite", 1.0 if rahmen else None), ("rahmen_farbe", rahmenfarbe if rahmen else None),
            ("rahmen_art", "einfach" if rahmen else None))


def _lage(optionen: int, z: int, s: int, zs: int, ss: int, zeilen: int, spalten: int) -> tuple[bool, bool, bool, bool]:
    """(erste Zeile, letzte Zeile, erste Spalte, letzte Spalte) — jeweils nur, wenn die Option eingeschaltet ist."""
    return (bool(optionen & KOPF) and z == 0, bool(optionen & LETZTE_ZEILE) and z + zs == zeilen,
            bool(optionen & ERSTE_SPALTE) and s == 0, bool(optionen & LETZTE_SPALTE) and s + ss == spalten)


def _gebaendert(optionen: int, z: int, s: int) -> bool:
    """Wahr, wenn die Zelle laut Optionen in einer Streifenzeile oder -spalte liegt."""
    zeile = bool(optionen & STREIFEN) and (z - (1 if optionen & KOPF else 0)) % 2 == 0
    spalte = bool(optionen & STREIFEN_SPALTEN) and (s - (1 if optionen & ERSTE_SPALTE else 0)) % 2 == 0
    return zeile or spalte


def _linie(farbe: str, breite: float, art: str = "einfach") -> str:
    """Linienbeschreibung aus Farbe, Breite und Art; ohne Breite keine Linie."""
    return f"{farbe}|{breite:g}|{art}" if breite > 0 else KEINE_LINIE


def _kanten(st: Tabellenstil, farbe: str, z: int, s: int, zs: int, ss: int, zeilen: int, spalten: int) -> tuple:
    """Die vier Kantenlinien einer Zelle nach Stil und Lage in der Tabelle."""
    linie = Farbe.WEISS if st.flaeche else farbe

    def waagrecht(grenze: int) -> str:
        """Waagrechte Linie an der Gitterlinie ``grenze``."""
        if grenze == 0:
            return _linie(linie, st.oben, st.aussen_art)
        if grenze == zeilen:
            return _linie(linie, st.unten, st.aussen_art)
        return _linie(linie, st.kopflinie if grenze == 1 and st.kopflinie else st.innen_h)

    def senkrecht(grenze: int) -> str:
        """Senkrechte Linie an der Gitterlinie ``grenze``."""
        if grenze == 0:
            return _linie(linie, st.links, st.aussen_art)
        if grenze == spalten:
            return _linie(linie, st.rechts, st.aussen_art)
        return _linie(linie, st.spaltenlinie if grenze == 1 and st.spaltenlinie else st.innen_v)

    schraeg = diagonal_angabe(linie, DUENN, "einfach", EINE_DIAGONALE) if st.diagonale and z == 0 and s == 0 else None
    return (("rahmen_oben", waagrecht(z)), ("rahmen_unten", waagrecht(z + zs)), ("rahmen_links", senkrecht(s)),
            ("rahmen_rechts", senkrecht(s + ss)), ("rahmen_diagonal", schraeg))


def _voreinstellung(st: Tabellenstil, vorlage: str, farbe: str, optionen: int, zellen: Sequence, zeilen: int, spalten: int) -> Stilplan:
    """Plan für einen Stil: Zellformate nach Kopfzeile, Streifen, Spalten- und Zeilenbetonung."""
    plaene = []
    for z, s, zs, ss in zellen:
        betont = any(_lage(optionen, z, s, zs, ss, zeilen, spalten))
        if betont:
            grund = farbe if st.flaeche else toenung(farbe, MITTEL)
        elif _gebaendert(optionen, z, s):
            grund = toenung(farbe, MITTEL if st.flaeche else HELL)
        else:
            grund = toenung(farbe, HELL) if st.flaeche else None
        rand = z == 0 or s == 0 or z + zs == zeilen or s + ss == spalten
        plaene.append(Zellplan(z, s, (("hintergrund", grund),) + _kanten(st, farbe, z, s, zs, ss, zeilen, spalten),
                               rand, betont, Farbe.WEISS if betont and st.flaeche else None))
    return Stilplan(_tabellenwerte(vorlage, optionen, False, ""), tuple(plaene))


def _farbvorlage(name: str, optionen: int, zellen: Sequence, zeilen: int, spalten: int, rahmenfarbe: str) -> Stilplan:
    """Plan für eine Farbvorlage mit Kopf-, Streifen- und Rahmenfarben."""
    kopf_fill, kopf_schrift, streifen_fill, rahmen = VORLAGEN[name]
    kopf = bool(optionen & KOPF)
    plaene = []
    for z, s, zs, ss in zellen:
        erste_zeile, letzte_zeile, erste_spalte, letzte_spalte = _lage(optionen, z, s, zs, ss, zeilen, spalten)
        grund = zeilengrund(z, kopf, kopf_fill, streifen_fill if optionen & STREIFEN else "") or None
        if grund is None and optionen & STREIFEN_SPALTEN and (s - (1 if optionen & ERSTE_SPALTE else 0)) % 2 == 1:
            grund = streifen_fill
        if grund is None and (letzte_zeile or letzte_spalte):
            grund = streifen_fill
        fett = erste_zeile or erste_spalte or letzte_zeile or letzte_spalte
        schrift = kopf_schrift if erste_zeile and kopf_fill else None
        rand = fett or s == 0 or z == 0 or z + zs == zeilen or s + ss == spalten
        schraeg = (("rahmen_diagonal", None),)
        kanten = tuple((f"rahmen_{k}", None) for k in ("oben", "unten", "links", "rechts"))
        plaene.append(Zellplan(z, s, (("hintergrund", grund),) + kanten + schraeg, rand, fett, schrift))
    return Stilplan(_tabellenwerte(name, optionen, bool(rahmen), rahmenfarbe), tuple(plaene))


def plan(vorlage: str, optionen: int, zellen: Sequence, zeilen: int, spalten: int, rahmenfarbe: str) -> Stilplan:
    """``zellen``: (Zeile, Spalte, Zeilenspanne, Spaltenspanne) aller sichtbaren Zellen. ``vorlage`` muss ``bekannt`` sein."""
    if vorlage in VORLAGEN:
        return _farbvorlage(vorlage, optionen, zellen, zeilen, spalten, rahmenfarbe)
    schluessel, farbe = zerlege(vorlage)
    return _voreinstellung(stil(schluessel), vorlage, farbe or Farbe.SCHWARZ, optionen, zellen, zeilen, spalten)
