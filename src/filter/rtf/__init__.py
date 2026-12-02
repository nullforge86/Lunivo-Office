"""RTF direkt lesen — ohne Umwandlungsprogramm (Microsoft RTF 1.9), Qt-frei.

Der Zerleger sammelt Text, Formate, Tabellen und Bildbytes; ``rtf_dokument_leser`` setzt sie direkt in ``core.dokument`` um. 15 Twip = 1 px bei 96 dpi.

Tür des Pakets ``filter.rtf``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .rtf_basis import ausrichtung_seite, verluste_melden
from .rtf_dokument_leser import lese_rtf_dokument
from .rtf_modell_schreiber import rtf_modell_daten

__all__ = ["ausrichtung_seite", "lese_rtf_dokument", "rtf_modell_daten", "verluste_melden"]
