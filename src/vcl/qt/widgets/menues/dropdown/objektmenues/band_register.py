"""Dem Band bekannt: Name im Plan → Baustein. Die Menüs, Galerien und Felder der Objektmenüs gehen vor die gleichnamigen ``menue_…``/``galerie_…``
des Befehlsbausteins."""
from __future__ import annotations

import vcl.qt.widgets.menues.dropdown.objektmenues.diagramm_popups as _dp          # die Popups am Diagramm
import vcl.qt.widgets.menues.dropdown.objektmenues.form_menues as _fm              # Form bearbeiten, Formstile
import vcl.qt.widgets.menues.dropdown.objektmenues.smartart_menues as _sm          # Menüs und Galerie für SmartArt
from vcl.qt.widgets.menues.dropdown.objektmenues.bild_diagramm_menues import zuschneiden_menue
from vcl.qt.widgets.menues.dropdown.objektmenues.diagramm_popups import diagramm_stile_galerie
from vcl.qt.widgets.menues.dropdown.objektmenues.smartart_stil_kacheln import stile_galerie_org as _sa_stile

KLAPPEN = {"bildZuschneiden": zuschneiden_menue, **_dp.KLAPPEN, **_sm.KLAPPEN, **_fm.KLAPPEN}
GALERIEN = {"diagrammStile": diagramm_stile_galerie, **_sm.GALERIEN, **_fm.GALERIEN, "smartartStile": _sa_stile}   # SmartArt-Stile mit Organigramm-Motiv wie in der Vorlage
FELDER = {**_dp.FELDER}                                                              # Eingabefelder des Bandes, die die Oberfläche selbst baut
