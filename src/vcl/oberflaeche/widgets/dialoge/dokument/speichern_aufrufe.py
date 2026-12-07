"""Speichern-Fenster, Aufrufe: Speicherort, Ordner und Dateien wählen; ``Dateifenster`` mit denselben Aufrufen wie ``QFileDialog.get…``."""
from __future__ import annotations

import os
import re

from PySide6.QtWidgets import QDialog

from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.dialoge.dokument.speichern_fenster import SpeichernFenster


def speicherort_waehlen(parent, titel: str, startpfad: str, typen: list[tuple[str, str]], vorwahl: str) -> tuple[str, str] | None:
    """Öffnet das Speichern-Fenster. → (Pfad mit Endung, Endung) oder None bei Abbruch."""
    f = SpeichernFenster(parent, titel, startpfad, typen, vorwahl)
    return f.ergebnis() if f.exec() == QDialog.Accepted else None


def ordner_waehlen(parent, titel: str, startordner: str) -> str | None:
    """Dasselbe Fenster zum Wählen eines Ordners. → Ordner oder None bei Abbruch."""
    f = SpeichernFenster(parent, titel, os.path.join(startordner, ""), [], "")
    return f.ergebnis()[0] if f.exec() == QDialog.Accepted else None


def datei_waehlen(parent, titel: str, start: str, filter_text: str, mehrere: bool = False) -> list[str]:
    """Dasselbe Fenster zum Öffnen. ``filter_text`` im Qt-Stil („Dokumente (*.docx *.odt);;Alle Dateien (*)“).
    → die gewählten Dateien (leer bei Abbruch)."""
    typen = []
    for teil in filter_text.split(";;"):
        m = re.match(r"\s*(.*?)\s*\(([^)]*)\)\s*$", teil)
        if m:
            typen.append((m.group(2).split(), teil.strip()))
    if not typen:
        typen = [(["*"], _t("speichern.alle_dateien"))]
    start = os.path.expanduser(start or "~")
    startpfad = os.path.join(start, "") if os.path.isdir(start) else start
    f = SpeichernFenster(parent, titel, startpfad, typen, "", oeffnen=True, mehrere=mehrere)
    return f.dateien() if f.exec() == QDialog.Accepted else []


def datei_speichern(parent, titel: str, startpfad: str, filter_text: str) -> str | None:
    """Speichern mit einem Filter im Qt-Stil („JSON (*.json)“) — für Lunivos eigene Dateien (Sicherungen, Gelerntes …)."""
    typen = []
    for teil in filter_text.split(";;"):
        m = re.match(r"\s*(.*?)\s*\(\*(\.[^ )]+)[^)]*\)\s*$", teil)
        if m:
            typen.append((m.group(2), teil.strip()))
    if not typen:
        return (speicherort_waehlen(parent, titel, startpfad, [("", _t("speichern.alle_dateien"))], "") or (None,))[0]
    erg = speicherort_waehlen(parent, titel, os.path.expanduser(startpfad), typen, typen[0][0])
    return erg[0] if erg else None


class Dateifenster:
    """Dieselben Aufrufe wie ``QFileDialog.get…`` (Rückgabe wie dort), aber mit Lunivos eigenem Fenster.
    So bleibt jeder Aufruf eine Zeile, und überall erscheint dasselbe Fenster."""

    @staticmethod
    def getOpenFileName(parent, titel: str = "", start: str = "", filter_text: str = "Alle Dateien (*)", *_a, **_k):
        """Eine Datei zum Öffnen wählen."""
        wahl = datei_waehlen(parent, titel or _t("speichern.oeffnen"), start, filter_text)
        return (wahl[0], "") if wahl else ("", "")

    @staticmethod
    def getOpenFileNames(parent, titel: str = "", start: str = "", filter_text: str = "Alle Dateien (*)", *_a, **_k):
        """Mehrere Dateien zum Öffnen wählen."""
        return datei_waehlen(parent, titel or _t("speichern.oeffnen"), start, filter_text, mehrere=True), ""

    @staticmethod
    def getSaveFileName(parent, titel: str = "", start: str = "", filter_text: str = "Alle Dateien (*)", *_a, **_k):
        """Dateinamen zum Speichern wählen."""
        return datei_speichern(parent, titel or _t("speichern.speichern_unter"), start, filter_text) or "", ""

    @staticmethod
    def getExistingDirectory(parent, titel: str = "", start: str = "", *_a, **_k):
        """Ordner wählen."""
        return ordner_waehlen(parent, titel or _t("speichern.ordner_waehlen"), os.path.expanduser(start or "~")) or ""
