"""Tür des Pakets ``core.text``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .ki_markdown import AUFZAEHLUNG_EBENEN, hat_struktur, klartext, markdown_bloecke, normalisieren
from .statistik import ASIATISCH, texte_des_dokuments, zaehlen
from .wortextras import (AKTIONEN, MENUE, SATZENDE, ZEILENUMBRUCH, absaetze_neu_anordnen, einzug_in_leerzeichen, einzug_zwei_zeichen,
    fuehrende_leerzeichen_loeschen, leerabsatz_modus_wechseln, leere_einfuegen, leere_loeschen, leerzeichen_bereinigen, smart_anordnen,
    zeilenumbruch_in_return, zeilenumbrueche_loeschen)
from .zahlformat import TYPEN, grenzen, zahl_text, zahlwort

__all__ = ["AKTIONEN", "ASIATISCH", "AUFZAEHLUNG_EBENEN", "MENUE", "SATZENDE", "TYPEN", "ZEILENUMBRUCH", "absaetze_neu_anordnen", "einzug_in_leerzeichen",
           "einzug_zwei_zeichen", "fuehrende_leerzeichen_loeschen", "grenzen", "hat_struktur", "klartext", "leerabsatz_modus_wechseln", "leere_einfuegen",
           "leere_loeschen", "leerzeichen_bereinigen", "markdown_bloecke", "normalisieren", "smart_anordnen", "texte_des_dokuments", "zaehlen", "zahl_text",
           "zahlwort", "zeilenumbruch_in_return", "zeilenumbrueche_loeschen"]
