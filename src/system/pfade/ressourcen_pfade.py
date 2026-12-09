"""Orte der Programmdaten: Ressourcen im Paket, Symbole/Bilder/Schriften unter ressourcen/, Programmordner für Mitgeliefertes."""
from __future__ import annotations

import os
import sys

if getattr(sys, "frozen", False):                                              # als gepacktes Programm (z. B. PyInstaller)
    WURZEL = getattr(sys, "_MEIPASS", os.path.dirname(sys.executable))
    PAKET = os.path.join(WURZEL, "system")
    PROGRAMMORDNER = os.path.dirname(WURZEL)                                   # Ordner des installierten Programms (macOS: …/Contents)
else:
    PAKET = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))       # …/src/system
    WURZEL = os.path.dirname(os.path.dirname(PAKET))                          # Projektordner
    PROGRAMMORDNER = WURZEL
RESSOURCEN = os.path.join(PAKET, "ressourcen")
ASSETS = os.path.join(WURZEL, "ressourcen") if os.path.isdir(os.path.join(WURZEL, "ressourcen")) else os.path.join(PAKET, "ressourcen")
SYMBOLE = os.path.join(ASSETS, "icons")

# Programmsymbol je Anwendung: Ordner unter ressourcen/symbole/varianten und Dateistamm (Datei: <Stamm>-<Pixel>.png)
PROGRAMMSYMBOLE: dict[str, tuple[str, str]] = {
    "writer": ("Abstrakt", "icon"),
    "pdf": ("Abstrakt-PDF", "lunivo-pdf"),
    "praesentation": ("Abstrakt-Presentation", "lunivo-presentation"),
    "dashboard": ("Abstrakt-Dashboard", "lunivo-dashboard"),
}


def programmsymbol_datei(anwendung: str, pixel: int) -> str:
    """Pfad des Programmsymbols einer Anwendung („writer“, „pdf“, „praesentation“) in der Kantenlänge ``pixel``."""
    ordner, stamm = PROGRAMMSYMBOLE[anwendung]
    return os.path.join(ASSETS, "symbole", "varianten", ordner, f"{stamm}-{pixel}.png")
