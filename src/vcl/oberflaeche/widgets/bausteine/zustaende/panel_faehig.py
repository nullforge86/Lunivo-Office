"""Zusatzfenster, die sich in der Seitenleiste zeigen: ``PanelFaehig`` für das Fenster und ``leiste_fuer``, das die passende Leiste findet.

Die Seite selbst, in der das Fenster dann liegt, ist ``ZusatzPanel`` (``vcl/oberflaeche/widgets/seitenleisten/panel/zusatz_panel.py``)."""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QDialog, QWidget


def _programmfenster(el: QWidget) -> QWidget:
    """Das Fenster, zu dem ``el`` gehört. Kommt der Aufruf aus einem Aufklappmenü (zum Beispiel „Weitere Farben …“ in einem Untermenü), zählt das
    Fenster dahinter, nicht das Menü selbst."""
    fenster = el.window()
    while fenster.windowType() == Qt.Popup and fenster.parentWidget() is not None:
        fenster = fenster.parentWidget().window()
    if fenster.windowType() == Qt.Popup:                    # ein Menü ohne Elternfenster: das Programmfenster, aus dem es aufgeklappt wurde
        fenster = QApplication.activeWindow() or fenster
    return fenster


def _gastgeber(el: QWidget | None):
    """Die nächste sichtbare Ansicht um ``el``, die Fenster selbst aufnimmt (``nimmt_fenster_auf``, zum Beispiel die Datei-Ansicht) — oder None."""
    while el is not None:
        if getattr(el, "nimmt_fenster_auf", False) and el.isVisible():
            return el
        el = el.parentWidget()
    return None


def leiste_fuer(d: QDialog):
    """Die Seitenleiste, in der ``d`` sich zeigen soll — oder None (dann wie bisher als Fenster): Panels aus, kein Hauptfenster, oder ein anderes Fenster hält schon den Fokus.
    Kommt ``d`` aus einer Ansicht, die Fenster selbst aufnimmt (``_gastgeber``), zeigt es sich dort."""
    el = d.parentWidget()
    if el is None or QApplication.activeModalWidget() is not None:
        return None
    fenster = _programmfenster(el)
    st = getattr(fenster, "settings", None)
    if st is not None and not st.get_bool("ui/zusatz_panels", True):
        return None
    gast = _gastgeber(el)
    if gast is not None:
        return gast
    arbeit = getattr(fenster, "arbeit", None)
    if not fenster.isVisible() or (arbeit is not None and arbeit.isHidden()):         # zum Beispiel bei geöffneter Datei-Ansicht: die Seitenleiste wäre verdeckt
        return None
    leiste = getattr(fenster, "sidebar", None)
    if getattr(fenster, "zusatz_seite", "rechts") == "links":                           # der Klick kam aus der linken Leiste: dort zeigen
        links = getattr(fenster, "navigation", None)
        if links is not None and links.isVisible() and hasattr(links, "zusatz_ausfuehren"):
            leiste = links
    if leiste is None or not hasattr(leiste, "zusatz_ausfuehren"):
        return None
    return leiste


class PanelFaehig:
    """Zusatzfenster (Einstellungen, die man selten braucht): ``exec()`` zeigt sie in der Seitenleiste statt über dem Text.
    ``class MeinDialog(PanelFaehig, QDialog)``; ein Fenster mit festem Platzbedarf kann ``kompakt_machen()`` anbieten."""
    ALS_PANEL = True

    def exec(self):
        """Als Seite in der Seitenleiste statt als Fenster zeigen, wenn möglich."""
        leiste = leiste_fuer(self)
        if leiste is None:
            return super().exec()
        return QDialog.Accepted if leiste.zusatz_ausfuehren(self) else QDialog.Rejected
