"""Tür des Pakets ``core.referenzen.querverweise``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .indexeintrag import Eintrag, aus_text
from .querverweis import VERWEISTYPEN, marke_sichern, querverweis_einfuegen, querverweis_ziele, verweisen_auf
from .stichwort import index_automatisch, index_eintragen, konkordanz
from .textmarke import lesezeichen_gehe, lesezeichen_liste, lesezeichen_loeschen, lesezeichen_name_gueltig, lesezeichen_setzen

__all__ = ["Eintrag", "VERWEISTYPEN", "aus_text", "index_automatisch", "index_eintragen", "konkordanz", "lesezeichen_gehe", "lesezeichen_liste", "lesezeichen_loeschen",
           "lesezeichen_name_gueltig", "lesezeichen_setzen", "marke_sichern", "querverweis_einfuegen", "querverweis_ziele", "verweisen_auf"]
