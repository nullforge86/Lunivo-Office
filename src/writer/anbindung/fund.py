"""Funde der Schreibhilfe für die Oberfläche über ``framework.anbindung.fund``: Die Oberfläche arbeitet mit dem unveränderlichen Fund-Typ des
Frameworks und bekommt Listen davon; Prüfen, Auflösen und Abstimmen rechnet der Kern."""
from __future__ import annotations

from framework.anbindung import (Fund, uebernimm_schreibweise as _fw_uebernimm_schreibweise, wort_muster as _fw_wort_muster, wort_bekannt as _fw_wort_bekannt,
    autokorrigiere as _fw_autokorrigiere, thema_aufnehmen as _fw_thema_aufnehmen, finde_probleme as _fw_finde_probleme,
    verschieben as _fw_verschieben, einsetzen as _fw_einsetzen, markieren as _fw_markieren, loesen as _fw_loesen,
    abstimmen as _fw_abstimmen)
from framework.dokumentverwaltung.dokumentpflege import Gelernt


def gelernt() -> Gelernt:
    """Was die Schreibhilfe vom Benutzer gelernt hat (eigene Wörter, in Ruhe gelassene Funde)."""
    return Gelernt()


def fund(von: int, bis: int, alt: str, neu: str | None = None, grund: str = "", art: str = "fehler", wort_ebene: bool = False):
    """Ein neuer Fund (zum Beispiel ein Vorschlag aus dem Wörterbuch)."""
    return Fund(von=von, bis=bis, alt=alt, neu=neu, grund=grund, art=art, wort_ebene=wort_ebene)


def finde_probleme(text: str, gelernt_daten=None, schalter=None) -> list:
    """Alle Stellen des Textes, die auffällig sind."""
    return list(_fw_finde_probleme(text, gelernt_daten, schalter))


def verschieben(funde: list, pos: int, entfernt: int, hinzu: int) -> list:
    """Funde nach einer Änderung im Text verschieben."""
    return list(_fw_verschieben(funde, pos, entfernt, hinzu))


def einsetzen(alt: list, von: int, bis: int, neue_relativ: list) -> list:
    """Neue Funde im Bereich einsetzen und alte ersetzen."""
    return list(_fw_einsetzen(alt, von, bis, neue_relativ))


def markieren(funde: list, quelle: str, text_laenge: int | None = None) -> list:
    """Funde der Quelle als solche kennzeichnen."""
    return list(_fw_markieren(funde, quelle, text_laenge))


def loesen(funde: list) -> list:
    """Kennzeichnung der Funde lösen."""
    return list(_fw_loesen(funde))


def abstimmen(funde: list, geprueft: dict | None = None, in_ruhe: dict | None = None, selbst: dict | None = None, gegenprobe: bool = False) -> list:
    """Funde mit geprüften und ruhenden Funden abgleichen."""
    return list(_fw_abstimmen(funde, geprueft, in_ruhe, selbst, gegenprobe))


def uebernimm_schreibweise(original: str, verbesserung: str) -> str:
    """Groß- und Kleinschreibung des Originals auf die Verbesserung übertragen."""
    return _fw_uebernimm_schreibweise(original, verbesserung)


def wort_muster() -> str:
    """Das Muster (regulärer Ausdruck), nach dem die Prüfung Wörter im Text findet."""
    return _fw_wort_muster()


def wort_bekannt(wort: str) -> bool:
    """Wahr, wenn das Wort bekannt ist."""
    return _fw_wort_bekannt(wort)


def autokorrigiere(text: str, schalter: dict) -> str:
    """Die Autokorrektur auf den Text vor der Schreibmarke anwenden; ``schalter``: Name der Regelgruppe → an?"""
    return _fw_autokorrigiere(text, schalter)


def thema_aufnehmen(woerter) -> None:
    """Wörter des Themas in den Wortschatz aufnehmen."""
    _fw_thema_aufnehmen(woerter)
