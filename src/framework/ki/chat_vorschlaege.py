"""Welche Aufgaben der Chat vorschlägt — je Zustand (Markierung / Dokument / leeres Dokument). Schicht 1: nur Daten aus ``ki``, kein Qt."""
from __future__ import annotations

import framework.ki.ki_konfiguration as K_ki_konfiguration
import framework.ki.ki_anweisungen as K_ki_anweisungen
from framework.schnittstellen.datentypen import ChatVorschlag

def _eintrag(id_: str, konfig) -> tuple[str, str] | None:
    """(Titel, Anweisung) der Aufgabe ``id_``; None, wenn es sie nicht gibt."""
    if id_ in K_ki_konfiguration.VORLAGE_ANWEISUNG:
        titel, anw = K_ki_konfiguration.VORLAGE_ANWEISUNG[id_]
        return titel, anw
    if id_ == "zusammenfassen":
        return "Zusammenfassen", K_ki_anweisungen.ANWEISUNG_ZUSAMMENFASSUNG
    if id_ == "uebersetzen":
        sprache = konfig["sprache"] if konfig is not None else "Englisch"
        return "Text übersetzen", K_ki_anweisungen.anweisung_uebersetzung(sprache)
    if id_ in K_ki_konfiguration.AKTION_SATZ:
        return dict(K_ki_konfiguration.TEXT_AKTIONEN).get(id_, id_), K_ki_konfiguration.AKTION_SATZ[id_]
    return None


# Die Chips der Vorlage, immer in dieser Reihenfolge (id, braucht Text)
_VORLAGE = (("dokument_zusammenfassen", True), ("umschreiben", True), ("vereinfachen", True), ("erweitern_inhalt", True), ("korrektur", True),
            ("zusammenfassung", True), ("uebersetzen", True), ("inhaltsverzeichnis", True), ("titel", True), ("kernpunkte", True))


def vorschlaege_fuer_chat(auswahl: bool, leer: bool, konfig=None) -> tuple[ChatVorschlag, ...]:
    """Immer die zehn Chips der Vorlage. Jeder Eintrag trägt id, titel, anweisung, aktiv und hinweis; ``aktiv`` ist False, wenn der Chip Text braucht und das Dokument leer
    ist (``hinweis`` erklärt es für den Tooltip). Mit Markierung gilt der Chip für die Markierung. Eigene Assistenten (``konfig``) kommen dazu, wenn es Text gibt."""
    r = []
    for id_, braucht_text in _VORLAGE:
        e = _eintrag(id_, konfig)
        if e is None:
            continue
        sperre = braucht_text and leer
        hinweis = "Zuerst Text ins Dokument schreiben" if sperre else ("Gilt für die Markierung" if auswahl else "Gilt für das ganze Dokument")
        r.append(ChatVorschlag(id_, e[0], e[1], not sperre, hinweis))
    if konfig is not None and not leer:
        r += [ChatVorschlag("assistent:" + a.id, a.name, a.prompt, True, "") for a in konfig.assistenten("aktion")]
    return tuple(r)
