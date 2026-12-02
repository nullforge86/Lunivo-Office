#!/usr/bin/env python3
"""Erzeugt aus ressourcen/symbole/varianten (den Programmsymbolen der Anwendungen) je Anwendung .ico, .icns und .png.

Aufruf aus dem Projektwurzelordner:  python installationspakete/icons_erzeugen.py
Ergebnis in erstellung/icons/ (erstellung/ ist ignoriert): lunivo-office.* (Writer), lunivo-pdf.*, lunivo-presentation.*. Braucht Pillow.
"""
import os
import sys

from PIL import Image

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(WURZEL, "src"))

from system.pfade import programmsymbol_datei  # noqa: E402

ZIEL = os.path.join(WURZEL, "erstellung", "icons")
AUSGABEN = {"writer": "lunivo-office", "pdf": "lunivo-pdf", "praesentation": "lunivo-presentation"}     # Anwendung → Dateiname des Symbols


def erzeugen(anwendung: str, name: str) -> bool:
    quelle = programmsymbol_datei(anwendung, 1024)
    if not os.path.exists(quelle):
        print(f"Symbol fehlt: {quelle}", file=sys.stderr)
        return False
    bild = Image.open(quelle).convert("RGBA")
    bild.save(os.path.join(ZIEL, f"{name}.ico"), sizes=[(s, s) for s in (16, 24, 32, 48, 64, 128, 256)])
    bild.save(os.path.join(ZIEL, f"{name}.icns"))
    bild.resize((256, 256), Image.LANCZOS).save(os.path.join(ZIEL, f"{name}.png"))
    return True


def main() -> int:
    os.makedirs(ZIEL, exist_ok=True)
    ergebnisse = [erzeugen(anwendung, name) for anwendung, name in AUSGABEN.items()]
    if not all(ergebnisse):
        return 1
    print("Symbole erzeugt in", ZIEL)
    return 0


if __name__ == "__main__":
    sys.exit(main())
