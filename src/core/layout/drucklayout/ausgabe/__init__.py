"""Rendering-Schnittstelle. Die Layout-Schicht liefert Zeichenanweisungen, ein Backend setzt sie um:
``RasterZiel`` (``rasterziel.py``, Bild für die Zeichenfläche) und ``PdfZiel`` (``pdfziel.py``, PDF und Druck).

Maßgeblich ist ``DokumentRenderer`` (``renderer.py``) über ``core.dokument.Dokument`` und ``core.layout.LayoutErgebnis``."""
from __future__ import annotations

from .backend import ImageFill, LinearGradient, PatternFill, RadialGradient, RenderBackend, RenderTarget, Style, TextureFill, rgba
from .textpfad import TextAusKern, gemeinsame_engine, zeichne_text, zeichne_text_kontur
from .bild3d import (abschluss_oben, braucht_nachbearbeitung, dreht, extrusion, gedreht, hat_abschluss, hat_extrusion, nachbearbeitet, stufenfarbe,
                     tiefe_richtung)
from .bilddecoder import raster_dekodieren, rechteck_abgetastet
from .bildeffekte import PX_PT, ellipse_alpha, form_alpha, getoent, png_bytes, reflektion_bild, schatten_bild, skaliert, weiche_kanten, weichgezeichnet
from .fuellmuster import kachel_von, muster_an, muster_kachel, textur_kachel
from .metafile import MAX_SEITE_PX, begrenzt, emf_kopf, emf_zeichnen, ist_emf, ist_wmf, masse_px, wmf_kopf, wmf_zeichnen
from .svg import MAX_BYTES, ist_svg, pfad_ops, svg_masse, svg_zeichnen
from .diagrammformat import (FX_SCHLUESSEL, PX, VORGABEN, effekt, effekte_hinter, fuell_dict, fuell_style, hat_effekte, hauptfarbe, ist_keine, linie_stile,
                             mit_deckkraft, pfeil_zeichnen, rahmen_zeichnen, schrift, teil_zeichnen, text_zeichnen, textwinkel, versatz)
from .diagrammtypen import (ALT, BEISPIEL_KATEGORIEN, BEISPIEL_REIHEN, FARBEN, KOMBI_TYPEN, NAMEN, TYPEN, VORLAGEN, art, beispiel, hat_linien, ist_kreis,
                            kombi_vorgabe)
from .diagrammzeichner_hilfen import (_SCHRIFT as DIAGRAMM_SCHRIFT, STILE as DIAGRAMM_STILE, Zeichenlauf, dunkler as diagramm_dunkler, farbe_rgba,
                                      heller as diagramm_heller, reihenfarbe)
from .auswahlrenderer import FORMATZEICHEN_FARBE, zeichne_auswahl, zeichne_cursor, zeichne_formatzeichen
from .blasen import (ANKER_RADIUS, KOPF_HOEHE, LINIE_BREITE, SCHATTEN_DECKKRAFT, SCHATTEN_VERSATZ, SCHATTEN_WEICH, messen, schrift_von, verbindung,
                     zeichne_blase, zeilen)
from .linien import (ALLE_SEITEN, KOPFLINIE_VORGABE, KOPFLINIEN, PX_JE_PT, RAHMEN_POLSTER, SONDERARTEN, STILE, kopflinie_breite, linien_hoehe, rahmen_aus_text,
                     zeichne_absatzrahmen, zeichne_linie, zeichne_rahmen)
from .objekte import STRICH, dunkler, form_offen, form_pfad, form_vereint, fuellstil, heller, kontur_stil, zeichne_bild, zeichne_form, zeichne_platzhalter
from .tabellenrenderer import zeichne_textrahmen, zeichne_zelle
from .texteffekte import pfad_verformen, zeichne_text_mit_effekt
from .textrenderer import (FUELL_LUECKE, FUELL_STRICH, PX_JE_PT as TEXT_PX_JE_PT, engine_fuer, zeichne_initiale, zeichne_listenmarke, zeichne_marke, zeichne_tabfuellung,
                           zeichne_zeile, zeichne_zeilennummern)
from .wordart import RAND, masse, zeichne as wordart_zeichne
from .wordartobjekt import (SS, ZEICHEN_SCHLUESSEL, WordartText, anzeige_laeufe, laeufe_text, listenmarken, nummer_text, richtung_anwenden, richtung_grad,
    wordart_rgba, zeilen_laeufe)
from .zeichenzusatz import UNTER_MUSTER, betonung, doppelt_durch, ruby, umschlossen, unterstrich
from .rasterziel import RasterZiel, bild_dekodieren, metafile_rgba, svg_rgba
from .pdfziel import PdfZiel
from .rasterflaeche import RasterFlaeche
from .rasterpfade import RasterPfade
from .rasterbilder import RasterBilder

__all__ = ["KOPFLINIE_VORGABE", "KOPFLINIEN", "SONDERARTEN", "kopflinie_breite", "linien_hoehe", "ALLE_SEITEN", "ALT","ANKER_RADIUS", "BEISPIEL_KATEGORIEN", "BEISPIEL_REIHEN", "DIAGRAMM_SCHRIFT", "DIAGRAMM_STILE", "FARBEN",
           "FORMATZEICHEN_FARBE", "FUELL_LUECKE", "FUELL_STRICH", "FX_SCHLUESSEL", "ImageFill", "KOMBI_TYPEN", "KOPF_HOEHE", "LINIE_BREITE", "LinearGradient",
           "MAX_BYTES", "MAX_SEITE_PX", "NAMEN", "PX", "PX_JE_PT", "PX_PT", "PatternFill", "PdfZiel", "RAHMEN_POLSTER", "RAND", "RadialGradient",
           "RasterBilder", "RasterFlaeche", "RasterPfade", "RasterZiel", "RenderBackend", "RenderTarget", "SCHATTEN_DECKKRAFT", "SCHATTEN_VERSATZ",
           "SCHATTEN_WEICH", "SS", "STILE", "STRICH", "Style", "TEXT_PX_JE_PT", "TYPEN", "TextAusKern", "TextureFill", "UNTER_MUSTER", "VORGABEN", "VORLAGEN",
           "ZEICHEN_SCHLUESSEL", "Zeichenlauf", "abschluss_oben", "anzeige_laeufe", "art", "begrenzt", "beispiel", "betonung", "bild_dekodieren",
           "braucht_nachbearbeitung", "diagramm_dunkler", "diagramm_heller", "doppelt_durch", "dreht", "dunkler", "effekt", "effekte_hinter", "ellipse_alpha",
           "emf_kopf", "emf_zeichnen", "engine_fuer", "extrusion", "farbe_rgba", "form_alpha", "form_offen", "form_pfad", "form_vereint", "fuell_dict", "fuell_style", "fuellstil",
           "gedreht", "gemeinsame_engine", "getoent", "hat_abschluss", "hat_effekte", "hat_extrusion", "hat_linien", "hauptfarbe", "heller", "ist_emf",
           "ist_keine", "ist_kreis", "ist_svg", "ist_wmf", "kachel_von", "kombi_vorgabe", "kontur_stil", "laeufe_text", "linie_stile", "listenmarken", "masse",
           "masse_px", "messen", "metafile_rgba", "mit_deckkraft", "muster_an", "muster_kachel", "nachbearbeitet", "nummer_text", "pfad_ops", "pfad_verformen",
           "pfeil_zeichnen", "png_bytes", "rahmen_aus_text", "rahmen_zeichnen", "raster_dekodieren", "rechteck_abgetastet", "reflektion_bild", "reihenfarbe",
           "rgba", "ruby", "schatten_bild", "schrift", "schrift_von", "skaliert", "stufenfarbe", "svg_masse", "svg_rgba", "svg_zeichnen", "teil_zeichnen",
           "text_zeichnen", "textur_kachel", "textwinkel", "tiefe_richtung", "umschlossen", "unterstrich", "verbindung", "versatz", "weiche_kanten",
           "weichgezeichnet", "wmf_kopf", "wmf_zeichnen", "wordart_rgba", "wordart_zeichne", "WordartText", "richtung_anwenden", "richtung_grad", "zeichne_absatzrahmen", "zeichne_auswahl", "zeichne_bild",
           "zeichne_blase", "zeichne_cursor", "zeichne_form", "zeichne_formatzeichen", "zeichne_initiale", "zeichne_linie", "zeichne_listenmarke", "zeichne_marke",
           "zeichne_platzhalter", "zeichne_rahmen", "zeichne_tabfuellung", "zeichne_text", "zeichne_text_kontur", "zeichne_text_mit_effekt",
           "zeichne_textrahmen", "zeichne_zeile", "zeichne_zeilennummern", "zeichne_zelle", "zeilen", "zeilen_laeufe"]
