"""Abfragen des Reiters „Tabellentools“: Eigenschaften der Tabelle, Formeln und die Möglichkeit, nach Spalten zu teilen."""
from __future__ import annotations

from core.layout.drucklayout.grundlagen import ZELLEN_POLSTER
from core.tabellen.modell import FUNKTIONEN, RICHTUNGEN, spaltengrenze_frei, stellen_in_richtung
from framework.befehle.ausfuehrung import lesen
from framework.befehle.tabellenwerkzeuge.typen import Tabelleneigenschaften

_RAENDER = ("polster_oben", "polster_unten", "polster_links", "polster_rechts")


def _zahl(wert) -> float:
    """Wert als Zahl; sonst 0."""
    return float(wert) if isinstance(wert, (int, float)) else 0.0


def eigenschaften(kennung: int, tabellen_id: int, zeile: int, spalte: int) -> Tabelleneigenschaften | None:
    """Der Stand der Tabelle; Zeile, Spalte und Zelle sind die der Schreibmarke."""
    def abfrage(s):
        """Eigenschaften der Tabelle aus ihrem Format lesen."""
        t = s.dokument.tabelle(tabellen_id)
        f = t.format
        zelle = t.zelle(zeile, spalte).format
        polster = _zahl(f.get("zellpolster")) if "zellpolster" in f else ZELLEN_POLSTER
        eigen = any(n in zelle for n in _RAENDER)
        return Tabelleneigenschaften(
            breite_art=f.get("breite_art") or ("fest" if "breite" in f else "auto"), breite=_zahl(f.get("breite")),
            ausrichtung=f.get("ausrichtung") or "links", einzug_links=_zahl(f.get("einzug_links")),
            umgebend="frei_x" in f or "frei_y" in f, frei_x=_zahl(f.get("frei_x")), frei_y=_zahl(f.get("frei_y")),
            zellpolster=polster, zellabstand=_zahl(f.get("zellabstand")), alt_titel=f.get("alt_titel") or "", alt_text=f.get("alt_text") or "",
            kopfzeilen=int(f.get("kopfzeilen") or 0), zeile=zeile, spalte=spalte,
            zeilenhoehen=tuple(float(h) for h in t.zeilenhoehen), zeilen_exakt=tuple(int(z) for z in f.get("zeilenhoehe_exakt") or ()),
            spaltenbreiten=tuple(float(b) for b in t.spaltenbreiten), vertikal=zelle.get("vertikal") or "oben",
            zellraender=tuple(_zahl(zelle[n]) if n in zelle else polster for n in _RAENDER) if eigen else None)
    return lesen(kennung, abfrage)


def kopfzeilen(kennung: int, tabellen_id: int) -> int:
    """Anzahl der Kopfzeilen der Tabelle."""
    return lesen(kennung, lambda s: int(s.dokument.tabelle(tabellen_id).format.get("kopfzeilen") or 0)) or 0


def hat_verbundene_zellen(kennung: int, tabellen_id: int) -> bool:
    """Wahr, wenn die Tabelle verbundene Zellen enthält."""
    def abfrage(s):
        """Prüft alle Zellen der Tabelle auf Verbund."""
        return any(c.verdeckt_von is not None or c.zeilenspanne > 1 or c.spaltenspanne > 1 for zeile in s.dokument.tabelle(tabellen_id).zellen for c in zeile)
    return bool(lesen(kennung, abfrage))


def spalten_teilbar(kennung: int, tabellen_id: int, ab_spalte: int) -> bool:
    """Wahr, wenn die Tabelle ab der Spalte geteilt werden kann."""
    return bool(lesen(kennung, lambda s: spaltengrenze_frei(s.dokument.tabelle(tabellen_id), ab_spalte)))


def formelfunktionen() -> tuple[str, ...]:
    """Verfügbare Formelfunktionen."""
    return FUNKTIONEN


def formelrichtungen() -> tuple[str, ...]:
    """Verfügbare Formelrichtungen (links, rechts, oben, unten)."""
    return RICHTUNGEN


def formelvorschlag(kennung: int, tabellen_id: int, zeile: int, spalte: int) -> str:
    """Die Vorgabe des Fensters „Formel“: die Summe über der Zelle, in der ersten Zeile die Summe links davon."""
    def abfrage(s):
        """Vorgeschlagene Formel für die Zelle."""
        t = s.dokument.tabelle(tabellen_id)
        return "=SUM(ABOVE)" if stellen_in_richtung(t.zeilen, t.spalten, zeile, spalte, "ABOVE") else "=SUM(LEFT)"
    return lesen(kennung, abfrage) or "=SUM(ABOVE)"
