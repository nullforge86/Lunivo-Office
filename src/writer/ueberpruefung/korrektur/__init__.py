"""Bedienelemente der Funktion „Korrektur“ (nur Qt)."""

from .schreibhilfe_katalog import Funktion, REITER, VORLESEN, fuer_gruppe, fuer_reiter
from .sprache import pruefsprache, pruefsprache_setzen

__all__ = ["Funktion", "REITER", "VORLESEN", "fuer_gruppe", "fuer_reiter", "pruefsprache", "pruefsprache_setzen"]
