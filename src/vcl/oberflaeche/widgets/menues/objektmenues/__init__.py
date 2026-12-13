"""Tür des Pakets ``vcl.oberflaeche.widgets.menues.objektmenues``: Menüs der Objekte (Bild, Diagramm, Form, SmartArt, Text)."""
from __future__ import annotations

from .bild_diagramm_menues import zuschneiden_menue
from .diagramm_popups import elemente_popup, filter_popup, stile_popup
from .diagramm_sinnbild import diagramm_strichbild
from .fuell_voreinstellungen import FuellPalette, fuell_bild, fuell_menue, graduell_paar
from .kopf_menue_mixin import KopfMenueMixin
from .layout_optionen_objekt import LayoutOptionenObjekt
from .linien_voreinstellungen import linien_bild, linien_menue, linien_schluessel
from .objekt_menues import FuellMenue, KonturMenue, TEXTUREN, formstil_anwenden, formstil_werte, formstil_zeichner, formstile, formstile_menue, wordart_stile_klappe
from .smartart_menues import (farbserie_bild, smartart_farben_klappe, miniatur, smartart_form_menue, smartart_hierarchie_menue, smartart_layout_menue, smartart_level_menue, stile_menue,
                              zeichne_miniatur)
from .smartart_stil_kacheln import smartart_stile_klappe, stile_galerie_org
from .text_kopf_menue_mixin import TextKopfMenueMixin
from .schnelllayouts import SCHNELLLAYOUTS, SCHNELLLAYOUT_ANZEIGE
from .band_register import FELDER, GALERIEN, KLAPPEN
from .linien import Linie, LinienWahl, linien_menue_zeile, linien_symbol

__all__ = ["farbserie_bild", "smartart_farben_klappe", "FELDER", "FuellMenue", "FuellPalette", "GALERIEN", "KLAPPEN", "KonturMenue", "KopfMenueMixin", "LayoutOptionenObjekt", "Linie", "LinienWahl",
           "SCHNELLLAYOUTS", "SCHNELLLAYOUT_ANZEIGE", "TEXTUREN", "TextKopfMenueMixin", "diagramm_strichbild", "elemente_popup", "filter_popup",
           "formstil_anwenden", "formstil_werte", "formstil_zeichner", "formstile", "formstile_menue", "fuell_bild", "fuell_menue", "graduell_paar", "linien_bild", "linien_menue",
           "linien_menue_zeile", "linien_schluessel", "linien_symbol", "miniatur", "smartart_form_menue", "smartart_hierarchie_menue", "smartart_layout_menue",
           "smartart_level_menue", "smartart_stile_klappe", "stile_galerie_org", "stile_menue", "stile_popup", "wordart_stile_klappe", "zeichne_miniatur", "zuschneiden_menue"]
