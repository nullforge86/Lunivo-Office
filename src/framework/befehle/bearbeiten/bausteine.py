"""Textbausteine (AutoText) am Dokument: die Markierung als Baustein merken und einen Baustein an der Schreibmarke einfügen – anhand der Kennung."""
from __future__ import annotations

from framework.schnittstellen.datentypen import Baustein, BausteinAbsatz, BausteinLauf
from framework.sitzungen import sitzung as _steuerung


def _lauf_von(r) -> BausteinLauf:
    return BausteinLauf(t=str(r.get("t") or ""), fett=bool(r.get("fett")), kursiv=bool(r.get("kursiv")), unter=bool(r.get("unter")),
                        durch=bool(r.get("durch")), farbe=str(r.get("farbe") or ""), marker=str(r.get("marker") or ""),
                        pt=float(r.get("pt") or 0), schrift=str(r.get("schrift") or ""))


def _baustein_von(b) -> Baustein:
    """Der gespeicherte Eintrag als unveränderlicher Wert für die Oberfläche (Name, Kürzel, Text, Vorschau)."""
    absaetze = tuple(BausteinAbsatz(tuple(_lauf_von(r) for r in a.get("runs", [])), str(a.get("ausr") or "")) for a in b.get("absaetze") or ())
    return Baustein(name=b["name"], kuerzel=str(b.get("kuerzel") or ""), text=str(b.get("text") or ""), standard=bool(b.get("standard")),
                    absaetze=absaetze)


def bausteine_eigene() -> tuple[Baustein, ...]:
    """Die eigenen Textbausteine."""
    from framework.dokumentverwaltung.dokumentpflege import laden
    return tuple(_baustein_von(b) for b in laden())


def bausteine_standard() -> tuple[Baustein, ...]:
    """Die mitgelieferten Textbausteine."""
    from framework.dokumentverwaltung.dokumentpflege import standard
    return tuple(_baustein_von(b) for b in standard())


def baustein_fuer_kuerzel(kuerzel: str) -> Baustein | None:
    """Der Baustein zu einem Kürzel (Eigene gehen vor den mitgelieferten); ``None``, wenn es keinen gibt."""
    from framework.dokumentverwaltung.dokumentpflege import finde_kuerzel
    b = finde_kuerzel(kuerzel)
    return _baustein_von(b) if b is not None else None


def baustein_merken(kennung: int, name: str, kuerzel: str = "") -> None:
    """Die Auswahl des Dokuments als eigenen Baustein ``name`` speichern."""
    from framework.dokumentverwaltung.dokumentpflege import blockdaten, hinzufuegen
    daten, text = blockdaten(_steuerung._sitzungen[kennung].sitzung.ausschnitt())
    hinzufuegen(name, daten, text, kuerzel)


def baustein_entfernen(name: str) -> None:
    from framework.dokumentverwaltung.dokumentpflege import entfernen
    entfernen(name)


def baustein_einfuegen(kennung: int, name: str, standard: bool = False) -> bool:
    """Fügt den Baustein ``name`` (``standard``: den mitgelieferten, sonst den eigenen) mit seiner Formatierung an der Schreibmarke ein;
    ein Eintrag ohne Blockdaten kommt als einfacher Text. ``False``, wenn es ihn nicht gibt oder der Kern ablehnt."""
    from core.bearbeitung import BearbeitungsFehler
    from framework.dokumentverwaltung import dokumentpflege
    baustein = next((b for b in (dokumentpflege.standard() if standard else dokumentpflege.laden()) if b["name"] == name), None)
    if baustein is None:
        return False
    s = _steuerung._sitzungen[kennung].sitzung
    bloecke = dokumentpflege.bloecke_von(baustein)
    try:
        if bloecke is None:
            s.text_einfuegen(baustein.get("text", ""))
        else:
            s.ausschnitt_einfuegen(bloecke)
    except BearbeitungsFehler:
        return False
    return True
