"""Baustein „Überprüfen“ für ``Befehle`` (siehe ``vcl/qt/widgets/menues/befehle/befehlsliste.py``): Kommentare, Noten, Änderungen, Markup, Anzeige und Schutz.

Anschluss ans Farmwork, Aktionen, Zustände, Klappen und Felder stehen je in einer eigenen Datei dieses Ordners, jeder Dialog in seiner eigenen."""
from __future__ import annotations

from writer.ueberpruefung.aktionen import AenderungsAktionen
from vcl.qt.widgets.ribbon.ueberpruefen.band.anschluss import UeberpruefenAnschluss
from writer.ueberpruefung.aktionen import AnzeigeAktionen
from vcl.qt.widgets.ribbon.ueberpruefen.felder import UeberpruefenFelder
from vcl.qt.widgets.ribbon.ueberpruefen.aktionen import MarkupKlappen
from vcl.qt.widgets.ribbon.ueberpruefen.aktionen import PruefenKlappen
from vcl.qt.widgets.ribbon.ueberpruefen.aktionen import KommentarAktionen
from writer.ueberpruefung.aktionen import NotenAktionen
from vcl.qt.widgets.ribbon.ueberpruefen.aktionen import SchutzAktionen
from writer.ueberpruefung.aktionen import UeberpruefenZustaende


class UeberpruefenBandBefehle(KommentarAktionen, AenderungsAktionen, NotenAktionen, AnzeigeAktionen, SchutzAktionen, UeberpruefenZustaende,
                              PruefenKlappen, MarkupKlappen, UeberpruefenFelder, UeberpruefenAnschluss):
    pass
