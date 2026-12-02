"""Paket."""
from __future__ import annotations

from .ansicht import AnsichtSeiten
from .befehle import BefehleSeiten
from .datei import DateiSeiten
from .gemeinsam import erklaerung
from .lesen import LesenSeiten
from .lunivo import LunivoSeiten
from .name_ki import NameKiSeiten

__all__ = ["AnsichtSeiten", "BefehleSeiten", "DateiSeiten", "LesenSeiten", "LunivoSeiten", "NameKiSeiten", "erklaerung"]
