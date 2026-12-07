#!/usr/bin/env python3
"""Einstieg der Qt-Oberfläche, gestartet über ``main.py [Datei …]`` bzw. ``lunivo-writer``."""
from __future__ import annotations

import sys
from vcl.oberflaeche.fenster.fenster import LunivoApplication


def main(argv: list[str] | None = None) -> int:
    """Einstiegspunkt der Qt-Anwendung."""
    argv = list(sys.argv if argv is None else argv)
    try:
        import PySide6.QtWidgets  # noqa: F401
    except ImportError:
        print("PySide6 fehlt. Installieren mit:  ./skripte/starten.sh   (legt eine eigene Umgebung an)\n"
              "oder:  pip install -r requirements.txt", file=sys.stderr)
        return 2
    return LunivoApplication(argv).start()


if __name__ == "__main__":
    sys.exit(main())
