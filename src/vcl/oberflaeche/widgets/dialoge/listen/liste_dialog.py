"""Vorgaben für Aufzählungen und Nummerierungen."""
from __future__ import annotations
from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QIcon
from writer.anbindung import liste, nummerierungen as L_nummerierungen
from writer.anbindung import aufzaehlung, glyphen
from vcl.oberflaeche.widgets.dialoge.listen.liste_dialog_hilfen import _KACHEL, _gl_bild


def kachel_bild(spec: dict | None, groesse: QSize) -> QIcon:
    """Dieselbe Kachel wie im Fenster „Nummerierung und Aufzählungszeichen“, verkleinert für die Auswahl im Band."""
    pm = _gl_bild(spec).pixmap(_KACHEL).scaled(groesse, Qt.IgnoreAspectRatio, Qt.SmoothTransformation)
    return QIcon(pm)


def aufzaehlungen() -> list:
    """Die Aufzählungsarten der Auswahl: Punkt, Quadrat und die Zeichen ◆ ✤ ➤ ✓ ✧ (wie im Fenster)."""
    return [liste("disc"), liste("square")] + [aufzaehlung(g) for g in glyphen()]


def nummerierungen() -> list:
    """Vorgefertigte Nummerierungen."""
    return [liste(*n) for n in L_nummerierungen()]
