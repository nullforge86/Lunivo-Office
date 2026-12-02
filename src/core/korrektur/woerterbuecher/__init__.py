"""Tür des Pakets ``core.korrektur.woerterbuecher``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .haeufig import HAEUFIG
from .pruefung_hilfen import (ADR_A, ADR_B, ADR_C, FORM_ZU_ZEITWORT, GROSS_ANFANG, REGELN, SCHALTER_STANDARD, TRENN_KURZ, WOERTERBUCH, WORT_MUSTER,
    daten_ordner, ist_adresse, lade_woerter, mach_fund, uebergehen, uebernimm_schreibweise, wort_abstand, wort_um)
from .vorhersage import EMPFAENGER, faengt_an_mit, thema_aufnehmen, thema_woerter, themenwoerter

__all__ = ["ADR_A", "ADR_B", "ADR_C", "EMPFAENGER", "FORM_ZU_ZEITWORT", "GROSS_ANFANG", "HAEUFIG", "REGELN", "SCHALTER_STANDARD", "TRENN_KURZ", "WOERTERBUCH",
           "WORT_MUSTER", "daten_ordner", "faengt_an_mit", "ist_adresse", "lade_woerter", "mach_fund", "thema_aufnehmen", "thema_woerter", "themenwoerter",
           "uebergehen", "uebernimm_schreibweise", "wort_abstand", "wort_um"]
