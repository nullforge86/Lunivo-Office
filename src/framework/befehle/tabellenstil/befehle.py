"""Befehle des Reiters „Tabellenstil“. Jeder Befehl ist ein Schritt für Rückgängig und gibt ``False`` zurück, wenn nichts geschehen ist."""
from __future__ import annotations

from collections.abc import Sequence

from core.dokument import Auswahl, Position
from core.tabellen.formatierung import (KOPF, STANDARD_STIL, STREIFEN, VORLAGEN, bekannt, diagonal_angabe, plan, rahmen_setzen, rahmen_uebermalen,
    stilname, zerlege)
from framework.befehle.ausfuehrung import ausfuehren

_KANTEN = ("rahmen_oben", "rahmen_unten", "rahmen_links", "rahmen_rechts", "rahmen_diagonal")


def _gitter(tabelle) -> tuple:
    """(Zeile, Spalte, Zeilenspanne, Spaltenspanne) aller sichtbaren Zellen."""
    return tuple((z, sp, tabelle.zellen[z][sp].zeilenspanne, tabelle.zellen[z][sp].spaltenspanne)
                 for z in range(tabelle.zeilen) for sp in range(tabelle.spalten) if tabelle.zellen[z][sp].verdeckt_von is None)


def _schrift(s, tabellen_id: int, zeile: int, spalte: int, fett: bool, farbe: str | None) -> None:
    """Fett und Schriftfarbe in allen Absätzen einer Zelle setzen."""
    zelle = s.dokument.tabelle(tabellen_id).zellen[zeile][spalte]
    ids = [b.id for b in zelle.bloecke if hasattr(b, "inhalte")]
    if ids:
        ende = s.dokument.absatz(ids[-1]).laenge
        s.zeichenformat_anwenden({"fett": True if fett else None, "farbe": farbe}, Auswahl(Position(ids[0], 0), Position(ids[-1], ende)))


def _planen(s, tabellen_id: int, vorlage: str, optionen: int, rahmenfarbe: str) -> None:
    """Stilplan für die Tabelle berechnen und auf Tabelle und Zellen anwenden."""
    t = s.dokument.tabelle(tabellen_id)
    ergebnis = plan(vorlage, optionen, _gitter(t), t.zeilen, t.spalten, rahmenfarbe)
    with s.gruppe("Tabellenstil"):
        s.tabellenformat_anwenden(tabellen_id, dict(ergebnis.tabelle))
        for p in ergebnis.zellen:
            s.zellformat_anwenden(tabellen_id, dict(p.format), [(p.zeile, p.spalte)])
            if p.textformat:
                _schrift(s, tabellen_id, p.zeile, p.spalte, p.fett, p.textfarbe)


def stil_anwenden(kennung: int, tabellen_id: int, vorlage: str, rahmenfarbe: str) -> bool:
    """Eine Vorlage anwenden; die Optionen der Tabelle bleiben. Eine noch nie gestaltete Tabelle bekommt bei Farbvorlagen Kopfzeile und Streifen."""
    if not bekannt(vorlage):
        return False

    def tat(s):
        """Tabellenstil in der Sitzung anwenden."""
        f = s.dokument.tabelle(tabellen_id).format
        neu = "optionen" not in f and "vorlage" not in f
        optionen = KOPF | STREIFEN if neu and vorlage in VORLAGEN else int(f.get("optionen") or 0)
        _planen(s, tabellen_id, vorlage, optionen, rahmenfarbe)
        return True
    return bool(ausfuehren(kennung, tat))


def option_umschalten(kennung: int, tabellen_id: int, bit: int, themenfarbe: str, rahmenfarbe: str) -> bool:
    """Eine Option umschalten; ohne bekannte Vorlage gilt dafür der Standardstil in der Themenfarbe."""
    def tat(s):
        """Stiloption (Kopfzeile, Streifen, …) in der Sitzung umschalten."""
        f = s.dokument.tabelle(tabellen_id).format
        vorlage = f.get("vorlage") or ""
        if not bekannt(vorlage):
            vorlage = stilname(STANDARD_STIL, themenfarbe)
        _planen(s, tabellen_id, vorlage, int(f.get("optionen") or 0) ^ bit, rahmenfarbe)
        return True
    return bool(ausfuehren(kennung, tat))


def themenfarbe_setzen(kennung: int, tabellen_id: int, farbe: str, rahmenfarbe: str) -> bool:
    """Den voreingestellten Stil der Tabelle in einer anderen Themenfarbe neu anwenden."""
    def tat(s):
        """Themenfarbe des Stils in der Sitzung setzen."""
        f = s.dokument.tabelle(tabellen_id).format
        schluessel, alt = zerlege(f.get("vorlage") or "")
        if not alt:
            return False
        _planen(s, tabellen_id, stilname(schluessel, farbe), int(f.get("optionen") or 0), rahmenfarbe)
        return True
    return bool(ausfuehren(kennung, tat))


def _zellen_aendern(s, tabellen_id: int, aenderungen: dict, name: str) -> bool:
    """Zellformate ändern; wahr, wenn etwas geändert wurde."""
    if not aenderungen:
        return False
    with s.gruppe(name):
        for stelle, werte in aenderungen.items():
            s.zellformat_anwenden(tabellen_id, werte, [stelle])
    return True


def rahmen(kennung: int, tabellen_id: int, zellen: Sequence[tuple[int, int]], seiten: Sequence[str], linie: str) -> bool:
    """Rahmenlinien der Zellen setzen (``seiten`` leer: kein Rahmen)."""
    def tat(s):
        """Rahmen der Zellen in der Sitzung setzen."""
        t = s.dokument.tabelle(tabellen_id)
        gitter = _gitter(t)
        formate = {(z, sp): dict(t.zellen[z][sp].format) for z, sp, _a, _b in gitter}
        return _zellen_aendern(s, tabellen_id, rahmen_setzen(gitter, formate, set(zellen), set(seiten), linie), "Rahmen")
    return bool(ausfuehren(kennung, tat))


def linie_malen(kennung: int, tabellen_id: int, zelle: tuple[int, int], kante: str, linie: str) -> bool:
    """Eine Kante einer Zelle mit dem Rahmenstift übermalen."""
    def tat(s):
        """Linie in der Sitzung malen."""
        gitter = _gitter(s.dokument.tabelle(tabellen_id))
        return _zellen_aendern(s, tabellen_id, rahmen_uebermalen(gitter, tuple(zelle), kante, linie), "Rahmenlinie zeichnen")
    return bool(ausfuehren(kennung, tat))


def diagonale(kennung: int, tabellen_id: int, zellen: Sequence[tuple[int, int]], muster: str, farbe: str, breite_pt: float, art: str,
              zusammenfuehren: bool) -> bool:
    """Das Diagonalmuster in die Zellen setzen; ``zusammenfuehren``: vorher zu einer Zelle verbinden."""
    def tat(s):
        """Zelldiagonale in der Sitzung setzen."""
        t = s.dokument.tabelle(tabellen_id)
        stellen = list(dict.fromkeys(t.anker(z, sp) for z, sp in zellen))
        if not stellen:
            return False
        wert = diagonal_angabe(farbe, breite_pt, art, muster)
        with s.gruppe("Diagonale Zelle"):
            if zusammenfuehren and len(stellen) > 1:
                z1, s1 = min(z for z, _ in stellen), min(sp for _, sp in stellen)
                z2 = max(z + t.zellen[z][sp].zeilenspanne for z, sp in stellen)
                s2 = max(sp + t.zellen[z][sp].spaltenspanne for z, sp in stellen)
                s.zellen_verbinden(tabellen_id, z1, s1, z2 - z1, s2 - s1)
                stellen = [(z1, s1)]
            s.zellformat_anwenden(tabellen_id, {"rahmen_diagonal": wert}, stellen)
        return True
    return bool(ausfuehren(kennung, tat))


def format_loeschen(kennung: int, tabellen_id: int, rahmenfarbe: str) -> bool:
    """Stil, Füllungen und eigene Linien entfernen; zurück bleibt das schlichte Tabellenraster."""
    def tat(s):
        """Tabellenformat in der Sitzung entfernen."""
        t = s.dokument.tabelle(tabellen_id)
        gestaltet = bool(t.format.get("vorlage"))
        gitter = _gitter(t)
        zeilen, spalten = t.zeilen, t.spalten
        with s.gruppe("Tabellenformat löschen"):
            s.tabellenformat_anwenden(tabellen_id, {"vorlage": None, "optionen": None, "kopfzeilen": None, "hintergrund": None,
                                                    "rahmen_breite": 1.0, "rahmen_farbe": rahmenfarbe, "rahmen_art": "einfach"})
            s.zellformat_anwenden(tabellen_id, {k: None for k in ("hintergrund", "muster") + _KANTEN})
            if gestaltet:                                   # Fettdruck und Schriftfarbe hat die Vorlage am Rand der Tabelle gesetzt
                for z, sp, zs, ss in gitter:
                    if z == 0 or sp == 0 or z + zs == zeilen or sp + ss == spalten:
                        _schrift(s, tabellen_id, z, sp, False, None)
        return True
    return bool(ausfuehren(kennung, tat))
