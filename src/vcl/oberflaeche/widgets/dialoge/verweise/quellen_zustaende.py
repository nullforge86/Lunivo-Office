"""Der Zustand des Fensters „Quellen verwalten“: die Liste der Quellen und die gewählte Quelle."""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QListWidgetItem


def fuellen(d) -> None:
    """Quellen auflisten."""
    liste = d.teile["liste"]
    liste.clear()
    for q in d.verweise.quellen():
        it = QListWidgetItem(d.verweise.quelle_beschreibung(q.tag)); it.setData(Qt.UserRole, q.tag); liste.addItem(it)


def aktuelle(d):
    """Die gewählte Quelle (oder None)."""
    it = d.teile["liste"].currentItem()
    return next((q for q in d.verweise.quellen() if it and q.tag == it.data(Qt.UserRole)), None)
