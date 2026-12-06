"""Sendungen auf dem Dokumentmodell: Serienbrief, Umschlag, Etiketten und die Seriendruckfelder im Text.

Tür des Pakets ``core.dokument.serienbrief``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .etiketten import ETIKETTEN, etiketten_erstellen
from .konstanten import NAECHSTER
from .serienbrief import brief_fuer, gruppen, serienbrief_erzeugen
from .serienfelder import adressblock_einfuegen, feld_einfuegen, felder_hervorheben, felder_im_text, naechster_einfuegen, regel_einfuegen
from .umschlag import UMSCHLAEGE, umschlag_erstellen
from .umschlag_satz import UMSCHLAG_GROESSEN, UmschlagAngaben, UmschlagLage, umschlag_dokument, umschlag_lage, umschlag_voranstellen

__all__ = ["ETIKETTEN", "NAECHSTER", "UMSCHLAEGE", "adressblock_einfuegen", "brief_fuer", "etiketten_erstellen", "feld_einfuegen", "felder_hervorheben",
           "felder_im_text", "gruppen", "naechster_einfuegen", "regel_einfuegen", "serienbrief_erzeugen", "umschlag_erstellen", "UMSCHLAG_GROESSEN",
           "UmschlagAngaben", "UmschlagLage", "umschlag_dokument", "umschlag_lage", "umschlag_voranstellen"]
