"""Die Schrift im Dokumentenkern, von der Datei bis zum Pixel — ohne Oberfläche und ohne fremde Textsatz-Systeme.

    datenbank   welche Schriften es gibt, Auflösung von Familie, Gewicht und Kursiv zu einer Datei (Ersatz: ``ersatz``)
    schrift     eine geladene Schrift in einer Größe (HarfBuzz-Font, FreeType-Schrift, Zeilenmaße)
    formen      Text formen: Glyphen, Vorschübe, Kerning, Ligaturen (HarfBuzz)
    konturen    Glyphenpfade für gedrehten Text, PDF und Texteffekte (FreeType)
    raster      scharfe Deckungsbilder in Gerätegröße für Rasterflächen (FreeType)
    engine      ``HarfBuzzEngine``: die eine Stelle, an der Maße, Umbruch und Ausgabe zusammenlaufen
    textsatz_maschine  die eine Engine der Anwendung (``standard_engine()``)"""
from core.formatierung.schrift.datenbank import SchriftDatenbank, Schnitt, standard_datenbank
from core.formatierung.schrift.engine import HarfBuzzEngine
from core.formatierung.schrift.schrift import PX_JE_PT, Schrift
from core.formatierung.schrift.textsatz_maschine import standard_engine
from .silbenfarben_modell import BEISPIEL, DARSTELLUNGEN, PALETTEN, SILBEN_WORT, STANDARD, silben, silben_an
from .zeichenzusatz import AUSRICHTUNGEN as ZUSATZ_AUSRICHTUNGEN, FORMEN as ZUSATZ_FORMEN, VORLAGEN as ZUSATZ_VORLAGEN, ruby_text, umschlossen_text

__all__ = ["HarfBuzzEngine", "PX_JE_PT", "Schnitt", "Schrift", "SchriftDatenbank", "standard_datenbank", "standard_engine", "ZUSATZ_AUSRICHTUNGEN",
           "ZUSATZ_FORMEN", "ZUSATZ_VORLAGEN", "ruby_text", "umschlossen_text", "BEISPIEL", "DARSTELLUNGEN", "PALETTEN", "STANDARD", "SILBEN_WORT", "silben",
           "silben_an"]
