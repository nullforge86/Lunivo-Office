"""Abfragen des Reiters „Tabellenstil“: Stile, Themenfarben, Optionen, Vorschau, Stand der Tabelle, Diagonalmuster."""
from __future__ import annotations

from core.tabellen.formatierung import (DUENN, ERSTE_SPALTE, KOPF, LETZTE_SPALTE, LETZTE_ZEILE, MUSTER, STIFTBREITEN, STILE, STREIFEN,
    STREIFEN_SPALTEN, THEMENFARBEN, diagonal_strecken, plan, stilname, zerlege)
from framework.befehle.ausfuehrung import lesen
from framework.befehle.tabellenstil.typen import Diagonalmuster, Farbwahl, Stiloption, Stilstand, Vorschaulinie, Vorschauzelle

_KANTENLAGE = {"rahmen_oben": (0.0, 0.0, 1.0, 0.0), "rahmen_unten": (0.0, 1.0, 1.0, 1.0),
               "rahmen_links": (0.0, 0.0, 0.0, 1.0), "rahmen_rechts": (1.0, 0.0, 1.0, 1.0)}
_OHNE_STAND = Stilstand(False, "", "", "", 0)


def stile() -> tuple[str, ...]:
    """Schlüssel der verfügbaren Tabellenstile."""
    return tuple(s.schluessel for s in STILE)


def themenfarben() -> tuple[Farbwahl, ...]:
    """Themenfarben für Tabellenstile."""
    return tuple(Farbwahl(name, wert) for name, wert in THEMENFARBEN)


def stiloptionen() -> tuple[Stiloption, ...]:
    """Die Haken „Schattierungsfüllung“ in der Reihenfolge der Anzeige."""
    return (Stiloption(KOPF, "Erste Zeile"), Stiloption(ERSTE_SPALTE, "Erste Spalte"), Stiloption(STREIFEN, "Gebänderte Zeilen"),
            Stiloption(STREIFEN_SPALTEN, "Gebänderte Spalten"), Stiloption(LETZTE_ZEILE, "Letzte Zeile"),
            Stiloption(LETZTE_SPALTE, "Letzte Spalte"))


def stiftbreiten() -> tuple[float, ...]:
    """Wählbare Stiftbreiten."""
    return tuple(STIFTBREITEN)


def standardbreite() -> float:
    """Standardbreite der Rahmenlinien."""
    return float(DUENN)


def stilangabe(schluessel: str, farbe: str) -> str:
    """Stilname aus Schlüssel und Farbe."""
    return stilname(schluessel, farbe)


def _linien(werte: dict) -> tuple[Vorschaulinie, ...]:
    """Vorschaulinien aus den Randwerten."""
    linien = []
    for name, lage in _KANTENLAGE.items():
        angabe = werte.get(name)
        if angabe and angabe != "keine":
            farbe, breite, art = angabe.split("|")[:3]
            linien.append(Vorschaulinie(*lage, farbe, float(breite), art))
    schraeg = werte.get("rahmen_diagonal")
    if schraeg:
        farbe, breite, art = schraeg.split("|")[:3]
        linien.extend(Vorschaulinie(ax, ay, ex, ey, farbe, float(breite), art) for (ax, ay), (ex, ey) in diagonal_strecken(schraeg))
    return tuple(linien)


def vorschau(vorlage: str, optionen: int, zeilen: int, spalten: int) -> tuple[Vorschauzelle, ...]:
    """So sähe eine Tabelle dieser Größe mit der Vorlage aus (dieselbe Rechnung wie beim Anwenden)."""
    zellen = tuple((z, s, 1, 1) for z in range(zeilen) for s in range(spalten))
    ergebnis = plan(vorlage, optionen, zellen, zeilen, spalten, "")
    return tuple(Vorschauzelle(p.zeile, p.spalte, dict(p.format).get("hintergrund") or "", p.textfarbe or "", _linien(dict(p.format)))
                 for p in ergebnis.zellen)


def stand(kennung: int, tabellen_id: int) -> Stilstand:
    """Aktueller Stilstand der Tabelle."""
    def abfrage(s):
        """Stilstand aus dem Tabellenformat lesen."""
        f = s.dokument.tabelle(tabellen_id).format
        vorlage = f.get("vorlage") or ""
        schluessel, farbe = zerlege(vorlage)
        return Stilstand("optionen" in f or "vorlage" in f, vorlage, schluessel, farbe, int(f.get("optionen") or 0))
    return lesen(kennung, abfrage) or _OHNE_STAND


def diagonalmuster() -> tuple[Diagonalmuster, ...]:
    """Verfügbare Diagonalmuster mit ihren Linien."""
    return tuple(Diagonalmuster(k, linien) for k, linien in MUSTER.items())
