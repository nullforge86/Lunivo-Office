"""Tür des Pakets ``core.text``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .feldanweisung import ohne_schalter
from .ki_markdown import AUFZAEHLUNG_EBENEN, hat_struktur, klartext, markdown_bloecke, normalisieren
from .sonderzeichen import SONDERZEICHEN, UNICODE_BLOECKE
from .statistik import ASIATISCH, texte_des_dokuments, zaehlen
from .wortextras import (AKTIONEN, MENUE, SATZENDE, ZEILENUMBRUCH, absaetze_neu_anordnen, einzug_in_leerzeichen, einzug_zwei_zeichen,
    fuehrende_leerzeichen_loeschen, leerabsatz_modus_wechseln, leere_einfuegen, leere_loeschen, leerzeichen_bereinigen, smart_anordnen,
    zeilenumbruch_in_return, zeilenumbrueche_loeschen)
from .zahlformat import TYPEN, grenzen, zahl_text, zahlwort

__all__ = ["ohne_schalter", "AUFZAEHLUNG_EBENEN", "hat_struktur", "klartext", "markdown_bloecke", "normalisieren", "SONDERZEICHEN", "UNICODE_BLOECKE", "ASIATISCH",
           "texte_des_dokuments", "zaehlen", "AKTIONEN", "MENUE", "SATZENDE", "ZEILENUMBRUCH", "absaetze_neu_anordnen", "einzug_in_leerzeichen",
           "einzug_zwei_zeichen", "fuehrende_leerzeichen_loeschen", "leerabsatz_modus_wechseln", "leere_einfuegen", "leere_loeschen",
           "leerzeichen_bereinigen", "smart_anordnen", "zeilenumbruch_in_return", "zeilenumbrueche_loeschen", "TYPEN", "grenzen", "zahl_text",
           "zahlwort"]
