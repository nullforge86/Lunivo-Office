"""Befehle des Reiters „Tabellentools“. Jeder Befehl ist ein Schritt für Rückgängig und gibt ``False`` zurück, wenn nichts geschehen ist."""
from __future__ import annotations

from collections.abc import Mapping, Sequence

from core.bearbeitung.operationen import alle_absaetze
from core.bearbeitung.protokoll import BearbeitungsFehler
from core.dokument import Position
from core.tabellen.modell import ergebnis_text, formel_lesen, rechne, stellen_in_richtung, tabelle_spalten_teilen, zahl
from framework.befehle.ausfuehrung import ausfuehren
from framework.schnittstellen.datentypen import Daten


def _zellzahl(tabelle, zeile: int, spalte: int) -> float | None:
    """Zahl aus dem Text der Zelle; ``None``, wenn dort keine steht."""
    return zahl("".join(a.text() for a in alle_absaetze(tabelle.zellen[zeile][spalte].bloecke)))


def _werte(tabelle, stellen) -> list:
    """Zahlen aus den Zellen der Stellen, verdeckte Zellen ausgenommen."""
    return [w for z, s in stellen if tabelle.zellen[z][s].verdeckt_von is None and (w := _zellzahl(tabelle, z, s)) is not None]


def eigenschaften_anwenden(kennung: int, tabellen_id: int, tabellenformat: Mapping[str, Daten], zeilenhoehen: Mapping[int, float],
                           spaltenbreiten: Mapping[int, float], zellformat: Mapping[str, Daten], zellen: Sequence[tuple[int, int]]) -> bool:
    """Die im Fenster „Tabelleneigenschaften“ geänderten Werte; leere Zuordnungen bleiben unberührt."""
    def tat(s):
        """Tabellen- und Zelleigenschaften in der Sitzung anwenden."""
        with s.gruppe("Tabelleneigenschaften"):
            if tabellenformat:
                s.tabellenformat_anwenden(tabellen_id, dict(tabellenformat))
            if zeilenhoehen:
                s.zeilenhoehen_setzen(tabellen_id, dict(zeilenhoehen))
            if spaltenbreiten:
                s.spaltenbreiten_setzen(tabellen_id, dict(spaltenbreiten))
            if zellformat:
                s.zellformat_anwenden(tabellen_id, dict(zellformat), [tuple(z) for z in zellen])
        return True
    return bool(ausfuehren(kennung, tat))


def spalten_teilen(kennung: int, tabellen_id: int, ab_spalte: int) -> bool:
    """Spalten der Tabelle ab der Spalte teilen."""
    return bool(ausfuehren(kennung, lambda s: tabelle_spalten_teilen(s, tabellen_id, ab_spalte) or True))


def formel_einfuegen(kennung: int, tabellen_id: int, zeile: int, spalte: int, formel: str, stellen: int | None) -> bool:
    """Das Ergebnis der Formel als Feld an der Schreibmarke."""
    gelesen = formel_lesen(formel)
    if gelesen is None:
        return False
    funktion, richtung = gelesen

    def tat(s):
        """Formelergebnis in die Zelle einsetzen."""
        t = s.dokument.tabelle(tabellen_id)
        werte = _werte(t, stellen_in_richtung(t.zeilen, t.spalten, zeile, spalte, richtung))
        s.feld_einfuegen(f"={funktion}({richtung})", ergebnis_text(rechne(funktion, werte), stellen))
        return True
    return bool(ausfuehren(kennung, tat))


def _zelltext_setzen(s, tabellen_id: int, zeile: int, spalte: int, text: str) -> None:
    """Text der Zelle ersetzen."""
    t = s.dokument.tabelle(tabellen_id)
    absaetze = alle_absaetze(t.zellen[zeile][spalte].bloecke)
    start = s.zelle_anfang(tabellen_id, zeile, spalte)
    letzter = absaetze[-1]
    s.setze_auswahl(start, Position(letzter.id, letzter.laenge))
    s.text_einfuegen(text)


def _belegt(tabelle, stellen) -> bool:
    """Wahr, wenn eine Zelle belegt oder verbunden ist."""
    return any(tabelle.zellen[z][s].verdeckt_von is not None or any(a.laenge for a in alle_absaetze(tabelle.zellen[z][s].bloecke)) for z, s in stellen)


def schnell_rechnen(kennung: int, tabellen_id: int, zellen: Sequence[tuple[int, int]], funktion: str) -> bool:
    """„Schnelle Kalkulation“: bei mehreren markierten Zeilen steht je Spalte das Ergebnis unter der Auswahl, bei einer Zeile rechts daneben.
    Ist dort kein freier Platz, entsteht eine neue Zeile bzw. Spalte."""
    if len(zellen) < 2:
        return False
    z1, z2 = min(z for z, _s in zellen), max(z for z, _s in zellen)
    s1, s2 = min(s for _z, s in zellen), max(s for _z, s in zellen)

    def tat(s):
        """Schnelle Kalkulation (zum Beispiel Summe) in der Sitzung ausführen."""
        with s.gruppe("Schnelle Kalkulation"):
            t = s.dokument.tabelle(tabellen_id)
            if z2 > z1:
                ziele = [(z2 + 1, sp) for sp in range(s1, s2 + 1)]
                gruppen = [[(z, sp) for z in range(z1, z2 + 1)] for sp in range(s1, s2 + 1)]
            else:
                ziele = [(z1, s2 + 1)]
                gruppen = [[(z1, sp) for sp in range(s1, s2 + 1)]]
            ergebnisse = [_werte(t, g) for g in gruppen]
            if not any(ergebnisse):
                raise BearbeitungsFehler("In der Auswahl steht keine Zahl")
            if z2 > z1 and (z2 + 1 >= t.zeilen or _belegt(t, ziele)):
                s.zeilen_einfuegen(tabellen_id, z2 + 1)
            elif z2 == z1 and (s2 + 1 >= t.spalten or _belegt(t, ziele)):
                s.spalten_einfuegen(tabellen_id, s2 + 1)
            for (z, sp), werte in zip(ziele, ergebnisse):
                if werte:
                    _zelltext_setzen(s, tabellen_id, z, sp, ergebnis_text(rechne(funktion, werte)))
        return True
    return bool(ausfuehren(kennung, tat))
