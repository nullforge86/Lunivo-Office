"""Die Teile der Übersetzungsansicht und ihr Rahmen: Welche es gibt und wie sie stehen, sagen die Daten; gebaut wird aus den Bausteinen."""
from __future__ import annotations

from collections.abc import Mapping

from PySide6.QtWidgets import QWidget

from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_aus_daten
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_label
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelRahmen
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe

from .anschluss import sprachen
from .felder import auswahlfeld, textfeld


def rahmen(daten: dict, menue: MenueListe, aktionen: Mapping) -> PanelRahmen:
    """Rahmen mit Kopfknöpfen."""
    kopf = tuple((k["symbol"], _t(k["text"]), aktionen[k["aktion"]]) for k in daten["kopf"])
    return PanelRahmen(_t(daten["titel"]), menue=menue, knoepfe=kopf, schliessbar=False)


def teile(daten: dict, aktionen: Mapping) -> dict[str, QWidget]:
    """Bedienteile der Übersetzung."""
    gebaut: dict[str, QWidget] = {name: auswahlfeld(d, sprachen()) for name, d in daten["auswahlfelder"].items()}
    gebaut.update({name: textfeld(d) for name, d in daten["textfelder"].items()})
    gebaut.update({name: knopf_aus_daten(d, aktionen[d["aktion"]]) for name, d in daten["knoepfe"].items()})
    gebaut.update({name: hinweis_label("") for name in daten["hinweise"]})
    return gebaut
