"""Tür des Pakets ``framework.befehle.korrektur``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .anbieter import KorrekturEinstellungenAnbieter
from .einstellungen import (KONSENS_GEGENPROBE, PRUEFER_VORSILBE, PRUEFSPRACHE, SCHALTER_VORSILBE, THEMA, VORGABEN, VORSCHLAEGE, konsens_gegenprobe,
    pruefer_aktiv, pruefsprache, pruefsprache_setzen, schalter, schalter_setzen, thema, thema_setzen, vorschlaege_anzeigen)
from .vorschlaege import vorschlaege_fuer

__all__ = ["KONSENS_GEGENPROBE", "KorrekturEinstellungenAnbieter", "PRUEFER_VORSILBE", "PRUEFSPRACHE", "SCHALTER_VORSILBE", "THEMA", "VORGABEN", "VORSCHLAEGE",
           "konsens_gegenprobe", "pruefer_aktiv", "pruefsprache", "pruefsprache_setzen", "schalter", "schalter_setzen", "thema", "thema_setzen",
           "vorschlaege_anzeigen", "vorschlaege_fuer"]
