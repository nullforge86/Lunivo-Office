"""Startseite — Fensterrahmen: Menüband, Statusleiste und Dokumentreiter weichen, solange die Startseite offen ist."""
from __future__ import annotations

from PySide6.QtWidgets import QLabel, QWidget

from vcl.oberflaeche.widgets.bausteine.farben import rolle
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t


def _titelzeile(fenster) -> list[QWidget]:
    """Die Teile der Dokumentleiste (Reiter, +) ohne die Fensterknöpfe und ohne den Programmnamen; die Leiste selbst bleibt als Titelzeile."""
    layout = fenster.docs.leiste.layout()
    teile = [layout.itemAt(i).widget() for i in range(layout.count())]
    name = getattr(fenster, "_start_programmname", None)
    return [t for t in teile if t is not None and t is not fenster.fensterpunkte and t is not name]


def _programmname(fenster) -> QLabel:
    """Der Programmname links in der Titelzeile, einmal angelegt."""
    name = getattr(fenster, "_start_programmname", None)
    if name is None:
        name = fenster._start_programmname = QLabel(_t("dashboard.programmname"))
        rolle(name, "fett")
        fenster.docs.leiste.layout().insertWidget(0, name)
    return name


def startrahmen(fenster, an: bool) -> None:
    """Für die Startseite ausblenden und danach wieder so herstellen, wie es war."""
    vorher = getattr(fenster, "_vor_startseite", None)
    if an and vorher is None:
        teile = (fenster.band, fenster.statusBar(), *_titelzeile(fenster))
        fenster._vor_startseite = ([t for t in teile if not t.isHidden()], fenster.windowTitle())
        for teil in teile:
            teil.hide()
        _programmname(fenster).show()
        fenster.setWindowTitle(_t("dashboard.programmname"))
    elif not an and vorher is not None:
        sichtbar, titel = vorher
        _programmname(fenster).hide()
        for teil in sichtbar:
            teil.show()
        fenster.setWindowTitle(titel)
        fenster._vor_startseite = None
