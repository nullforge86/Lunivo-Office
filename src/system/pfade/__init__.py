"""Tür des Pakets ``system.pfade``: der eine Eingang für alle Orte des Programms.

Programmdaten (gepackt oder aus dem Quellcode), Benutzerordner je Betriebssystem, Schriftordner des Systems und die Suchorte und Erkennung der
Zusatzpakete. Aufrufer außerhalb des Pakets importieren nur von hier; kein anderer Programmteil setzt solche Pfade selbst zusammen."""
from __future__ import annotations

from .benutzerorte import ORGANISATION, PROGRAMM, cache_basis, cache_dir, config_basis, config_dir, data_dir, daten_basis, schriften_dir, vorlagen_dir
from .ressourcen_pfade import ASSETS, PAKET, PROGRAMMORDNER, PROGRAMMSYMBOLE, RESSOURCEN, SYMBOLE, WURZEL, programmsymbol_datei
from .schriften import schrift_ordner
from .zusatzpakete import Zusatzpaket, argos_dirs, argos_pakete_dir, piper_dirs, zusatzpakete_erkennen

__all__ = ["ASSETS", "ORGANISATION", "PAKET", "PROGRAMM", "PROGRAMMORDNER", "PROGRAMMSYMBOLE", "RESSOURCEN", "SYMBOLE", "WURZEL", "Zusatzpaket", "argos_dirs",
           "argos_pakete_dir", "cache_basis", "cache_dir", "config_basis", "config_dir", "data_dir", "daten_basis", "piper_dirs", "programmsymbol_datei",
           "schrift_ordner", "schriften_dir", "vorlagen_dir", "zusatzpakete_erkennen"]
