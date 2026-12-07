"""Die Teile des Auswahlbereichs: Beschriftungen, Liste und Knöpfe aus den Daten und den Bausteinen."""
from __future__ import annotations

from collections.abc import Mapping

from PySide6.QtWidgets import QLabel, QListWidget, QWidget

from vcl.oberflaeche.widgets.bausteine.abstaende import HOEHE_LISTE_REITER
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_aus_daten
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t


def teile(daten: dict, aktionen: Mapping) -> dict[str, QWidget]:
    """Bedienteile des Auswahlbereichs."""
    gebaut: dict[str, QWidget] = {name: _beschriftung(_t(stichwort)) for name, stichwort in daten["beschriftungen"].items()}
    gebaut["liste"] = QListWidget()
    gebaut["liste"].setMinimumHeight(HOEHE_LISTE_REITER)
    gebaut.update({name: knopf_aus_daten(d, aktionen[d["aktion"]]) for name, d in daten["knoepfe"].items()})
    return gebaut


def _beschriftung(text: str) -> QLabel:
    """Umbrechende Beschriftung."""
    zeile = QLabel(text)
    zeile.setWordWrap(True)
    return zeile
