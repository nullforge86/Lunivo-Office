"""Die Aktionen des Fensters „Indizes“, unter den Namen, die die Knöpfe in ``indizes.json`` nennen."""
from __future__ import annotations

from collections.abc import Callable
from functools import partial


def aktionen(d) -> dict[str, Callable]:
    """Zuordnung der Knöpfe zu ihren Aktionen."""
    return {"festlegen": partial(_festlegen, d), "automatisch": partial(_automatisch, d)}


def _festlegen(d) -> None:
    """„Eintrag festlegen…“: das Fenster schließen; der Aufrufer öffnet „Indexeintrag festlegen“."""
    d.eintrag_festlegen = True
    d.reject()


def _automatisch(d) -> None:
    """Eine Konkordanzdatei wählen und ihre Stichwörter markieren lassen."""
    d.automatisch.emit()
