"""Bedienelemente der Funktion „Überprüfen“ (nur Qt): Reiter, Band-Befehle für Kommentare, Noten und Änderungen, Dialoge (je Dialog eine Datei)."""

from .vorschlaege import vorschlaege_fuer
from .befehle import (aenderungen_befehle, anzeige_befehle, ist_geschuetzt, kommentare_befehle, markup_befehle, meldungen_an, noten_befehle, schutz_hinweis)

__all__ = ["vorschlaege_fuer", "aenderungen_befehle", "anzeige_befehle", "ist_geschuetzt", "kommentare_befehle", "markup_befehle", "meldungen_an",
           "noten_befehle", "schutz_hinweis"]
