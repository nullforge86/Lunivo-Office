"""Paket."""
from __future__ import annotations

from .ansicht import AnsichtSeiten
from .befehle import BefehleSeiten
from .datei import DateiSeiten
from .gemeinsam import erklaerung
from .lesen import LesenSeiten
from .lunivo import LunivoSeiten
from .name_ki import NameKiSeiten
from .ki_seite import KiSeite
from .oberflaeche_dialoge_hilfen import IMMER, erklaer_satz, lade_json

__all__ = ["AnsichtSeiten", "BefehleSeiten", "DateiSeiten", "KiSeite", "LesenSeiten", "LunivoSeiten", "NameKiSeiten", "erklaerung", "IMMER",
           "erklaer_satz", "lade_json"]
