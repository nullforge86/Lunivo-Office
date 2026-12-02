"""Tür des Pakets ``core.dokument.kopf_fusszeilen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .optionen import (ABSTANDSFELDER, ALLE_FELDER, VERKNUEPFUNGSFELDER, WIRKSAMER_ABSTAND_MM, abstand_mm, abstand_setzen, erste_seite_anders_umschalten,
    gerade_ungerade_umschalten, leeren, verknuepft, verknuepfung_setzen)
from .seitenzahl import (DOCX_FORMAT, MUSTER, POSITIONEN, TRENNER, VORGABEN, absatz_oben, ausrichtung, erste_nummer, nummer, seitenwechsel,
    seitenzahl_loeschen_bereich, seitenzahl_setzen, seitenzahlen_entfernen, text)

__all__ = ["ABSTANDSFELDER", "ALLE_FELDER", "DOCX_FORMAT", "MUSTER", "POSITIONEN", "TRENNER", "VERKNUEPFUNGSFELDER", "VORGABEN", "WIRKSAMER_ABSTAND_MM",
           "absatz_oben", "abstand_mm", "abstand_setzen", "ausrichtung", "erste_nummer", "erste_seite_anders_umschalten", "gerade_ungerade_umschalten",
           "leeren", "nummer", "seitenwechsel", "seitenzahl_loeschen_bereich", "seitenzahl_setzen", "seitenzahlen_entfernen", "text", "verknuepft",
           "verknuepfung_setzen"]
