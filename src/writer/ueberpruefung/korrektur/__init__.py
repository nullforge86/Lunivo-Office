"""Bedienelemente der Funktion „Korrektur“ (nur Qt)."""
from __future__ import annotations

from .vorschlaege import vorschlaege_fuer
from .schreibhilfe_katalog import Funktion, REITER, VORLESEN, fuer_gruppe, fuer_reiter
from .sprache import pruefsprache, pruefsprache_setzen

__all__ = ["vorschlaege_fuer", "Funktion", "REITER", "VORLESEN", "fuer_gruppe", "fuer_reiter", "pruefsprache", "pruefsprache_setzen"]
