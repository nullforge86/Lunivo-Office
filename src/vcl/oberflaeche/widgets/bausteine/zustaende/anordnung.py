"""Anordnung aus Daten: Welche Teile in welcher Reihenfolge und in welchen Zeilen stehen, beschreibt ``ressourcen/daten/*.json``.
Die Teile (Knöpfe, Felder, Hinweise) bauen die zuständigen Dateien der Funktion.

Blöcke: ``{"teil": Name, "dehnen": n}``, ``{"zeile": [Blöcke], "abstand": Rolle}``, ``{"fluss": [Blöcke]}`` (umbrechende Knopfreihe),
``{"luecke": true}``."""
from __future__ import annotations

from collections.abc import Mapping

from PySide6.QtWidgets import QBoxLayout, QWidget

from .fluss_layout import FlussLayout
from .rollen import reihe


def anordnen(layout: QBoxLayout, aufbau: list, teile: Mapping[str, QWidget]) -> None:
    """Teile nach der Aufbaubeschreibung anordnen."""
    for block in aufbau:
        if "zeile" in block:
            zeile = reihe(block["abstand"])
            anordnen(zeile, block["zeile"], teile)
            layout.addLayout(zeile)
        elif "fluss" in block:
            layout.addWidget(_fluss(block["fluss"], teile))
        elif block.get("luecke"):
            layout.addStretch(1)
        else:
            layout.addWidget(teile[block["teil"]], block.get("dehnen", 0))


def _fluss(bloecke: list, teile: Mapping[str, QWidget]) -> QWidget:
    """Blöcke im Flusslayout anordnen."""
    halter = QWidget()
    fluss = FlussLayout()
    halter.setLayout(fluss)
    for block in bloecke:
        fluss.addWidget(teile[block["teil"]])
    return halter
