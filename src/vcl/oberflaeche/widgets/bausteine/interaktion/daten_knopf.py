"""Knöpfe aus Daten: Form, Textstichwort, Symbol und Hinweis stehen in ``ressourcen/daten/*.json``; die Funktion liefert nur die Aktion.

``{"form": "gross", "text": "…"}`` ist ein Druckknopf, ``{"nur_symbol": true, "form": "symbol", "symbol": "…", "text": "…"}`` ein Symbolknopf,
dessen Text Hinweis und zugänglicher Name ist. Wahlweise: ``"rolle"`` (Aussehen im Thema), ``"hand": true`` (Handzeiger), ``"umschaltbar": true``."""
from __future__ import annotations

from collections.abc import Callable

from PySide6.QtWidgets import QAbstractButton

from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t

from .knopf import knopf, werkzeugknopf


def knopf_aus_daten(daten: dict, aktion: Callable[[], object] | None = None) -> QAbstractButton:
    """Knopf aus der Datenbeschreibung."""
    text = _t(daten["text"])
    hinweis = _t(daten["hinweis"]) if daten.get("hinweis") else ""
    mehr = dict(rolle=daten.get("rolle", ""), hand=daten.get("hand", False), umschaltbar=daten.get("umschaltbar", False))
    if daten.get("nur_symbol"):
        return werkzeugknopf(daten["form"], symbol=daten["symbol"], tooltip=hinweis or text, name=text, aktion=aktion, **mehr)
    return knopf(daten["form"], text, symbol=daten.get("symbol"), tooltip=hinweis, aktion=aktion, **mehr)
