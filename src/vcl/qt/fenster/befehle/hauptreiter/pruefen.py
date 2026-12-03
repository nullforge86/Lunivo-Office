"""Befehle: Überprüfen, Schreibhilfe, Vergleichen."""
from __future__ import annotations

from vcl.qt.fenster.befehle.hauptreiter.ueberpruefen import PruefenAktionen
from vcl.qt.fenster.befehle.hauptreiter.ueberpruefen import PruefenZustaende
from vcl.qt.fenster.befehle.hauptreiter.ueberpruefen import PruefenVergleich
from vcl.qt.fenster.befehle.hauptreiter.ueberpruefen import PruefenSendungen
from vcl.qt.fenster.befehle.hauptreiter.ueberpruefen import PruefenFormular


class PruefenBefehle(PruefenAktionen, PruefenZustaende, PruefenVergleich, PruefenSendungen, PruefenFormular):
    """Befehle des Bandes: Überprüfen, Schreibhilfe, Vergleichen. Ein Baustein von ``Befehle`` (siehe ``kern/befehlsliste.py``)."""
