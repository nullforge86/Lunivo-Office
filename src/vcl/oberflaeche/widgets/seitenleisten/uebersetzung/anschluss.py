"""Der Anschluss der Übersetzungsansicht an das Programm: Markierung im Dokument, Sprachen, Einstellungen, Zwischenablage und der vorhandene
KI-Dienst (lokal oder KI, je nach KI-Einstellungen, mit dessen Zustimmungsfragen)."""
from __future__ import annotations

from PySide6.QtGui import QGuiApplication

from vcl.oberflaeche.widgets.bausteine.skalierung import lade
from writer.funktionen import ki as KD


def daten() -> dict:
    return lade("uebersetzung")


def sprachen() -> tuple:
    return tuple((name, name) for name in KD.sprachen())


def gemerkt(fenster, name: str, vorgabe: str) -> str:
    return fenster.settings.get(daten()["einstellungen"][name], vorgabe)


def gemerkt_an(fenster, name: str) -> bool:
    return fenster.settings.get_bool(daten()["einstellungen"][name], False)


def merken(fenster, name: str, wert) -> None:
    fenster.settings.set(daten()["einstellungen"][name], wert)


def markierter_text(fenster) -> str:
    ed = fenster.current_editor()
    return ed.auswahl_text().replace(" ", "\n") if ed is not None and ed.hat_auswahl() else ""


def zielsprache(fenster) -> str:
    return fenster.ki.konfig["sprache"]


def zielsprache_setzen(fenster, sprache: str) -> None:
    """Die eine Zielsprache aller Wege (auch KI-Einstellungen ▸ Sprache)."""
    if sprache and sprache != zielsprache(fenster):
        fenster.ki.konfig.setze("sprache", sprache)
        fenster.ki.geaendert.emit()


def kann_uebersetzen(fenster, text: str) -> bool:
    return bool(text.strip()) and fenster.current_editor() is not None


def uebersetzen(fenster, text: str, sprache: str, quelle: str, fertig) -> None:
    """``text`` im Hintergrund übersetzen; ``fertig(uebersetzung)`` läuft im Hauptthread."""
    fenster.ki.uebersetzung_zeigen(text, sprache, quelle, fertig)


def markierung_ersetzen(fenster, sprache: str, quelle: str) -> None:
    fenster.ki.uebersetzen(sprache, quelle)


def kopieren(text: str) -> None:
    QGuiApplication.clipboard().setText(text)


def einstellungen_oeffnen(fenster) -> None:
    fenster.befehle.w_kiKonfiguration()
