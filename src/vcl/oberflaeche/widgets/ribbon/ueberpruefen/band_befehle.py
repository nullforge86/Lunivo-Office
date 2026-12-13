"""Baustein „Überprüfen“ für ``Befehle`` (siehe ``vcl/oberflaeche/fenster/fenster/befehlsliste.py``): Kommentare, Noten, Änderungen, Markup, Anzeige und Schutz.

Anschluss ans Farmwork, Aktionen, Zustände, Klappen und Felder stehen je in einer eigenen Datei dieses Ordners, jeder Dialog in seiner eigenen."""
from __future__ import annotations

from writer.ueberpruefung.aktionen import AenderungsAktionen
from vcl.oberflaeche.widgets.ribbon.ueberpruefen.anschluss import UeberpruefenAnschluss
from writer.ueberpruefung.aktionen import AnzeigeAktionen
from vcl.oberflaeche.widgets.ribbon.ueberpruefen.felder import UeberpruefenFelder
from vcl.oberflaeche.widgets.ribbon.ueberpruefen.klappen_markup import MarkupKlappen
from vcl.oberflaeche.widgets.ribbon.ueberpruefen.klappen_pruefen import PruefenKlappen
from vcl.oberflaeche.widgets.ribbon.ueberpruefen.kommentar_aktionen import KommentarAktionen
from writer.ueberpruefung.aktionen import NotenAktionen
from vcl.oberflaeche.widgets.ribbon.ueberpruefen.schutz_aktionen import SchutzAktionen
from writer.ueberpruefung.aktionen import UeberpruefenZustaende


class UeberpruefenBandBefehle(KommentarAktionen, AenderungsAktionen, NotenAktionen, AnzeigeAktionen, SchutzAktionen, UeberpruefenZustaende,
                              PruefenKlappen, MarkupKlappen, UeberpruefenFelder, UeberpruefenAnschluss):
    """Alle Befehle von Einfügen ▸ Kommentare und Schreibhilfe ▸ Änderungen."""
    pass
